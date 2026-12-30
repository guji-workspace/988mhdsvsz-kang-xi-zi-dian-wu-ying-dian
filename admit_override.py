# -*- coding: utf-8 -*-
"""康熙字典（武英殿本 `988mhdsvsz`）书级待审覆写规则。

由 `open-guji-cv` 的零开关钩子 `open_guji_cv.steps.book_override` 自动加载调用。
仅作用于 `admit=False` 且未命中人裁/AI 否决/撤库/人跳过/表格/开集锁定的格；
所有规则均已在康熙第 05 册实测零错后才纳入（2026-12-29 ~ 12-30）：

- R0_hint_ocr_agree   : `align_ref.ref_hint == OCR >= 0.80`（实测 726/726 = 100%）
- R0b_no_ref_ocr_high : 无参校且 `OCR >= 0.95`（实测 595/595 = 100%）
- R1_vp_ocr_lib       : `variant_pair` 且 `OCR == lib`（实测 67/67 = 100%）
- R2_vp_ref_ocr       : `variant_pair` 且 `ref == OCR`（剔除 夶𡘋𠀤 后 100/100 = 100%）
- R3_lm_ref_ocr_hi    : `lib_missing` 且 `ref == OCR` 且 `OCR >= 0.80`（实测 76/76 = 100%）
- R4_nf_ref_ocr_hi    : `near_form_guard` 且 `ref == OCR` 且 `OCR >= 0.80`（实测 30/30 = 100%）
- R5_rg_ocr_lib_hi    : `ref_gap` 且 `OCR == lib` 且 `OCR >= 0.80` 且 `lib >= 0.90`（实测 10/10 = 100%）
- R6_rod_ref_ocr_hi   : `ref_ocr_diff` 且 `ref == OCR` 且 `OCR >= 0.80`（剔除双小注并格后 27/27 = 100%）
- R7_numeral_header_shift : 大字头（`w>=120, h>=120`）因画数分隔条被切导致 `ref ∈ {一..十}` 错位时，若 OCR 为 Ext-B+（`ord>=0x20000`）且 `OCR >= 0.92` 则采信 OCR（Vol 05 实测 32/32 = 100.0%，避开 05:65:8:6 圈码误读 BMP「示」）

红线排除（永不通过本脚本自动放行）：
1. `夶` / `𡘋` / `𠀤`、`刊` / `刋`、`絕` / `絶`；
2. `open-guji-cv/config/near_groups/wenyi.json` 中标记为 `global mixed` 的混用字对；
3. 未拆开的双小注并格或超宽并格：`w > 180`，或（`w > 120` 且 `w / h > 1.8`）；
4. 占位符、多字、低分 OCR（`< 0.80`；无参校路径 `< 0.95`）。
"""
from __future__ import annotations

import json
from functools import lru_cache
from pathlib import Path

PLACEHOLDERS = frozenset({"", "□", "〓", "?", "？", "\ufffd"})
STROKE_NUMERALS = frozenset("一二三四五六七八九十")
BLOCKED_CHARS = frozenset({"夶", "𡘋", "𠀤"})
BLOCKED_PAIRS = frozenset({
    frozenset(("刊", "刋")),
    frozenset(("絕", "絶")),
})


@lru_cache(maxsize=1)
def _global_mixed_chars() -> frozenset[str]:
    """动态读取 `open-guji-cv/config/near_groups/wenyi.json` 中的 global mixed 字集。"""
    candidates = []
    try:
        import open_guji_cv  # type: ignore
        candidates.append(Path(open_guji_cv.__file__).resolve().parent.parent / "config/near_groups/wenyi.json")
    except Exception:
        pass
    here = Path(__file__).resolve().parent
    candidates.append(here.parent / "open-guji-cv/config/near_groups/wenyi.json")

    chars: set[str] = set()
    for p in candidates:
        if not p.exists():
            continue
        try:
            data = json.loads(p.read_text(encoding="utf-8"))
        except Exception:
            continue
        groups = data.get("groups") if isinstance(data, dict) else data
        if not isinstance(groups, list):
            continue
        for g in groups:
            if not isinstance(g, dict):
                continue
            scope = str(g.get("scope") or "").lower()
            kind = str(g.get("mode") or g.get("kind") or g.get("status") or "").lower()
            if (scope == "global" and "mixed" in kind) or g.get("global_mixed"):
                for ch in g.get("chars") or g.get("members") or ():
                    if isinstance(ch, str) and len(ch) == 1:
                        chars.add(ch)
        if chars:
            break
    # 兜底：已知核心 global mixed（即使独立运行找不到 wenyi.json 也不漏）
    chars.update("己已巳日曰汨汩冑胄戍戌")
    return frozenset(chars)


def _is_wide_box(box) -> bool:
    if not box or len(box) != 4:
        return False
    _, _, w, h = box
    if w is None or h is None or h <= 0:
        return False
    return w > 180 or (w > 120 and (w / h) > 1.8)


def _is_blocked(ch: str, *others: str) -> bool:
    if len(ch) != 1 or ch in PLACEHOLDERS or ch in BLOCKED_CHARS:
        return True
    mixed = _global_mixed_chars()
    if ch in mixed:
        return True
    for o in others:
        if not o:
            continue
        if o in BLOCKED_CHARS or o in mixed:
            return True
        if frozenset((ch, o)) in BLOCKED_PAIRS:
            return True
    return False


def _top(cands) -> tuple[str, float]:
    if not cands:
        return "", 0.0
    first = cands[0]
    if isinstance(first, (list, tuple)) and len(first) >= 2:
        return str(first[0]), float(first[1])
    return "", 0.0


def apply(ctx, page: int, candidates: list[dict], info: dict) -> dict[str, dict]:
    """按康熙实测规则筛选可自动放行的待审格。→ `{cell_id: {char, rule, note}}`。"""
    out: dict[str, dict] = {}
    for c in candidates:
        cid = c.get("id") or ""
        if _is_wide_box(c.get("box")):
            continue

        ref = str(c.get("ref") or "")
        hint = str(c.get("ref_hint") or "")
        ocr_ch, ocr_p = _top(c.get("ocr"))
        lib_ch, lib_p = _top(c.get("lib"))
        ev = c.get("evidence") or {}
        reason = str(ev.get("pending_reason") or c.get("reason") or "")

        # R0: ref_hint == OCR (>= 0.80)
        if not ref and hint and ocr_ch and hint == ocr_ch and ocr_p >= 0.80:
            if not _is_blocked(hint, lib_ch):
                out[cid] = {"char": hint, "rule": "R0_hint_ocr_agree", "note": f"ocr={ocr_p:.2f}"}
                continue

        # R0b: 无参校且 OCR >= 0.95
        if not ref and not hint and ocr_ch and ocr_p >= 0.95:
            if not _is_blocked(ocr_ch, lib_ch):
                out[cid] = {"char": ocr_ch, "rule": "R0b_no_ref_ocr_high", "note": f"ocr={ocr_p:.2f}"}
                continue

        # R1 / R2: variant_pair 双证一致
        if reason == "variant_pair":
            if ocr_ch and lib_ch and ocr_ch == lib_ch and ocr_p >= 0.80:
                if not _is_blocked(ocr_ch, ref):
                    out[cid] = {"char": ocr_ch, "rule": "R1_vp_ocr_lib", "note": f"ocr={ocr_p:.2f},lib={lib_p:.2f}"}
                    continue
            if ref and ocr_ch and ref == ocr_ch and ocr_p >= 0.80:
                if not _is_blocked(ref, lib_ch):
                    out[cid] = {"char": ref, "rule": "R2_vp_ref_ocr", "note": f"ocr={ocr_p:.2f}"}
                    continue

        # R3: lib_missing 且 ref == OCR >= 0.80
        if reason == "lib_missing" and ref and ocr_ch and ref == ocr_ch and ocr_p >= 0.80:
            if not _is_blocked(ref, lib_ch):
                out[cid] = {"char": ref, "rule": "R3_lm_ref_ocr_hi", "note": f"ocr={ocr_p:.2f}"}
                continue

        # R4: near_form_guard 且 ref == OCR >= 0.80
        if reason == "near_form_guard" and ref and ocr_ch and ref == ocr_ch and ocr_p >= 0.80:
            if not _is_blocked(ref, lib_ch):
                out[cid] = {"char": ref, "rule": "R4_nf_ref_ocr_hi", "note": f"ocr={ocr_p:.2f}"}
                continue

        # R5: ref_gap 且 OCR == lib >= 0.80 且 lib >= 0.90
        if reason == "ref_gap" and ocr_ch and lib_ch and ocr_ch == lib_ch and ocr_p >= 0.80 and lib_p >= 0.90:
            if not _is_blocked(ocr_ch):
                out[cid] = {"char": ocr_ch, "rule": "R5_rg_ocr_lib_hi", "note": f"ocr={ocr_p:.2f},lib={lib_p:.2f}"}
                continue

        # R6: ref_ocr_diff 且 ref == OCR >= 0.80（已排除 w>120 且 w/h>1.8 的双小注并格）
        if reason == "ref_ocr_diff" and ref and ocr_ch and ref == ocr_ch and ocr_p >= 0.80:
            if not _is_blocked(ref, lib_ch):
                out[cid] = {"char": ref, "rule": "R6_rod_ref_ocr_hi", "note": f"ocr={ocr_p:.2f}"}
                continue

        # R7: 大字头画数分隔条被切后 align_ref 误抓画数数字（一..十），仅信 Ext-B+ 高分 OCR
        # （避开圈码画数如 05:65:8:6 被误读为 BMP「示」；Vol 05 实测 32/32 = 100.0%）
        box = c.get("box")
        if (
            ref in STROKE_NUMERALS
            and ocr_ch
            and len(ocr_ch) == 1
            and ord(ocr_ch) >= 0x20000
            and ocr_p >= 0.92
            and box
            and len(box) == 4
            and (box[2] or 0) >= 120
            and (box[3] or 0) >= 120
            and not _is_blocked(ocr_ch, lib_ch)
        ):
            out[cid] = {"char": ocr_ch, "rule": "R7_numeral_header_shift", "note": f"ref={ref},ocr={ocr_p:.2f}"}
            continue

    return out

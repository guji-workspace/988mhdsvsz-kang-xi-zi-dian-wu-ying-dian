#!/usr/bin/env python3
"""康熙字典（988mhdsvsz）参校本：Kanripo KR1j0048（文淵閣四庫本，CC BY-SA 4.0）→ 按殿本册切的不分行全文（form: text）。

殿本 40 册与 Kanripo 卷文件的对应（12-07 看书影定）：
  v01–v02 序、凡例、等韻、總目、檢字、辨似 ← _001（去掉四庫提要与校官名）；两册给同一份前附文字
  v03–v38 十二集各上中下 ← _002–_037（卷一至卷三十六）
  v39 補遺 ← _038；v40 備考 ← _039＋_040
处理：去 `#` 头、`<pb:…>`、¶；去「欽定四庫全書」行；补字码 &KRxxxx; 查 KR-Gaiji charlist.org.txt 第 3/4 列，
KR1098（Kanripo 无码，图为「並」的古字）记 𠀤；其余查不到的记 〓（非汉字，对位时跳过）。
小注括号保留（对位只取汉字）。每行仍是四庫本一列，**不是**殿本一列：册配置写 form: text。
用法：python tools/make_kanripo_ref.py <KR1j0048 目录> <charlist.org.txt> <输出目录>
"""
import re
import sys
from pathlib import Path

VOL_FILES = {"01": ["001"], "02": ["001"], **{f"{v:02d}": [f"{v - 1:03d}"] for v in range(3, 39)},
             "39": ["038"], "40": ["039", "040"]}
FIXED = {"KR1098": "𠀤"}


def gaiji(path):
    m = {}
    for ln in Path(path).read_text(encoding="utf-8").splitlines():
        p = ln.split("\t")
        if len(p) >= 4 and p[0].startswith("KR"):
            ch = p[2] or p[3]
            if ch and len(ch) == 1:
                m[p[0]] = ch
    m.update(FIXED)
    return m


def clean(text, gm, stats):
    out = []
    skip = False
    for ln in text.splitlines():
        if ln.startswith("#"):
            continue
        ln = re.sub(r"<pb:[^>]*>", "", ln).replace("¶", "").rstrip()
        if "臣等謹按" in ln or ln.strip() == "提要":
            skip = True
        if skip:
            if "總" in ln and "目" in ln and "康" in ln:   # 提要、校官名之后是「御定康熙字典總目」
                skip = False
            else:
                continue
        if re.fullmatch(r"\s*欽定四庫全書.*", ln):
            continue

        def sub(mo):
            k = mo.group(1)
            if k in gm:
                stats["ok"] += 1
                return gm[k]
            stats["miss"] += 1
            return "〓"
        ln = re.sub(r"&(KR\d+);", sub, ln)
        if ln.strip():
            out.append(ln)
    return "\n".join(out) + "\n"


def main():
    kr, cl, outd = Path(sys.argv[1]), sys.argv[2], Path(sys.argv[3])
    outd.mkdir(parents=True, exist_ok=True)
    gm = gaiji(cl)
    for vol, files in VOL_FILES.items():
        stats = {"ok": 0, "miss": 0}
        txt = "".join(clean((kr / f"KR1j0048_{f}.txt").read_text(encoding="utf-8"), gm, stats) for f in files)
        (outd / f"kx_wyg_kanripo_v{vol}.txt").write_text(txt, encoding="utf-8")
        han = len(re.findall(r"[㐀-鿿\U00020000-\U0003ffff]", txt))
        print(vol, files, "汉字", han, "补字码查得", stats["ok"], "记〓", stats["miss"])


if __name__ == "__main__":
    main()

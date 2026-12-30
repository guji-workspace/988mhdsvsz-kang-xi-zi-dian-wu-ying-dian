# -*- coding: utf-8 -*-
"""Self-test for Kangxi `admit_override.py` rules and red-line guards."""
from __future__ import annotations

import importlib.util
from pathlib import Path

spec = importlib.util.spec_from_file_location("kx_override", Path(__file__).resolve().parent.parent / "admit_override.py")
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


def test_rules_and_redlines():
    cands = [
        # R0 hint==ocr
        {"id": "05:1:1:1", "ref": "", "ref_hint": "𠜽", "ocr": [["𠜽", 0.88]], "lib": [], "box": [0, 0, 80, 80], "evidence": {}},
        # R0b no ref ocr>=0.95
        {"id": "05:1:1:2", "ref": "", "ref_hint": "", "ocr": [["𠫐", 0.96]], "lib": [], "box": [0, 0, 80, 80], "evidence": {}},
        # R1 vp ocr==lib
        {"id": "05:1:1:3", "ref": "黄", "ref_hint": "", "ocr": [["黃", 0.99]], "lib": [["黃", 0.99]], "box": [0, 0, 80, 80], "evidence": {"pending_reason": "variant_pair"}},
        # R2 vp ref==ocr
        {"id": "05:1:1:4", "ref": "兊", "ref_hint": "", "ocr": [["兊", 0.94]], "lib": [["兌", 0.94]], "box": [0, 0, 80, 80], "evidence": {"pending_reason": "variant_pair"}},
        # R2 BLOCKED: 𠀤 / 𡘋
        {"id": "05:1:1:5", "ref": "𠀤", "ref_hint": "", "ocr": [["𠀤", 0.98]], "lib": [["𡘋", 0.95]], "box": [0, 0, 80, 80], "evidence": {"pending_reason": "variant_pair"}},
        # R3 lib_missing ref==ocr>=0.80
        {"id": "05:1:1:6", "ref": "舂", "ref_hint": "", "ocr": [["舂", 0.99]], "lib": [["春", 0.99]], "box": [0, 0, 80, 80], "evidence": {"pending_reason": "lib_missing"}},
        # R4 near_form_guard ref==ocr>=0.80
        {"id": "05:1:1:7", "ref": "冃", "ref_hint": "", "ocr": [["冃", 0.95]], "lib": [["目", 0.95]], "box": [0, 0, 80, 80], "evidence": {"pending_reason": "near_form_guard"}},
        # R5 ref_gap ocr==lib>=0.80 & lib>=0.90
        {"id": "05:1:1:8", "ref": "", "ref_hint": "", "ocr": [["匚", 0.93]], "lib": [["匚", 0.99]], "box": [0, 0, 80, 80], "evidence": {"pending_reason": "ref_gap"}},
        # R6 rod ref==ocr>=0.80 (normal box)
        {"id": "05:1:1:9", "ref": "沉", "ref_hint": "", "ocr": [["沉", 0.99]], "lib": [["泥", 0.94]], "box": [0, 0, 80, 80], "evidence": {"pending_reason": "ref_ocr_diff"}},
        # R6 BLOCKED: actual Vol 05 double-jiazhu seg_defect boxes!
        {"id": "05:117:5:24", "ref": "之", "ref_hint": "", "ocr": [["之", 0.99]], "lib": [["率", 0.72]], "box": [697, 2869, 187, 84], "evidence": {"pending_reason": "ref_ocr_diff"}},
        {"id": "05:203:3:6", "ref": "集", "ref_hint": "", "ocr": [["集", 0.95]], "lib": [["飈", 0.64]], "box": [1079, 1219, 168, 81], "evidence": {"pending_reason": "ref_ocr_diff"}},
        {"id": "05:209:1:24", "ref": "年", "ref_hint": "", "ocr": [["年", 0.96]], "lib": [["物", 0.71]], "box": [1490, 2875, 185, 94], "evidence": {"pending_reason": "ref_ocr_diff"}},
        # BLOCKED: global mixed 日/曰
        {"id": "05:1:1:13", "ref": "曰", "ref_hint": "", "ocr": [["曰", 0.99]], "lib": [["日", 0.98]], "box": [0, 0, 80, 80], "evidence": {"pending_reason": "near_form_guard"}},
        # BLOCKED: 刊/刋
        {"id": "05:1:1:14", "ref": "刊", "ref_hint": "", "ocr": [["刊", 0.99]], "lib": [["刋", 0.99]], "box": [0, 0, 80, 80], "evidence": {"pending_reason": "variant_pair"}},
        # BLOCKED: low OCR
        {"id": "05:1:1:15", "ref": "平", "ref_hint": "", "ocr": [["平", 0.61]], "lib": [["牛", 0.95]], "box": [0, 0, 80, 80], "evidence": {"pending_reason": "ref_ocr_diff"}},
        # R7: numeral header shift on Ext-B+ big headword -> admit OCR
        {"id": "05:65:7:7", "ref": "七", "ref_hint": "", "ocr": [["𠘢", 0.9967]], "lib": [], "box": [0, 0, 155, 153], "evidence": {"pending_reason": "ref_ocr_diff"}},
        # R7 BLOCKED: circled stroke-count header misread as BMP 示
        {"id": "05:65:8:6", "ref": "二", "ref_hint": "", "ocr": [["示", 0.9565]], "lib": [], "box": [0, 0, 152, 145], "evidence": {"pending_reason": "ref_ocr_diff"}},
        # R7 BLOCKED: small jiazhu box (not big headword)
        {"id": "05:1:1:18", "ref": "七", "ref_hint": "", "ocr": [["𠘢", 0.99]], "lib": [], "box": [0, 0, 75, 75], "evidence": {"pending_reason": "ref_ocr_diff"}},
    ]
    res = mod.apply(None, 1, cands, {"sha": "test"})
    assert set(res.keys()) == {f"05:1:1:{i}" for i in (1, 2, 3, 4, 6, 7, 8, 9)} | {"05:65:7:7"}, res
    assert res["05:1:1:1"]["rule"] == "R0_hint_ocr_agree"
    assert res["05:1:1:2"]["rule"] == "R0b_no_ref_ocr_high"
    assert res["05:1:1:3"]["char"] == "黃" and res["05:1:1:3"]["rule"] == "R1_vp_ocr_lib"
    assert res["05:1:1:4"]["char"] == "兊" and res["05:1:1:4"]["rule"] == "R2_vp_ref_ocr"
    assert res["05:1:1:6"]["char"] == "舂" and res["05:1:1:6"]["rule"] == "R3_lm_ref_ocr_hi"
    assert res["05:1:1:7"]["char"] == "冃" and res["05:1:1:7"]["rule"] == "R4_nf_ref_ocr_hi"
    assert res["05:1:1:8"]["char"] == "匚" and res["05:1:1:8"]["rule"] == "R5_rg_ocr_lib_hi"
    assert res["05:1:1:9"]["char"] == "沉" and res["05:1:1:9"]["rule"] == "R6_rod_ref_ocr_hi"
    assert res["05:65:7:7"]["char"] == "𠘢" and res["05:65:7:7"]["rule"] == "R7_numeral_header_shift"
    print("OK: all 9 rules pass, all 9 redlines blocked!")


if __name__ == "__main__":
    test_rules_and_redlines()

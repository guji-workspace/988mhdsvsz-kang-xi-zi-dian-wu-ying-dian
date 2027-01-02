# cv0.12.68-c3-g-5341cf-ring30-0102

## 摘要

从 cell_state 起用 cv0.12.68 重算全册并补跑 context_layered。对 cv0.12.65-c3-g-5341cf-fix54-0102：待审 378→346，接回 30 格○；05:73:3:20a ○→𠙴；05:8:2:1 错放的○退回待审（应为凵，裁定已写，等 cv#3105 发版生效）；人裁零冲突，变动格都看过图。

**各步运行**（产物 manifest，最近一轮先后）：

| 步 | 页 | cv | 最后一轮起 → 止（洛杉矶） | 耗时合计 |
|---|---|---|---|---|
| page_survey | 232 | 0.12.22 | 12-26 16:00 → 12-27 00:14 | 0.5 分 |
| invert_detect | 232 | 0.12.22 | 12-26 16:00 → 12-27 00:14 | 1.2 分 |
| border_detect | 232 | 0.12.22 | 12-26 16:00 → 12-27 00:15 | 22.3 分 |
| border_detect_gate | 232 | 0.12.22 | 12-26 16:00 → 12-27 00:15 | 3.1 分 |
| seal_detect | 232 | 0.12.22 | 12-26 16:00 → 12-27 00:15 | 3.7 分 |
| column_warp | 232 | 0.12.22 | 12-26 16:00 → 12-27 00:15 | 4.7 分 |
| column_band | 232 | 0.12.22 | 12-26 16:01 → 12-27 00:15 | 0.6 分 |
| column_end | 232 | 0.12.22 | 12-26 16:01 → 12-27 00:15 | 0.7 分 |
| column_geometry | 232 | 0.12.22 | 12-26 16:01 → 12-27 00:15 | 0.2 分 |
| row_segment | 232 | 0.12.22 | 12-26 16:01 → 12-27 00:15 | 38.0 分 |
| cell_shrink | 232 | 0.12.22 | 12-26 23:40 → 12-27 07:19 | 432.1 分 |
| cut_gate | 232 | 0.12.22 | 12-26 23:40 → 12-27 07:20 | 15.6 分 |
| glyph_match | 232 | 0.12.22 | 12-26 23:41 → 12-27 07:29 | 98.6 分 |
| glyph_near | 232 | 0.12.22 | 12-26 23:42 → 12-27 07:29 | 3.4 分 |
| rare_candidates | 232 | 0.12.22 | 12-26 23:42 → 12-27 07:30 | 18.1 分 |
| glyph_ocr | 232 | 0.12.22 | 12-26 23:45 → 12-27 07:44 | 96.8 分 |
| cell_traits | 232 | 0.12.22 | 12-26 23:45 → 12-27 07:44 | 4.5 分 |
| glyph_analyzer | 232 | 0.12.22 | 12-26 23:45 → 12-27 07:44 | 0.5 分 |
| align_ref | 232 | 0.12.55.dev11+ge2f252b8aa3b | 12-28 21:36 → 12-28 21:36 | 0.5 分 |
| context_decide | 232 | 0.12.55.dev11+ge2f252b8aa3b | 12-28 21:42 → 12-28 21:42 | 0.9 分 |
| context_layered | 232 | 0.12.68 | 01-01 21:26 → 01-01 21:26 | 0.1 分 |
| cell_state | 232 | 0.12.68 | 01-01 21:29 → 01-01 21:29 | 2.5 分 |
| group_decision | 232 | 0.12.68 | 01-01 21:29 → 01-01 21:30 | 0.2 分 |
| char_decide | 232 | 0.12.68 | 01-01 21:30 → 01-01 21:35 | 20.1 分 |
| decide_gate | 232 | 0.12.68 | 01-01 21:35 → 01-01 21:35 | 0.1 分 |
| glyph_candidate_late | 232 | 0.12.68 | 01-01 21:36 → 01-01 21:42 | 5.6 分 |
| glyph_final | 232 | 0.12.68 | 01-01 21:42 → 01-01 21:43 | 0.4 分 |

## 基本信息

- 册：05
- 存包：2027-01-02T06:22:55Z；说明：cv0.12.68 从 cell_state 重算：接回 30 格○，错放成○的凵、𠙴改正（批 kx-v05-notring-cv4-0102）
- 基线（存包时该册的 main）：`cv0.12.65-c3-g-5341cf-fix54-0102`
- 包：`products/988mhdsvsz/05/cv0.12.68-c3-g-5341cf-ring30-0102`（6296 个文件，56.2 MB）；取回 `guji products pack fetch 05 --label cv0.12.68-c3-g-5341cf-ring30-0102 --to <目录>`

## 版本

| cv | cv commit | 语料库 | 底库 | 字形库钉号 | 人裁指纹 | 中心库 rev（seed_admit 跑时） |
|---|---|---|---|---|---|---|
| 0.12.68 | a2cedd4a88a5 | 3 | — | — | h1:3616:5341cfb7cd199191 | — |

## 册配置（存包时）

```yaml
id: "05"
cv_version: "0.12.68"
title: 康熙字典 第05冊（哈佛燕京藏 v.5）
raw_dir: data_full/05
raw_pattern: "{page}.png"
source_rev: 1
references:
  - file: kx_wyg_kanripo_v05.txt
    label: kanripo-wyg
    form: text
    punct: none
    script: trad
    accuracy: low
    accuracy_evidence: "未量；Kanripo KR1j0048 文淵閣四庫本（非殿本），补字码 KR1098 记 𠀤，查不到的记 〓（约 0.3%）"
  - file: kx_wikisource_v05.txt
    label: 维基文库
    form: text
    punct: none
    script: trad
    accuracy: mid
    use: fill           # 12-29 KX：339 页抓取整理（人部十五畫至又部，ext_CJK=2,590，〓=0，□=0，CC BY-SA 4.0）
    accuracy_evidence: "zh.wikisource.org 康熙字典各部（按部首笔画排序）；全册 204/207 页锚定，含全部 11/11 个 kanripo-wyg 缺字字头；与光盘版互补补缺"
  - file: kx_cd_tongwen_v05.txt
    label: 同文书局光盘版
    form: text
    punct: none
    script: trad
    accuracy: mid
    use: fill           # 只补主参校本无字的位置（同第 03/04 册；只作内部补缺证人，授权未查清不进发布物）
    accuracy_evidence: "UniHan KANGXI 1.0 光盘（同文书局石印本谱系）；第 03 册人裁格一致 75–77%，第 04 册 16 页试跑 ref_gap 放行 3→11"
corpus: 3
period_prior: 92           # 小字行距；v03 p12/14/30/50/80 实测 92–95px，别册未量先沿用
col_pitch: 192             # 版框内宽约 1540px／8 大列（v03 实测）
page_kinds:
  roster: ["7-9"]   # 卷首部首目錄（大字「X部」短列；外部参考切分无注文行＋看图）
  cover: [1, 234]   # 前后书衣（12-07 全书普查看图）
params:
  align_ref:
    page_fill: 3          # 补缺本文字流补缺（同第 03/04 册；现挂 维基文库 + 同文书局光盘版 双证人）
    anchor_pool_radius: 24    # 12-29 PR #3032：合簇半径 8→24，消除异体归一后分散票互压
    anchor_wildcard: "〓"     # 12-29 PR #3032：保留 kanripo-wyg 167 个 〓 占原位做单字通配，修掉删字错位 bug
    anchor_fold_variants: true # 12-29 PR #3032：锚定与 difflib 比较时按 VariantMap 1:1 归一（输出仍保留原字形）
    anchor_fallback_gram: 6   # 12-29 PR #3032：8-gram 失败时退级 6-gram 重试（救回 p23/p77；232 页 198/198 大页全锚定）
  char_decide:
    symbol_shape_gap: true  # 参校位无字时判形独立作证放行 ○（同第 03/04 册）
  cell_shrink:
    frame_detect: {circle: true, shuming: true, ring_read: true, manual_cols: true, recall: true, geometry: true, circle_recall: false, seam_open: true, recall_dash: 0.6, exact_poly_erase: true, end_fallback: false}   # 12-27 合并 03+04 最优框检：补回 seam_open+recall_dash 0.6（防顶边/虚线书名框漏检）；12-30 二轮 98 格实证：关 split_inner（防碎切多字框）、关 recall_x_tol:24（72% 误报且慢 4×）；12-31 实测关 circle_recall（wide_gray_column 下二遍新增 6/6 误报如 剶/則/勃/劼/勞/卯 且真圆圈 0/13 增益，04 册 21/21 误报 亻）
```

## 前后对比

（存包时没给 `--report <diff 目录>`）

## 记事

- 2027-01-02T06:23:42Z ★ 标为 main

# cv0.12.22-c6-g3-job32013-p7p48p100

## 摘要

（存包时没给 `--summary`）

**各步运行**（产物 manifest，最近一轮先后）：

| 步 | 页 | cv | 最后一轮起 → 止（洛杉矶） | 耗时合计 |
|---|---|---|---|---|
| glyph_candidate | 154 | 0.12.9 | 12-22 01:00 → 12-22 01:02 | 7.4 分 |
| page_survey | 156 | 0.11.30、0.12.22 | 12-18 21:08 → 12-27 06:17 | 0.0 分 |
| invert_detect | 156 | 0.11.30、0.12.22 | 12-18 21:08 → 12-27 06:18 | 0.6 分 |
| border_detect | 156 | 0.12.22 | 12-26 18:10 → 12-27 06:18 | 12.2 分 |
| border_detect_gate | 156 | 0.12.22 | 12-26 18:13 → 12-27 06:18 | 2.1 分 |
| seal_detect | 156 | 0.12.22 | 12-26 18:13 → 12-27 06:18 | 2.2 分 |
| column_warp | 156 | 0.12.22 | 12-26 18:14 → 12-27 06:18 | 2.9 分 |
| column_band | 156 | 0.12.22 | 12-26 18:15 → 12-27 06:18 | 0.4 分 |
| column_end | 156 | 0.12.22 | 12-26 18:15 → 12-27 06:19 | 0.5 分 |
| column_geometry | 156 | 0.12.22 | 12-26 18:15 → 12-27 06:19 | 0.1 分 |
| row_segment | 156 | 0.12.22 | 12-26 18:16 → 12-27 06:19 | 14.0 分 |
| cell_shrink | 156 | 0.12.22 | 12-26 18:20 → 12-27 06:21 | 141.7 分 |
| cut_gate | 156 | 0.12.22 | 12-26 18:55 → 12-27 06:21 | 6.5 分 |
| glyph_match | 156 | 0.12.22 | 12-26 18:57 → 12-27 06:25 | 42.0 分 |
| glyph_near | 156 | 0.12.22 | 12-26 19:08 → 12-27 06:26 | 1.3 分 |
| rare_candidates | 156 | 0.12.22 | 12-26 19:09 → 12-27 06:26 | 7.1 分 |
| glyph_ocr | 156 | 0.12.22 | 12-26 19:11 → 12-27 06:27 | 29.9 分 |
| cell_traits | 156 | 0.12.22 | 12-26 19:41 → 12-27 06:27 | 1.9 分 |
| glyph_analyzer | 156 | 0.12.22 | 12-26 19:41 → 12-27 06:27 | 0.5 分 |
| align_ref | 156 | 0.12.22 | 12-26 19:42 → 12-27 06:27 | 0.1 分 |
| context_decide | 156 | 0.12.22 | 12-26 19:42 → 12-27 06:28 | 0.3 分 |
| cell_state | 156 | 0.12.22 | 12-26 19:47 → 12-27 06:29 | 1.2 分 |
| group_decision | 156 | 0.12.22 | 12-26 19:48 → 12-27 06:29 | 0.1 分 |
| char_decide | 156 | 0.12.22 | 12-26 19:48 → 12-27 06:35 | 134.0 分 |
| decide_gate | 156 | 0.12.22 | 12-26 20:37 → 12-27 06:35 | 0.1 分 |
| glyph_candidate_late | 156 | 0.12.22 | 12-26 20:38 → 12-27 06:35 | 0.5 分 |
| glyph_final | 156 | 0.12.22 | 12-26 20:39 → 12-27 06:35 | 0.3 分 |

## 基本信息

- 册：04
- 存包：2026-12-27T14:38:11Z；说明：KX 12-27 Vol 04 surgical splice: p7 (#32131二 merge), p48+p100 (#32136 6a/2a blank + 說文 split, slot-preserved). 49747 cells, 0 SHA mismatches, 0 stale_shrink
- 基线（存包时该册的 main）：`cv0.12.22-c6-g3-job32013-nosplice`
- 包：`products/988mhdsvsz/04/cv0.12.22-c6-g3-job32013-p7p48p100`（4241 个文件，66.5 MB）；取回 `guji products pack fetch 04 --label cv0.12.22-c6-g3-job32013-p7p48p100 --to <目录>`

## 版本

| cv | cv commit | 语料库 | 底库 | 字形库钉号 | 人裁指纹 | 中心库 rev（seed_admit 跑时） |
|---|---|---|---|---|---|---|
| 0.12.39 | 39061ab62b0d | 3 | — | 3 | — | 988mhdsvsz@main:3761939 |

## 册配置（存包时）

```yaml
id: "04"
title: 康熙字典 第04冊（哈佛燕京藏 v.4）
raw_dir: data_full/04
raw_pattern: "{page}.png"
source_rev: 1
references:
  - file: kx_wyg_kanripo_v04.txt
    label: kanripo-wyg
    form: text
    punct: none
    script: trad
    accuracy: low
    accuracy_evidence: "未量；Kanripo KR1j0048 文淵閣四庫本（非殿本），补字码 KR1098 记 𠀤，查不到的记 〓（约 0.3%）"
  - file: kx_cd_tongwen_v04.txt
    label: 同文书局光盘版
    form: text
    punct: none
    script: trad
    accuracy: mid
    use: fill           # 只补主参校本无字的位置（同第3册 12-17；字形忠实图形、与殿本订正处可能不同，只作内部补缺证人，授权未查清不进发布物）
    accuracy_evidence: "UniHan KANGXI 1.0 光盘（同文书局石印本谱系）；第3册 107 格 ref_gap 里 W 给字 39 格、人裁格上与图一致 75–77%；第4册 16 页试跑 ref_gap 45 格里补缺放行 8 格（12-19 KX）"
corpus: 3
glyph_pin: 3             # 12-22 GM4：跟现行包 #30771（g3）
cv_version: "0.12.9"   # 12-22 GM4：跟现行包 #30771(cv0.12.9-c3-g3-v04-r15-unvoid81-1222)走，与单上 override 逐项对过；原 0.11.31； 12-20 KX：升 0.11.31（frame_detect manual_cols/recall/geometry）；12-19 KX：升 0.11.30 与第3册一致（page_fill 3 须 cv≥0.11.27；0.11.27–30 新开关缺省关）；原冻结 0.11.24（档2）
period_prior: 92           # 小字行距；v03 p12/14/30/50/80 实测 92–95px，别册未量先沿用
col_pitch: 192             # 版框内宽约 1540px／8 大列（v03 实测）
page_kinds:
  roster: [7]   # 卷首部首目錄（大字「X部」短列；外部参考切分无注文行＋看图）
  cover: [1, 156]   # 前后书衣（12-07 全书普查看图）
params:
  align_ref:
    page_fill: 3          # 补缺本文字流补缺（同第3册；12-19 第4册 16 页试跑 ref_gap 放行 3→11）
  char_decide:
    symbol_shape_gap: true  # 参校位无字时判形独立作证放行 ○（cv PR #2824，同第3册）
  column_geometry: {col_kind_relax: true}   # 12-22 GM4：现行包 #30771 的 override
  cell_shrink:
    # 12-22 GM4 注：ring_read／circle_recall 为 false 是跟现行包 #30771 走（包里就是这样）；用户定带圈识别殿本、康熙都开，04 下次升版时要改回 true（告知 KX）。seam_open／recall_dash 同 #30771 override。
    frame_detect: {manual_cols: true, recall: true, geometry: true, seam_open: true, recall_dash: 0.6, ring_read: false, circle_recall: false}   # 12-20 KX：人钉列也找框、二遍放宽找细淡框、框几何进 cord（全册 A/B 框内格 8872→9680，无减少）；整列探书名八角框+圈并按真线位置抹框（CV2 12-10，原默认关、第3/4册从未开）；12-19 KX 第4册 16 页 A/B：5587 格只变 11 格，5 格错→对、4 格放行→待审，无误伤；识别用 char_patch 故框角不再压字
  border_detect:
    # 12-17 KX 第4册切分问题格：28/23/96 页列网(竖线)偏，人核竖线整串替换（右上原点 x，页中高处，升序）；
    # 23/96 页探到的假斜线会被「借最近探测线斜率」带歪，所以开 robust_slope
    vline_override_robust_slope: true
    vline_overrides:
      23: [248, 447, 630, 813, 1029, 1216, 1405, 1600, 1785]
      28: [188, 378, 565, 755, 945, 1144, 1339, 1528, 1724]
      96: [148, 332, 524, 722, 915, 1095, 1289, 1488, 1682]
      134: [125.7, 324.3, 516.7, 710.5, 888.5, 1089.7, 1284.6, 1461.5, 1665.8]   # 12-19 134:4 左行字被列窗切掉左半（5 号界线压在字上 15px）；其余界线按清空带中心重定
```

## 前后对比

（存包时没给 `--report <diff 目录>`）

## 记事

- 2026-12-27T14:38:44Z ★ 标为 main

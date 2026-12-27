# cv0.12.22-c8-g4-job32012-p9p10-v2

## 摘要

（存包时没给 `--summary`）

**各步运行**（产物 manifest，最近一轮先后）：

| 步 | 页 | cv | 最后一轮起 → 止（洛杉矶） | 耗时合计 |
|---|---|---|---|---|
| glyph_candidate | 83 | 0.12.16 | 12-22 20:49 → 12-22 20:50 | 3.3 分 |
| page_survey | 88 | 0.10.54、0.12.22 | 12-09 14:40 → 12-27 01:32 | 0.0 分 |
| invert_detect | 88 | 0.10.54、0.12.22 | 12-09 14:40 → 12-27 01:32 | 0.3 分 |
| border_detect | 88 | 0.12.22 | 12-26 18:10 → 12-27 01:32 | 8.5 分 |
| border_detect_gate | 88 | 0.12.22 | 12-26 18:12 → 12-27 01:32 | 1.1 分 |
| seal_detect | 88 | 0.12.22 | 12-26 18:12 → 12-27 01:32 | 2.0 分 |
| column_warp | 88 | 0.12.22 | 12-26 18:13 → 12-27 01:32 | 2.0 分 |
| column_band | 88 | 0.12.22 | 12-26 18:14 → 12-27 01:32 | 0.2 分 |
| column_end | 88 | 0.12.22 | 12-26 18:14 → 12-27 01:32 | 0.3 分 |
| column_geometry | 88 | 0.12.22 | 12-26 18:14 → 12-27 01:32 | 0.1 分 |
| row_segment | 88 | 0.12.22 | 12-26 18:15 → 12-27 01:33 | 3.4 分 |
| cell_shrink | 88 | 0.12.22 | 12-26 18:16 → 12-27 01:33 | 56.9 分 |
| cut_gate | 88 | 0.12.22 | 12-26 18:30 → 12-27 01:33 | 4.0 分 |
| glyph_match | 88 | 0.12.22 | 12-26 18:31 → 12-27 01:36 | 27.3 分 |
| glyph_near | 88 | 0.12.22 | 12-26 18:41 → 12-27 01:36 | 0.9 分 |
| rare_candidates | 88 | 0.12.22 | 12-26 18:42 → 12-27 01:37 | 4.9 分 |
| glyph_ocr | 88 | 0.12.22 | 12-26 18:44 → 12-27 01:37 | 23.3 分 |
| cell_traits | 88 | 0.12.22 | 12-26 19:07 → 12-27 01:37 | 1.0 分 |
| glyph_analyzer | 88 | 0.12.22 | 12-26 19:07 → 12-27 01:37 | 0.3 分 |
| align_ref | 88 | 0.12.22 | 12-26 19:08 → 12-27 01:37 | 0.1 分 |
| context_decide | 88 | 0.12.22 | 12-26 19:08 → 12-27 01:37 | 0.1 分 |
| cell_state | 88 | 0.12.22 | 12-26 19:12 → 12-27 01:38 | 0.7 分 |
| group_decision | 88 | 0.12.22 | 12-26 19:12 → 12-27 01:38 | 0.1 分 |
| char_decide | 88 | 0.12.22 | 12-26 19:53 → 12-27 01:39 | 56.1 分 |
| decide_gate | 88 | 0.12.22 | 12-26 20:07 → 12-27 01:39 | 0.0 分 |
| glyph_candidate_late | 88 | 0.12.22 | 12-26 20:07 → 12-27 01:39 | 0.4 分 |
| glyph_final | 88 | 0.12.22 | 12-26 20:08 → 12-27 01:39 | 0.2 分 |

## 基本信息

- 册：03
- 存包：2026-12-27T12:15:18Z；说明：KX 12-27 Vol 03 p9,10 manifest-fixed splice (fixes stale_shrink in uidsync #32066; 0 SHA256 mismatches across all 26 steps)
- 基线（存包时该册的 main）：`cv0.12.22-c8-g4-job32012-p9p10`
- 包：`products/988mhdsvsz/03/cv0.12.22-c8-g4-job32012-p9p10-v2`（2402 个文件，31.5 MB）；取回 `guji products pack fetch 03 --label cv0.12.22-c8-g4-job32012-p9p10-v2 --to <目录>`

## 版本

| cv | cv commit | 语料库 | 底库 | 字形库钉号 | 人裁指纹 | 中心库 rev（seed_admit 跑时） |
|---|---|---|---|---|---|---|
| 0.12.39 | 39061ab62b0d | 5 | — | 4 | — | 988mhdsvsz@main:3760939 |

## 册配置（存包时）

```yaml
id: "03"
title: 康熙字典 第03冊（哈佛燕京藏 v.3）
raw_dir: data_full/03
raw_pattern: "{page}.png"
source_rev: 1
references:
  - file: kx_wyg_kanripo_v03.txt
    label: kanripo-wyg
    form: text
    punct: none
    script: trad
    accuracy: low
    accuracy_evidence: "未量；Kanripo KR1j0048 文淵閣四庫本（非殿本），补字码 KR1098 记 𠀤，查不到的记 〓（约 0.3%）"
  - file: kx_cd_tongwen_v03.txt
    label: 同文书局光盘版
    form: text
    punct: none
    script: trad
    accuracy: mid
    use: fill           # 只补主参校本无字的位置；字形忠实图形、与殿本订正处可能不同，故只作内部补缺证人（12-17 KX）
    accuracy_evidence: "UniHan KANGXI 1.0 光盘（同文书局石印本谱系，道光修订）；03 册 107 格 ref_gap 里 W 给字 39 格，人裁格上与图一致 75–77%；授权未查清，不进发布物"
corpus: 5
glyph_pin: 4           # 12-23 GM2：钉 g4（退样本、换图、来路改正、改键后；排除21：待放行10＋用户人裁待复看4＋g3留7；换图后的正7放回）。04 仍 g3，不动
cv_version: "0.12.11"   # 12-22 GM4：升 0.12.11（含 circle_recall）；原 0.11.30（12-18 KX 圈内读字）
# page_switches：12-22 GM4 撤掉（原 44 页只开圈不开书名框）；改书层整册开圈＋书名框＋召回＋几何＋圈二遍（康熙专用，与第4册一致）
dev_set: [12, 14, 30, 50, 80]
period_prior: 92           # 小字行距；v03 p12/14/30/50/80 实测 92–95px，别册未量先沿用
col_pitch: 192             # 版框内宽约 1540px／8 大列（v03 实测）
page_kinds:
  roster: ["9-10"]   # 卷首部首目錄（大字「X部」短列；外部参考切分无注文行＋看图）
  cover: [1, 88]   # 前后书衣（12-07 全书普查看图）
params:
  align_ref:
    page_fill: 3          # 补缺本文字流补缺（cv f4fdcf3；03 册试跑 #28328 新放 26 格看图全对、无退步）
  char_decide:
    symbol_shape_gap: true  # 参校位无字时判形独立作证放行 ○（cv PR #2824，v0.11.27+；KX 第3册 14 格圈号，参校本此位缺、库首位巴/說/爲 等零散字）
  cell_shrink:
    frame_detect: {circle: true, shuming: true, ring_read: true, manual_cols: true, recall: true, geometry: true, circle_recall: true}   # 12-22 GM4：整册开圈＋书名框（如「韻」「補」小八角框）＋召回＋几何；圈二遍找回细淡偏心圈（58:5:11 十三），读不出或<0.6 分的圈不进标注层、留给判字卡确认
    side_rule_trim: {lost_bar: 0}   # v0.12.11 起 lost_bar 缺省开，已发布册先关，保持旧行为
```

## 前后对比

（存包时没给 `--report <diff 目录>`）

## 记事

- 2026-12-27T12:19:34Z ★ 标为 main

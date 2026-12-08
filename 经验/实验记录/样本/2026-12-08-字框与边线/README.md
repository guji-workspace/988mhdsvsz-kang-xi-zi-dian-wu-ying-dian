# 第 3 册 字框（圈／方框）与边线样本（12-08，给 CV2 做 2e 去框）

- cv 0.10.37 正式跑产物（book_defaults：big_head、grid_half_rules、ink {}）。
- `index.json`：48 个格，含 12-07 抽样图里点名的 59:3:16b、75:8:23、56:8:21a、53:8:22a、34:2:13a，
  另随机抽「增集韻註廣正說文」各 6 个（多为圈框／方框包字的字头与書名標記）。
- `patch/`：char_patch（2e 后、3a 读的图）；`column/`：所在列的 column_image；`cell_shrink/`：所在页的 cell_shrink 产物（bbox、flags）。
- `edgeline-03.json`：整册 char_patch 左右外缘 15% 内有 ≥70% 高的墨列的格（4,318／23,051），`[patch 名, L|R]`，是边线（界行／版框／框边）残留候选。
- 格号写法 `册:页:列:格`，patch 名 `p页c列s格.png`。
- `random3000.zip`：第 3 册 char_patch 随机 3000 个（seed 20261208，不挑），量误伤用。

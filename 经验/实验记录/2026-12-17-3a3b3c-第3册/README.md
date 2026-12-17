# 第3册 补做 GM 3a–3c（2026-12-17，KX）

背景：v0.1 出站时第三步没做。12-10 那批 214 个「AI 判字」是 2c 字形库看图标签，不是 3a。

## 3a（文意字组，口径 12-13：只判登记字组、AI 不看图）
- 范围：第3册待审 188 格里，机器首选或整理本字落在登记字组（日曰、千干、己已巳、戍戌）的格，共 10 格；其中 ref_ocr_diff 两格（23:7:23、47:4:24a）属硬拦项，不送。
- 做法：`guji text wenyi-batch prep/gate/finish`，两路独立子会话盲判；坑：vol 要写成 `"3"` 才能让 prep 读 `3.char.json`（本书文件名是 03.char.json，我用符号链接），但 finish 要用 `"03"` 才取得到产物包，所以 gate.json 里把 vol/cell 改成 03 再 finish。
- 结果（`3a/gate-*.json`）：放行 5（52:7:6a、52:7:14a、75:5:6a 日；56:5:21b 干；75:3:13b 己），留审 3（67:1:2b 两路分歧；75:5:21b 戊/戌 中置信；55:1:2a 曰/臼 开放填字，两路分歧）。批 `kx-3a-03-20261217-{ry,qg,jys,wushu,open}`，已推库（网站待审 188→183）。撤销：`ruling_void --kind confirm --batch kx-3a-03-20261217-<组>`。
- confirm 事件在 `feedback/decisions/pending/`，`db sync --only` 要带目录 `feedback/decisions/pending/`（带文件名会被拒）。

## 3b/3c（一遍同出）
- 脚本：本目录 `build_segments_kx.py`（在 manager 的 build_segments_v2 上把无 a/b 后缀的大字用 ⟪⟫ 标出）、`prompt_3b_kx.md`（字典体例提示词）、`run3c_kx.py`（回挂）。
- 体例：卷首题【卷】；部首题、画数题【題】；每个字头条目独占一段；音切、引文用《》「」；小注与正文不分。
- 13 段（约 1800 字/段）、4 个子会话；汉字流机检（check_out）全过；`local_check --dev` 全过。punct 11319 条、entity 457 条。
- 3c 回挂 book-index：唯一候选且非单字的 229 条 matched；单字人名与邦名（湯、明、宋、唐…）不回写，剩 228 条 new_candidate。
- book-text dev：5cd6099e（punct/entity 0.1.0）、e5cd942a（entity 0.1.1）。
- 已知缺口：第 11 页（一部首条）字头「一」在字格流里缺失（col 4 前两格 lead_blank，疑切分把大字「一」当空白）；字头与「古文X」都是大字，3b 不区分；标点没有人审，全靠模型一遍。
- 改字后局部重标：`scripts/book-text/punct_redo.py`（book-text 仓）。

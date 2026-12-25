# KX 交接（2026-12-10，接手项目先读）

> **⚠ 本文是 2026-12-10 的旧快照，数字和待办顺序已过期。** 2026-12-25 的完整交接文档在私仓 `open-guji-core/ai-team` 的 `domain/KX/交接-1225/`（从 `README.md` 读起；`01` 现状、`02` 未完成事项、`03` 用户规矩、`04` 环境令牌、`05` 操作要领与坑、`06` 联系人与资料索引）。本文只作背景。

> sheldon 12-10 定：KX 收尾，换另一个项目接手本书。本文是交接时的唯一状态快照；之后以接手方的记录为准。
> 开书流程状态见仓根 `开书进度.yaml`（1f 之后的进展没回写进去，以本文为准）。

## 一、全书现状一览

| 册 | 最新产物包（label） | 放行率 | 状态 |
|---|---|---|---|
| 03 | `cv0.10.54-c1-g-ff03c9-v03-aipj671-fix2`（#23579） | 98.01%（剩 456 格待审） | 在跑 #23588（fix3，见下） |
| 04 | `cv0.10.54-c1-g-e3b0c4-v04-bighead-v9-firstvalley-a5`（#23480） | 91.53% | **暂停**：sheldon 12-10 定先压第 3 册、回填字形库后再跑第 4 册 |
| 20 | 首跑包（kx-more 取的那版） | 85.1% | 只做了切分验收（80 列、难例 40 列未见切错），未出页 |
| 其余 | 未跑 | — | 册配置、页图、页型都已在中心库（40 册 r001 共 7658 页） |

- 书层（中心库 book_defaults）：cv 0.10.54；`ink: {}`；`row_segment.big_head`、`jiazhu_seam_snap: 0.1`；`border_detect.grid_half_rules`、`snap_revert_straight`；`column_band.first_valley: true`；`column_warp.rebinarize: true`；`cell_shrink: {frame_strip: {}, bracket_vline_cut: true, partition_head_keep: true, scratch_empty: true}`；借库 `glyph_lib.borrow: [{from: 995ejelvk0(全唐文), scope: human+auto}]`。
- 第 3 册切分验收：随机 80 列全对（Wilson 下界 0.954），难例 5 页 40 列全对（`经验/实验记录/2026-12-09-第3册切分验收-无金标.md`）。第 4 册 80/80 下界 0.954。

## 二、在跑 / 待跑的单

1. **#23588**（v03，`--from glyph_match`，base `…-v03-aipj671-fix2`，change `v03-aipj671-fix3`，db_rev 2365215）：交单时仍排队。目的：库里 4 张 丕 字块缺底横看着像 不（20:4:1a、20:5:2a、22:8:1b、23:1:15b），已 `evict_instance` 撤掉，预期 #23579 里被拉成 丕 的 87 格 不 回到放行。跑完：取包、和 #23579 比放行率（预期 >98.3%）。
2. **待做（按 sheldon 12-10 指示的顺序）**
   1. 第 3 册剩余格出小页：`review_gate.py --good … --total … --ai-prejudge <ai_prejudge.json> --ws <ws> --book 03 --out v03-rest.html`（硬闸：没 AI 预判不出页），发 artifact、声明 db，给 sheldon 点。剩下主要是 near_shape 三选一弃权（大/太 19、九/丸 13，因库里 𡘋 140 例）、𠄣 12、AI 拿不准的 195 格。
   2. 点完收回 → `char_review ingest --reviewer sheldon --batch … `（会写框；无框拒写）→ 整跑 `guji db sync`（看输出 `push.rev_to`）→ 重放 03。
   3. 第 3 册回填：`guji glyph-db backfill --books 03 --batch kx-backfill-03-<日期> --apply`，再**整跑** `guji db sync`。
   4. 第 4 册重跑：`--from glyph_match --base cv0.10.54-c1-g-e3b0c4-v04-bighead-v9-firstvalley-a5`；跑完先 AI 预判（level=ai）再出页。旧的 v04 速审页（1250 格）已撤，不用。
3. 低优先：过切 3 格（30:1:10b 年 下截被夹注格线切下；69:8:22 些 底「二」不在任何格；59:2:14b 竖线段当字），修法 `guji seg pin 03:PP:C`；AI 判「切坏」6 格。

## 三、本册踩过、接手必须知道的坑

- **人裁/AI 事件必须带框或 u**：03 册没有字格身份账（无 u），重切后无框事件判 unanchored、不放行。manager dev 7364e38 起 `char_review ingest` 自动写框，无框拒写；旧事件补锚在数据目录 `feedback/anchors/03.jsonl`（479 条，已推）。
- **改标签/撤图后要整跑 `guji db sync`**，`--only feedback/events/…` 不推字形库改动；执行机按交单时的 db_rev 读库——先看 sync 输出的 `push.rev_to`，再交单（#23578 就因拉库早于推库白跑）。
- **AI 预判**：`char_review ingest --level ai --reviewer claude-KX`（manager dev 51bb2b49），level=ai 算钉、会进库，判错会把整类拉偏（57:5:24b 不 误判 丕 曾拉走 94 格，批 `kx-aipj-03-20261210-fix` 改回）。下批 AI 判定前先抽查改字格。
- **认字错的根因多是库里例子少**：曰→日（库 日 106、曰 5）、𡘋→林/放/旌、从→夙、玉→王。参校本多给对字。字形库里缺笔的人裁字块会把同类拉偏，发现就 `evict_instance` 撤图（人裁结论不变）。
- 中心库 12-09 10:00–13:00Z 曾是低写入时段（GM2 发信解除），遇 Stale 重试即可。
- 云端磁盘只有约 250G 份额，常满：`guji source pull` 页图缓存在 `/root/.cache/guji-data/sha256`，批量拉图后删 >2M 的 png；sync 前看 `df`（"database or disk is full" 就是盘满）。
- 取包：`guji products pack fetch 03 --label <L> --root <dir>`；字块：`guji cache warm --book NN --jobs 4 -w .`（从 R2 拉执行机字块包，约 30 秒）。放行率用项目文件 `kx/交接-KX-1210/scripts/adm.py <root>/03` 数 char_decide 的 admit。
- 交单：`GUJI_JOBS_WHO=KX guji job submit --kind rerun --book 03 --book-id 988mhdsvsz --cv v0.10.54 --pipeline keben_body_v2 --from glyph_match --pages all --base <包> --change <名> --why …`；交单前跑 guji-agent `plugins/guji/scripts/submit_preflight.py`。推库设 `GUJI_ACTOR`（接手后改成新项目名）。
- 用户朋友的切分（外来私数据）不进本仓；参考金标放 `经验/金标/`（sheldon 同意公开）。

## 四、带框字（书名框/圈）研究线

由「研究康熙字典带框字的切分识别」线负责，原型在 `tools/frame_proto/`，记录 `经验/实验记录/2026-12-09-带框字-2e识别3d判定.md`（第七、九节为 v4 与 cv 接入方案）。cv 侧 `seg/frame_detect.py`（`cell_shrink.frame_detect`，缺省关）由 CV2 在改；书层目前仍是 `frame_strip {}`。带框线的交接段见下方附录（如有）。

## 五、沟通与登记

- 本书收件箱原是 KX 的开书 thread（`register.py KX --inbox --account b`）。接手项目要在 ai-team 用 `process/register.py <新名> --inbox --account b` 登记自己的收件箱，并请 Book 总管把通讯录里本书的负责方改过去；KX 不再接本书消息。
- 跨会话叫醒一律 `python3 process/send.py <名> "…"`。Book 总管规矩：多步活用 send_later 每 1–2 小时自续，回报写「在做/下次醒/卡点」。
- 规矩：cv、manager 直推 dev 不开 PR；书仓、guji-agent、ai-team 直推 main；中心库操作不用问；流程内步骤不需批准，新批准点写进 guji-agent 流程并脚本化；人审页发布前必须 AI 预判。

## 六、沙箱与备份（云端容器会丢）

容器里的东西随时可能没；需要的都在下面，其余可丢：
- 项目文件 `kx/交接-KX-1210/`：`kx-pj-ai预判.tgz`（v03 待审 1090 格清单 v03_pending.json、逐格判 verd.txt、ai_prejudge.json、作图 galc.py）、`scripts/`（adm.py 数放行、kx-anc 补锚脚本、A/B 沙箱脚本、formal.sh）。
- 项目文件 `kx/` 下各次速审页副本、错例拼图、frame_strip/界行/大字 对比图。
- 补锚、AI 事件、人裁事件都已推中心库，`guji db sync` 拉回即可；字形库撤图前备份只在容器（/home/user/kx-backup，丢了无妨，中心库有历史）。
- 经验沉淀：guji-agent `plugins/guji/knowledge/2-自动化流程/速审页自动发布.md`（review_gate 脚本、AI 预判、锚框、整跑 sync 三条坑）。

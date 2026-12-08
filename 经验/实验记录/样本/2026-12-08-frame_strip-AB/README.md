# 第 3 册 cell_shrink.frame_strip 开关前后（cv2/frame-strip 9fb58291，12-08 KX 跑）

- 底：cv 0.10.37 正式产物（big_head、grid_half_rules、ink {}）；臂：同产物只开 `cell_shrink: {frame_strip: {}}` 重跑 cell_shrink（不叠 bracket_vline_cut）。
- 整册 88 页 23,051 字块，**有变化 2,350 格**（像素不同），无字块增删。`changed.json` 是全清单（`pair` 为真的有图）。
- `pairs/`：随机 600 格左右拼（左＝关，右＝开，中间灰条）。
- KX 粗看 60 格见到的误伤：68:6:5a「囘」外框（囗）被剥、26:8:9b「闔」與 74:4:21a「闥」的門被剥、56:4:19a「體」左半丢。

## 第二轮（cv2/frame-strip 135e0e67，含 e2ce2d1）
- 有变化 **2,270 格**；上轮报的囘／闔／闥／體四格不再变。`changed.json`、`pairs/` 已换成本轮。KX 看 80 张未见误伤。

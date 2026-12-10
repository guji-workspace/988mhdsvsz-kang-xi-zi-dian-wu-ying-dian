# 康熙字典 v03 找框重放包（KX 备，2026-12-10）

12 页（18 23 31 40 43 46 49 51 54 70 71 77）最小工作区，cell_shrink 一步可直接重放。原图 ws/data_full/03/<页>.png（灰度原图；书层 ink:{}），
书层配置 data/main/988mhdsvsz/{books/03.yaml,config/book_defaults.yaml}，上游产物 products/03/<step>/，列图 cache/03/column_{image,raw,banded}/。
不含令牌；不需要网络。

跑：`CV=/path/to/open-guji-cv ./run.sh '{}'`（python 需有 cv2/numpy/torch 等 cv 依赖；第一个参数是 frame_detect 覆盖 JSON）
产物在 out/03/cell_shrink/p00NN.json（in_frame），字块在 outcache/03/char_patch/pNNNNcCCsSS.png。
KX 已验：cv dev d6acff89（＝994152a 行为）重放的 in_frame 与全部 5861 个字块和整册跑逐字节相同。

对比图：`python tools/mont.py ids.json out.png cacheA,cacheB`（ids.json＝[[格号,标签],...]，格号 03:页:列:槽）

## 关注格
- 原 9 格（994152a 仍留帽/底）：03:23:1:3b 03:23:5:18b 03:31:1:20a 03:40:5:14a 03:43:1:11a 03:49:3:3b 03:51:2:12b 03:70:1:13a 03:77:1:23b
- 削笔：03:46:8:23b 三（各版都坏）、03:54:4:2b 譌（994152a 首尾兜底剥）、03:49:8:10b 三、03:71:5:19a 二（bad0b20 才坏）
- bad0b20 新变脏（本包只含 p18）：03:18:8:23b 集韻

## 取包
`cat replay.part.* > kx-frame-replay-v03-12p.tgz && sha256sum -c SHA256SUMS && tar xzf kx-frame-replay-v03-12p.tgz`（得 kx-frame-replay/）。
KX 已在无令牌干净环境用 cv dev d6acff89 验：12 页 4100 个字块与整册跑逐字节相同。此分支只放重放数据，不合 main。

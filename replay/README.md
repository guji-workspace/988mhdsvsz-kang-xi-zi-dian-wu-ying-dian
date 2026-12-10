# 康熙字典 v03 找框重放包（KX 备，2026-12-10）

29 页（14 15 16 17 18 23 26 30 31 35 39 40 43 46 49 51 52 54 56 61 64 67 70 71 72 73 77 80 81）最小工作区（12 页基础包＋17 页增补包 add1），cell_shrink 一步可直接重放。原图 ws/data_full/03/<页>.png（灰度原图；书层 ink:{}），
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

## 增补 add1（12-10 04:1x，d480b5d 伤字页）
解基础包后再解 add1 到同一目录（覆盖 run.sh、README）：`cat replay-add1.part.* > add1.tgz && sha256sum -c SHA256SUMS-add1 && tar xzf add1.tgz`。
伤字格：16:1:4a、39:6:7a 十，81:2:13a 子，14:1:3a 古，67:6:3b 世，81:4:2b 豩，64:3:9b 宰，35:3:6a、35:2:22a 彙，81:4:1b 篇，15:8:5b 歷，56:2:1a 太，30:1:4a 居，14:8:23b 正，26:4:19b 去，35:2:21a 字；圈：80:6:19 士、61:7:23 士、72:1:10 增。
d480b5d 新脏：15:8:2a 韻、16:8:3b 會、17:2:21b 易、30:7:22a 會、52:1:20a 陸、73:8:7b 包、77:6:16b 二。

## 取包
基础包：`cat replay.part.* > kx-frame-replay-v03-12p.tgz && sha256sum -c SHA256SUMS && tar xzf kx-frame-replay-v03-12p.tgz`；
再解增补：`cat replay-add1.part.* > add1.tgz && sha256sum -c SHA256SUMS-add1 && tar xzf add1.tgz`（同目录，覆盖 run.sh/README）。
KX 已在无令牌干净环境用 cv d6acff89 验：29 页 9550 个字块与整册跑逐字节相同。此分支只放重放数据，不合 main。

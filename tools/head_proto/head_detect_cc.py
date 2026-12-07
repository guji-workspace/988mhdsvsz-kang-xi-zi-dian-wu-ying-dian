"""字头探测原型 v3（连通域）：笔画连通块横跨中缝（左过 45%、右过 55%）的，归大字；按竖向空隙分成一个个字。
用法：cc.py <产物/03> <原图目录> <输出目录> <页...>"""
import json, sys, os
import numpy as np
import cv2
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(__file__))

def columns(prod, p, W, H):
    """列框：取 border_detect 的竖线（x 从右量），相邻两线之间是一列；上下取版框。"""
    b = json.load(open(f'{prod}/border_detect/p{p:04d}.json'))['borders']
    ym = H / 2
    xs = sorted(W - (v['x_at_top'] + v['slope'] * ym) for v in b['verticals'])
    top = b['top']['y_at_right']; bot = b['bottom']['y_at_right']
    return [(i, xs[i], xs[i + 1], top, bot) for i in range(len(xs) - 1)]

def detect(gray, col, pitch=92):
    _, x0, x1, y0, y1 = col
    x0, x1, y0, y1 = int(x0) + 8, int(x1) - 8, int(y0) + 25, int(y1) - 25   # 避开上下版框粗线
    H, W = gray.shape
    x0, x1, y0, y1 = max(0, x0), min(W, x1), max(0, y0), min(H, y1)
    if y1 - y0 < 3 * pitch or x1 - x0 < 60:
        return []
    ink = np.ascontiguousarray((gray[y0:y1, x0:x1] < 120).astype(np.uint8))
    h, w = ink.shape
    n, lab, st, _ = cv2.connectedComponentsWithStats(ink, connectivity=8)
    hit = np.zeros(h, bool)
    for i in range(1, n):
        cx, cy, cw, ch, area = st[i]
        if cw < 15 or area < 60:            # 细竖线（书名括线）、噪点
            continue
        if ch < 14 and cw > 0.7 * w:         # 横贯的细横线（版框、界行残段）
            continue
        if cx < 0.45 * w and cx + cw > 0.55 * w:
            if ch > 2.2 * pitch:            # 太高的是括线连成的框，不是字
                continue
            hit[cy:cy + ch] = True
    # 竖向连成段；段间空白 < 0.12 小字行就并
    segs = []
    for y in np.flatnonzero(hit):
        if segs and y - segs[-1][1] <= int(pitch * 0.12):
            segs[-1][1] = y
        else:
            segs.append([y, y])
    # 一个大字的笔画可能断成上下两截（兗、㝁）：相邻两截合起来不超过 2 小字行就并
    merged = []
    for a, b in segs:
        if merged and (b - merged[-1][0]) <= 2.0 * pitch and (merged[-1][1] - merged[-1][0]) < 1.4 * pitch and (b - a) < 1.4 * pitch:
            merged[-1][1] = b
        else:
            merged.append([a, b])
    opened = cv2.morphologyEx(ink, cv2.MORPH_OPEN, np.ones((1, 11), np.uint8))   # 去细竖线（括线）
    out = []
    for a, b in merged:
        if b - a < pitch * 0.9:              # 太矮：夹注里偶尔横跨的长横、书名括线角
            continue
        prof = opened[a:b + 1].sum(axis=0)
        if prof[int(w * 0.35):int(w * 0.65)].min() == 0:   # 中缝有一条白缝通到底：是夹注两行（被括线连起来），不是大字
            continue
        cols_ink = np.flatnonzero(prof > 0)
        if len(cols_ink) == 0 or (cols_ink[-1] - cols_ink[0]) < 0.55 * w:   # 字身窄：是居中的单行小字（「古文」之类），不是大字
            continue
        out.append((x0, y0 + a, x1, y0 + b))
    return out

if __name__ == '__main__':
    prod, raw, outd, pages = sys.argv[1], sys.argv[2], sys.argv[3], [int(x) for x in sys.argv[4:]]
    os.makedirs(outd, exist_ok=True)
    allh = []
    for p in pages:
        im = Image.open(f'{raw}/{p}.png').convert('RGB'); g = np.array(im.convert('L')); W = g.shape[1]
        d = ImageDraw.Draw(im); hs = []
        for col in columns(prod, p, W, g.shape[0]):
            for bx in detect(g, col):
                hh = bx[3] - bx[1]; hs.append(int(hh))
                d.rectangle(bx, outline=(0, 170, 0) if hh <= 200 else (230, 0, 0), width=6)
        allh += hs
        print(p, len(hs), sorted(hs))
        w, h = im.size; im = im.crop((0, int(h * 0.18), w, int(h * 0.9))); im.thumbnail((900, 1300)); im.save(f'{outd}/c{p:03d}.jpg', quality=80)

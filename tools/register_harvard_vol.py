#!/usr/bin/env python3
"""康熙字典（988mhdsvsz）：哈佛 IIIF 一册的原图 zip 已存 R2 源件区，在云端拆对开页、登记页表。

等价于 `guji source ia --splits …`，只是源件不是 IA 而是用户本机传上 R2 的 zip
（source/orig/988mhdsvsz/<NN>/harvard-drs17752267-v<NN>.zip，内含 vNN/NNNN.jpg、SHA256SUMS、sizes.json）。

用法（云端 /opt/guji-venv）：
    python tools/register_harvard_vol.py <NN> --work <目录> [--dry-run]
步骤：取 zip → `guji source spreads` 出拆页表与核对图（先人看核对图） → 加 --publish 才发布页表。
令牌：GUJI_DATA_TOKEN（写时用正式令牌），不打印。
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
from argparse import Namespace
from pathlib import Path

BOOK_ID = "988mhdsvsz"
MANIFEST = "https://nrs.lib.harvard.edu/URN-3:FHCL:4339956:MANIFEST:2"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("vol")
    ap.add_argument("--work", required=True)
    ap.add_argument("--publish", action="store_true", help="发布页表（不加只取件、出拆页表与核对图）")
    ap.add_argument("--by", default="KX")
    a = ap.parse_args()

    from guji_manager import cli_source as C
    from guji_manager.datastore import packs as PK
    from guji_manager.datastore import sources as S

    vol = S.norm_vol(a.vol)
    work = Path(a.work)
    work.mkdir(parents=True, exist_ok=True)
    name = f"harvard-drs17752267-v{vol}.zip"
    z = work / name
    key = S.orig_key(BOOK_ID, vol, name)
    src = C._src()
    if not z.exists():
        n = PK.fetch_file(key, z, src=S._MainBucket(src))
        print(f"取回 {key}：{n} 字节")
    splits = work / f"splits-v{vol}.json"
    sheet = work / f"sheet-v{vol}.png"
    if not splits.exists():
        subprocess.run(["guji", "source", "spreads", str(z), "--vol", vol, "--out", str(splits),
                        "--sheet", str(sheet)], check=True)
    if not a.publish:
        print(f"先看核对图 {sheet}，没问题再加 --publish")
        return 0

    rec = S.local_source(z, MANIFEST)
    rec["r2"] = key
    rows = json.loads(splits.read_text(encoding="utf-8"))
    pages, blobs = S.build_from_zip(z, splits=C._load_splits(rows, vol))
    print(f"生成 {len(pages)} 页（{sum(len(b) for b in blobs.values()) / 1e6:.1f} MB）")
    table = S.new_table(BOOK_ID, vol, ws=BOOK_ID, book=f"vol{vol}", sources=[{"key": "s1", **rec}], pages=pages)
    import zipfile
    with zipfile.ZipFile(z) as zf:                      # 拆页要源图宽高：zip 里带的 sizes.json → {"s1:<叶>": [w, h]}
        sj = next(n for n in zf.namelist() if n.endswith("sizes.json"))
        sizes = json.loads(zf.read(sj))
        prefix = sj[: -len("sizes.json")]
    sz = work / f"src-sizes-v{vol}.json"
    sz.write_text(json.dumps({f"s1:{prefix}{k}": v for k, v in sizes.items()}), encoding="utf-8")
    args = Namespace(dry_run=False, by=a.by, no_pagemeta=False, src_sizes=str(sz), no_detect=False)
    C._finish(src, args, table, blobs, "哈佛 IIIF 原图（用户本机下载、R2 源件 zip），对开按书脊拆半叶")
    return 0


if __name__ == "__main__":
    sys.exit(main())

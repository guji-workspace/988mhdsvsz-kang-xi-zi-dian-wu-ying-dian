import json,glob,sys,random
sys.path.insert(0,'/home/user/kx-head')
import numpy as np
from PIL import Image, ImageDraw
from head_detect_cc import detect, columns
prod,raw,vol=sys.argv[1],sys.argv[2],sys.argv[3]
allc=[]; allp=[]; onlyc=[]; onlyp=[]
for f in sorted(glob.glob(f'{prod}/row_segment/p*.json')):
    p=int(f[-9:-5])
    g=np.array(Image.open(f'{raw}/{p}.png').convert('L')); W=g.shape[1]
    try: cols=columns(prod,p,W,g.shape[0])
    except Exception: continue
    big=[]
    for c in json.load(open(f))['cells']['columns']:
        for x in c['cells']:
            if 'big_head' in (x.get('flags') or []):
                ys=[pt[1] for pt in x['quad_page']]; xs=[W-pt[0] for pt in x['quad_page']]
                big.append((min(xs),min(ys),max(xs),max(ys)))
    pro=[bx for col in cols for bx in detect(g,col)]
    def ov(a,b):
        ix=max(0,min(a[2],b[2])-max(a[0],b[0])); iy=max(0,min(a[3],b[3])-max(a[1],b[1])); return ix*iy
    hit=lambda a,bs: any(ov(a,b)>0.3*(a[2]-a[0])*(a[3]-a[1]) for b in bs)
    T=lambda a:(p,)+tuple(int(v) for v in a)
    allc+=[T(b) for b in big]; allp+=[T(a) for a in pro]
    onlyc+=[T(b) for b in big if not hit(b,pro)]; onlyp+=[T(a) for a in pro if not hit(a,big)]
print(vol,'cv',len(allc),'原型',len(allp),'只cv',len(onlyc),'只原型',len(onlyp))
json.dump({'allc':allc,'allp':allp,'onlyc':onlyc,'onlyp':onlyp},open(f'/home/user/kx-head/diff{vol}.json','w'))

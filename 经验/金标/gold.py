# 朋友框 → 本书页面坐标（左上原点），按外框上下沿定比例、左外框定 x
import json,sys,numpy as np
from PIL import Image
vol,prod=sys.argv[1],sys.argv[2]
mp=json.load(open('/home/user/kx-align/pagemap-v03-40.json'))
def fframe(path):
    a=np.asarray(Image.open(path).convert('L'))<128; H,W=a.shape
    r=np.where(a.mean(1)>0.45)[0]; r=r[(r>H*.03)&(r<H*.97)]
    c=np.where(a.mean(0)>0.45)[0]; c=c[(c>W*.03)&(c<W*.97)]
    return r.min(),r.max(),c.min()
out={}
cache={}
for k,(ch,q) in mp.items():
    v,p=k.split('/')
    if v!=vol: continue
    try: b=json.load(open(f'{prod}/border_detect/p{int(p):04d}.json'))['borders']
    except FileNotFoundError: continue
    W=b['width']; top=b['top']['y_at_right']+b['top']['top_outer_offset'] if 'top_outer_offset' in b['top'] else b['top']['y_at_right']+b['top_outer_offset']
    bot=b['bottom']['y_at_right']+b['bottom_outer_offset']
    xs=sorted(W-v_['x_at_top'] for v_ in b['verticals']); left=xs[0]-(b['v_outer_offset'] if b.get('v_outer_side')=='left' else 0)
    if ch not in cache: cache[ch]=json.load(open(f'/home/user/kx-friend/x/{ch}/project.json'))
    ft,fb,fl=fframe(f'/home/user/kx-friend/x/{ch}/pages/{q:03d}.png')
    s=(bot-top)/(fb-ft)
    # x 偏移：按版框内墨的列投影互相关（两边都先二值）
    g=np.asarray(Image.open(f'/home/user/988mhdsvsz-kang-xi-zi-dian-wu-ying-dian/data_full/{vol}/{int(p)}.png').convert('L'),dtype=np.float32)
    band=g[int(top):int(bot)]; prof=(band<np.percentile(band,95)*0.6).mean(0)
    fa=np.asarray(Image.open(f'/home/user/kx-friend/x/{ch}/pages/{q:03d}.png').convert('L'))<128
    fp=fa[ft:fb].mean(0); xs_f=np.arange(len(fp))
    fps=np.interp(np.arange(0,len(fp)*s)/s,xs_f,fp)   # 换到本书比例
    best=(-1e9,0)
    for off in range(-400,int(len(prof))):
        a=prof[max(0,off):off+len(fps)]; b=fps[max(0,-off):max(0,-off)+len(a)]
        if len(a)<len(fps)*0.7: continue
        c=float(((a-a.mean())*(b-b.mean())).mean()/(a.std()*b.std()+1e-9))
        if c>best[0]: best=(c,off)
    xcorr,off=best; left=off+s*fl  # 朋友 x → off + s*x
    boxes=[]
    for bx in cache[ch][str(q-1)]['type']:
        x,y,w,h,cls=bx[:5]
        boxes.append(dict(cls=cls,order=bx[7],score=round(bx[5],3),x0=round(left+s*(x-fl)),y0=round(top+s*(y-ft)),x1=round(left+s*(x+w-fl)),y1=round(top+s*(y+h-ft))))
    out[int(p)]=dict(friend=[ch,q],scale=round(s,4),xcorr=round(xcorr,3),boxes=boxes)
json.dump(out,open(f'gold-{vol}.json','w'))
print(vol,len(out),'pages')

import json
FR=json.load(open('/home/user/kx/frame/all/frames.json'))
def cells(p):
    d=json.load(open(f'/home/user/kx/prod/03/cell_shrink/p{p:04d}.json'))['char_index']
    W=json.load(open(f'/home/user/kx/prod/03/border_detect/p{p:04d}.json'))['borders']['width']
    for col in d['columns']:
        for c in col['chars']:
            x0,y0,x1,y1=c['bbox_page']; yield c, (W-1-x1, y0, W-1-x0, y1)
def inframe(p):
    out={}
    fr=FR.get(str(p)) or []
    for c,(a,b,cc,d) in cells(p):
        cx,cy=(a+cc)/2,(b+d)/2
        for k,f in enumerate(fr):
            if f['x0']<=cx<=f['x1'] and f['y0']<=cy<=f['y1']:
                out[c['id']]=(k,f); break
    return out

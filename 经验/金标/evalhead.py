import json,sys
g=json.load(open(sys.argv[1])); d=json.load(open(sys.argv[2]))
def ov(a,b):
    ix=max(0,min(a[2],b[2])-max(a[0],b[0])); iy=max(0,min(a[3],b[3])-max(a[1],b[1])); return ix*iy
def iou(a,b):
    i=ov(a,b); u=(a[2]-a[0])*(a[3]-a[1])+(b[2]-b[0])*(b[3]-b[1])-i; return i/u if u else 0
pages=set(int(p) for p in g)
def split(b):
    w=b['x1']-b['x0']; h=b['y1']-b['y0']
    if w<120: return []
    n=round(h/w)
    if n<1 or n>3: return []
    return [(b['x0'],b['y0']+i*h/n,b['x1'],b['y0']+(i+1)*h/n) for i in range(n)]
gold={int(p):[c for b in v['boxes'] if b['cls']=='text' for c in split(b)] for p,v in g.items()}
for name in ['allc','allp']:
    pred={}
    for t in d[name]: pred.setdefault(t[0],[]).append(t[1:])
    P=[p for p in pred if p in pages]
    G=sum(len(gold[p]) for p in pages if p in pred or True)
    tp=0;n=0;ious=[];miss=[];fp=[]
    for p in pages:
        ps=pred.get(p,[]); n+=len(ps)
        for a in gold[p]:
            best=max([iou(a,b) for b in ps],default=0)
            if best>=0.5: tp+=1; ious.append(best)
            else: miss.append((p,)+tuple(a))
        for b in ps:
            if max([iou(a,b) for a in gold[p]],default=0)<0.5: fp.append((p,)+tuple(b))
    import statistics
    print(name,'gold',G,'pred',n,'TP',tp,'recall %.3f'%(tp/G),'precision %.3f'%(tp/n if n else 0),'median IoU %.2f'%statistics.median(ious))
    json.dump({'miss':miss,'fp':fp},open(f'err-{name}.json','w'))

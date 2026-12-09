"""康熙字典殿本 书名框（八角框）页级探测原型 v2（KX 12-09）。
候选：①短横线（帽） ②「/」斜角（帽与版框上沿重合时只剩斜角）。对每个候选按帽左端搜 c、x1，再用行/列前缀和一次扫完 y1，
八角轮廓八段（上、下、左、右、四斜角）各算墨覆盖率，全部过线才认框。"""
import cv2, numpy as np, sys, json
def binar(g, C=12):
    return cv2.adaptiveThreshold(g,255,cv2.ADAPTIVE_THRESH_GAUSSIAN_C,cv2.THRESH_BINARY_INV,41,C)
def hcands(b, kl=24, wmin=30, wmax=95):
    bb=cv2.morphologyEx(b,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_RECT,(7,1)))
    hs=cv2.morphologyEx(bb,cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_RECT,(kl,1)))
    n,lab,st,_=cv2.connectedComponentsWithStats(hs,8)
    return [(int(st[i][0]),int(st[i][1]+st[i][3]//2),'L') for i in range(1,n) if wmin<=st[i][2]<=wmax and st[i][3]<=7]
def dcands(b, L=9):
    out=[]
    for side in ('L','R'):
        k=np.zeros((L,L),np.uint8)
        for i in range(L):
            if side=='L': k[i,L-1-i]=1    # 「/」左上角：右上端＝帽左端
            else: k[i,i]=1                # 「\」右上角：左上端＝帽右端
        o=cv2.morphologyEx(b,cv2.MORPH_OPEN,k)
        n,lab,st,_=cv2.connectedComponentsWithStats(o,8)
        for i in range(1,n):
            x,y,w,h,a=st[i]
            if 8<=w<=24 and 8<=h<=24 and a<=6*max(w,h):
                out.append((int(x+w-1) if side=='L' else int(x),int(y),side))
    return out
class Scorer:
    def __init__(s,b):
        s.dc=cv2.dilate(b,np.ones((5,1),np.uint8))>0   # 横线：竖向放宽
        s.ds=cv2.dilate(b,np.ones((1,5),np.uint8))>0   # 竖线：横向放宽
        s.dd=cv2.dilate(b,np.ones((3,3),np.uint8))>0
        s.R=np.pad(np.cumsum(s.dc,1),((0,0),(1,0)))
        s.C=np.pad(np.cumsum(s.ds,0),((1,0),(0,0)))
        s.H,s.W=b.shape
    def hcov(s,y,xa,xb):   # [xa,xb]
        if xb<xa or not(0<=y<s.H): return 0.0
        xa=max(0,xa); xb=min(s.W-1,xb); return (s.R[y,xb+1]-s.R[y,xa])/(xb-xa+1)
    def vcov(s,x,ya,yb):
        ya=max(0,ya); yb=min(s.H-1,yb)
        return (s.C[yb+1,x]-s.C[ya,x])/(yb-ya+1)
    def diag(s,x,y,dx,dy,c):
        t=np.arange(c+1); xx=x+dx*t; yy=y+dy*t
        ok=(xx>=0)&(xx<s.W)&(yy>=0)&(yy<s.H)
        return float(s.dd[yy[ok],xx[ok]].sum()/len(t)) if ok.any() else 0.0
def detect(g, pitch=94, colx=None):
    b=binar(g); S=Scorer(b); H,W=b.shape
    cands=set(hcands(b))|set(dcands(b))
    found=[]
    for (xs,y0,side) in cands:
        best=None
        col=[k for k in colx if k[0]-10<=xs<=k[1] and k[2]<=y0<=k[3]] if colx else []
        if not col: continue
        L,R=col[0][4],col[0][5]; M=(L+R)/2
        allowed=[(a,b2) for a,b2 in ((L,M),(M,R))]
        for c in range(8,20,2):
          for dx in (0,):
            pairs=[]
            for A,B in allowed:
                for x0 in range(int(A)-12,int(A)+13,2):
                    for x1 in range(int(B)-12,int(B)+13,2):
                        # 帽锚点要落在帽上
                        if side=='L' and abs(x0+c-xs)>4: continue
                        if side=='R' and abs(x1-c-xs)>4: continue
                        pairs.append((x0,x1))
            for x0,x1 in pairs:
                if x0<0 or x1>=W: continue
                tl=S.diag(x0+c,y0,-1,1,c); tr=S.diag(x1-c,y0,1,1,c)
                if min(tl,tr)<0.4 or tl+tr<1.2: continue
                top=S.hcov(y0,x0+c,x1-c)
                if top<0.7: continue
                ya,yb=int(y0+0.7*pitch), min(H-1-c,int(y0+5.6*pitch))
                ys=np.arange(ya,yb)
                bot=(S.R[ys,x1-c+1]-S.R[ys,x0+c])/(x1-x0-2*c+1)
                lef=(S.C[ys-c+1,x0]-S.C[y0+c,x0])/(ys-y0-2*c+1)
                rig=(S.C[ys-c+1,x1]-S.C[y0+c,x1])/(ys-y0-2*c+1)
                m=np.where((bot>=0.7)&(lef>=0.6)&(rig>=0.6))[0]
                for i in m:
                    y1=int(ys[i])
                    dl=S.diag(x0+c,y1,-1,-1,c); dr=S.diag(x1-c,y1,1,-1,c)
                    el=S.vcov(x0,y1-c//2+2,y1+8); er=S.vcov(x1,y1-c//2+2,y1+8)
                    if min(dl,dr)>=0.2 and dl+dr>=1.0 and min(el,er)<=0.35:
                        tot=top+bot[i]+lef[i]+rig[i]+(tl+tr+dl+dr)/4
                        if best is None or tot>best[0]: best=(float(tot),x0,y0,x1,y1,c)
                        break
        if best: found.append(best)
    found.sort(key=lambda t:-t[0]); keep=[]
    for f in found:
        if any(not(f[3]<k[1]+10 or f[1]>k[3]-10 or f[4]<k[2]+10 or f[2]>k[4]-10) for k in keep): continue  # 重叠去重
        keep.append(f)
    return [dict(x0=k[1],y0=k[2],x1=k[3],y1=k[4],c=k[5],score=round(k[0],2),n=round((k[4]-k[2])/pitch,2)) for k in keep]
def colx_of(p):
    d=json.load(open(f'/home/user/kx/prod/03/border_detect/p{p:04d}.json'))
    W=d['borders']['width']; out=[]
    for l in d['line_index']['lines']:
        L,R=W-1-l['x1'],W-1-l['x0']
        out.append((int(L),int(R),int(l['y0'])-10,int(l['y1'])-20,L,R))
    return out
def draw(g,fr,path):
    im=cv2.cvtColor(g,cv2.COLOR_GRAY2BGR)
    for f in fr:
        c=f['c']; x0,y0,x1,y1=f['x0'],f['y0'],f['x1'],f['y1']
        pts=np.array([(x0+c,y0),(x1-c,y0),(x1,y0+c),(x1,y1-c),(x1-c,y1),(x0+c,y1),(x0,y1-c),(x0,y0+c)])
        cv2.polylines(im,[pts],True,(0,0,255),3)
    cv2.imwrite(path,im)
if __name__=='__main__':
    p=int(sys.argv[1]); g=cv2.imread(f'/home/user/kx/src/{p}.png',0)
    fr=detect(g,colx=colx_of(p))
    if len(sys.argv)>2: draw(g,fr,sys.argv[2])
    print(p,len(fr))

def _dcol(dd, x, c, dx, dy):
    """对所有 y：从 (x, y) 起按 (dx,dy) 走 c+1 步的墨覆盖率（向量）。"""
    H,W=dd.shape; acc=np.zeros(H,np.float32)
    ts=range(c//4, c-c//4+1)      # 只量斜角中段：直角拐角（版框+界行）中段是空的
    for t in ts:
        xx=x+dx*t
        if not (0<=xx<W): continue
        col=dd[:,xx].astype(np.float32)
        sh=dy*t
        if sh>=0: acc[:H-sh]+=col[sh:]
        else: acc[-sh:]+=col[:H+sh]
    return acc/len(ts)
def detect2(g, colx, pitch=94, tol=12):
    b=binar(g); S=Scorer(b); H,W=b.shape; found=[]
    for (_,_,ya,yb,L,R) in colx:
        M=(L+R)/2
        for A,B in ((L,M),(M,R)):
            for c in range(8,20,2):
                for x0 in range(int(A)-tol,int(A)+tol+1,2):
                    tl=_dcol(S.dd,x0+c,c,-1,1)
                    for x1 in range(int(B)-tol,int(B)+tol+1,2):
                        if not (0.8*pitch<=x1-x0<=1.2*pitch): continue
                        tr=_dcol(S.dd,x1-c,c,1,1)
                        top=(S.R[:,x1-c+1]-S.R[:,x0+c])/(x1-x0-2*c+1)
                        ys0=np.where((top>=0.7)&(np.minimum(tl,tr)>=0.4)&(tl+tr>=1.2))[0]
                        ys0=ys0[(ys0>=ya)&(ys0<=yb)]
                        if len(ys0)==0: continue
                        bl=_dcol(S.dd,x0+c,c,-1,-1); br=_dcol(S.dd,x1-c,c,1,-1)
                        Cl=S.C[:,x0]; Cr=S.C[:,x1]
                        for y0 in ys0:
                            lo,hi=int(y0+0.7*pitch), min(H-1-c,int(y0+5.6*pitch))
                            if hi<=lo: continue
                            ys=np.arange(lo,hi)
                            n=(ys-y0-2*c+1)
                            lef=(Cl[ys-c+1]-Cl[y0+c])/n; rig=(Cr[ys-c+1]-Cr[y0+c])/n
                            bot=top[ys]
                            m=np.where((bot>=0.7)&(lef>=0.6)&(rig>=0.6)&(np.minimum(bl[ys],br[ys])>=0.2)&(bl[ys]+br[ys]>=1.0))[0]
                            for i in m:
                                y1=int(ys[i])
                                el=S.vcov(x0,y1-c//2+2,y1+8); er=S.vcov(x1,y1-c//2+2,y1+8)
                                q=max(8,int(0.3*pitch))
                                sl=min(S.vcov(x0,y0+c,y0+c+q),S.vcov(x0,y1-c-q,y1-c)); sr=min(S.vcov(x1,y0+c,y0+c+q),S.vcov(x1,y1-c-q,y1-c))
                                e=max(7,c//2); gi=max(S.hcov(y0+e,x0+c,x1-c),S.hcov(y1-e,x0+c,x1-c))
                                endok=min(el,er)<=0.35 or (tl[y0]+tr[y0]>=1.5 and min(bl[y1],br[y1])>=0.3)
                                if endok and min(sl,sr)>=0.6 and gi<=0.5:
                                    tot=float(top[y0]+bot[i]+lef[i]+rig[i]+(tl[y0]+tr[y0]+bl[y1]+br[y1])/4)
                                    found.append((tot,x0,int(y0),x1,y1,c)); break
    found.sort(key=lambda t:-t[0]); keep=[]
    for f in found:
        if any(not(f[3]<k[1]+10 or f[1]>k[3]-10 or f[4]<k[2]+10 or f[2]>k[4]-10) for k in keep): continue
        keep.append(f)
    return [dict(x0=k[1],y0=k[2],x1=k[3],y1=k[4],c=k[5],score=round(k[0],2),n=round((k[4]-k[2])/pitch,2)) for k in keep]

def _dbest(dd, x, sx, dy, ks=range(8,22,2)):
    """角斜边覆盖（各角自取最佳斜边长 k）。sx=+1：左边 x0，斜边从 (x0+k,y) 起往左走；sx=-1：右边 x1。返回 (覆盖, k) 向量。"""
    best=None; bk=None
    for k in ks:
        v=_dcol(dd, x+sx*k, k, -sx, dy)
        if best is None: best=v.copy(); bk=np.full(v.shape,k,np.int16)
        else:
            m=v>best; best[m]=v[m]; bk[m]=k
    return best,bk
DBG=None
def detect3(g, colx, pitch=94, tol=12, ins=20, mcov=0.88, shortcor=0.45, mcneed=1):
    """各角斜边长独立；上下边、左右边只量去掉 ins 的中段。"""
    b=binar(g); S=Scorer(b); H,W=b.shape; found=[]
    cache={}
    def corner(x,sx,dy):
        key=(x,sx,dy)
        if key not in cache: cache[key]=_dbest(S.dd,x,sx,dy)
        return cache[key]
    q=max(8,int(0.3*pitch))
    for (_,_,ya,yb,L,R) in colx:
        M=(L+R)/2
        for hi_,(A,B) in enumerate(((L,M),(M,R))):
            for x0 in range(int(A)-tol,int(A)+tol+1,2):
                if x0<0: continue
                tl,tlk=corner(x0,1,1); bl,blk=corner(x0,1,-1)
                for x1 in range(int(B)-tol,int(B)+tol+1,2):
                    if not (0.8*pitch<=x1-x0<=1.2*pitch) or x1>=W: continue
                    tr,trk=corner(x1,-1,1); br,brk=corner(x1,-1,-1)
                    top=(S.R[:,x1-ins+1]-S.R[:,x0+ins])/(x1-x0-2*ins+1)
                    ys0=np.where((top>=0.7)&(np.minimum(tl,tr)>=0.4)&(tl+tr>=1.2))[0]
                    ys0=ys0[(ys0>=ya)&(ys0<=yb)]
                    Cl=S.C[:,x0]; Cr=S.C[:,x1]
                    for y0 in ys0:
                        lo,hi=int(y0+0.7*pitch), min(H-1-ins,int(y0+5.6*pitch))
                        if hi<=lo: continue
                        ys=np.arange(lo,hi); n=(ys-y0-2*ins+1)
                        lef=(Cl[ys-ins+1]-Cl[y0+ins])/n; rig=(Cr[ys-ins+1]-Cr[y0+ins])/n
                        bot=top[ys]
                        ms=rig if hi_==0 else lef   # 中缝一侧：两小行之间本是空白，框边须连贯
                        m=np.where((bot>=0.7)&(lef>=0.6)&(rig>=0.6)&(ms>=mcov)&(np.minimum(bl[ys],br[ys])>=0.2)&(bl[ys]+br[ys]>=1.0))[0]
                        cb=yb+20   # 列底（版框内沿）
                        mb=np.where((ys>=cb-25)&(ys<=cb+6)&(lef>=0.6)&(rig>=0.6)&(ms>=mcov))[0]
                        if len(mb): m=np.union1d(m,mb[:1])
                        for i in m:
                            y1=int(ys[i])
                            el=S.vcov(x0,y1-4,y1+8); er=S.vcov(x1,y1-4,y1+8)
                            sl=min(S.vcov(x0,y0+ins,y0+ins+q),S.vcov(x0,y1-ins-q,y1-ins)); sr=min(S.vcov(x1,y0+ins,y0+ins+q),S.vcov(x1,y1-ins-q,y1-ins))
                            gi=max(S.hcov(y0+9,x0+ins,x1-ins) if y0>ya+25 else 0,0.77*S.hcov(y1-9,x0+ins,x1-ins) if y1<cb-25 else 0)
                            xm=x1 if hi_==0 else x0
                            # 中缝边在框底须断开，除非紧接下一框（下一框的帽在 25px 内）
                            # 中缝边的「缺口」：八角框的角在框边线上留下缺口（斜角把直角切掉）；字内假底处中缝线是连贯的
                            xs_=range(max(0,xm-4),min(W,xm+5)); prof=[int(b[y0+ins:y1-ins,x].sum()) for x in xs_]
                            xl=list(xs_)[int(np.argmax(prof))]
                            def gap2(ya_,yb_):
                                r=(b[max(0,ya_):yb_, max(0,xl-1):xl+2]>0).any(1)
                                e=~r; return bool((e[:-1]&e[1:]).any()) if len(e)>1 else False
                            def mcorner(yc,down):
                                # 中缝边一侧的角：中缝竖线、斜角、横线须连成一片（字的横笔与框边之间总有空隙）
                                inward=-1 if hi_==0 else 1   # 框内方向
                                xa,xb=sorted((xl-inward*4, xl+inward*30)); ya_,yb_=(yc-28,yc+5) if down else (yc-5,yc+28)
                                ya_=max(0,ya_); xa=max(0,xa)
                                w=cv2.dilate(b[ya_:yb_, xa:xb+1],np.ones((3,3),np.uint8))
                                if w.size==0: return False
                                n_,lab=cv2.connectedComponents((w>0).astype(np.uint8),connectivity=8)
                                vy=(yc-22-ya_) if down else (yc+22-ya_)
                                vx=xl-xa; vs=set(lab[max(0,vy-3):vy+4, max(0,vx-2):vx+3].ravel())-{0}
                                hy=yc-ya_; hx=(xl+inward*26)-xa
                                hs=set(lab[max(0,hy-4):hy+5, max(0,min(hx,w.shape[1]-1)-2):hx+3].ravel())-{0}
                                return bool(vs&hs)
                            def notch(yc): return float((b[max(0,yc-2):yc+3, max(0,xl-1):xl+2]>0).any(1).mean())
                            nxt=any(top[yy]>=0.8 and min(tl[yy],tr[yy])>=0.4 for yy in range(y1+8,min(H,y1+31)))
                            strongb=(bot[i]>=0.85 and min(bl[y1],br[y1])>=0.5 and nxt) or (bot[i]>=0.9 and min(bl[y1],br[y1])>=0.7)
                            strongt=top[y0]>=0.85 and min(tl[y0],tr[y0])>=0.5
                            endok=notch(y1)<=0.4 or gap2(y1-3,y1+11) or strongb or y1>=cb-25
                            begok=notch(y0)<=0.4 or gap2(y0-10,y0+4) or strongt or y0<=ya+25
                            sm,so=(sr,sl) if hi_==0 else (sl,sr)
                            eb=y1>=cb-25 or mcorner(y1,True); et=y0<=ya+25 or mcorner(y0,False)
                            if DBG and DBG[0]<=x0<=DBG[1] and DBG[2]<=y0<=DBG[3] and y1>DBG[4]: print('dbg',x0,x1,y0,y1,'eb',eb,'et',et,'nb',[round(notch(y1+d),2) for d in range(0,9,2)],'endok',endok,'begok',begok,'sm',round(sm,2),round(so,2),'gi',round(gi,2))
                            if y1-y0<1.3*pitch and not (eb and et): continue
                            if not ((eb or gap2(y1-3,y1+11)) and (et or gap2(y0-10,y0+4))): continue
                            if endok and begok and sm>=0.6 and so>=0.3 and gi<=0.5:
                                if y1-y0<1.3*pitch and min(tl[y0],tr[y0],bl[y1],br[y1])<shortcor: continue  # 单字短框：四角都要像样
                                tot=float(top[y0]+bot[i]+lef[i]+rig[i]+(tl[y0]+tr[y0]+bl[y1]+br[y1])/4)
                                ks=(int(tlk[y0]),int(trk[y0]),int(brk[y1]),int(blk[y1]))
                                # 框尾只靠中缝断口（无连角）且中缝线在下面接着走、下面又没有新框帽 → 暂定，继续往下找
                                tent=False
                                if not eb and y1<cb-45 and S.vcov(xl,y1+8,y1+40)>=0.6:
                                    if not any(top[yy]>=0.75 and mcorner(yy,False) for yy in range(y1+6,min(H-30,y1+36),2)): tent=True
                                found.append((tot,x0,int(y0),x1,y1,ks,not tent,hi_))
                                if not tent: break
    def ov(f,k): return not(f[3]<k[1]+10 or f[1]>k[3]-10 or f[4]<k[2]+10 or f[2]>k[4]-10)
    found.sort(key=lambda t:-t[0]); keep=[]
    for f in found:
        if f[6] and not any(ov(f,k) for k in keep): keep.append(f)
    for f in found:   # 暂定的：另一半此处正有框（共用中缝线）才收
        if f[6] or any(ov(f,k) for k in keep): continue
        xm=f[3] if f[7]==0 else f[1]
        if any(k[6] and k[7]!=f[7] and abs((k[1] if k[7]==1 else k[3])-xm)<=12 and k[2]<f[4]+20<k[4] for k in keep): keep.append(f)
    # 镜像误报：另一半的框借了同一条中缝线和界行，上下沿又相近 → 留分高的
    drop=set()
    for i,f in enumerate(keep):
        for j,k in enumerate(keep):
            if i==j or f[7]==k[7]: continue
            xmf=f[3] if f[7]==0 else f[1]; xmk=k[3] if k[7]==0 else k[1]
            if abs(xmf-xmk)>12: continue
            ovl=min(f[4],k[4])-max(f[2],k[2])
            if ovl>=0.6*min(f[4]-f[2],k[4]-k[2]) and abs(f[2]-k[2])<60 and abs(f[4]-k[4])<60 and k[0]-f[0]>=0.3: drop.add(i)
    keep=[k for i,k in enumerate(keep) if i not in drop]
    return [dict(x0=k[1],y0=k[2],x1=k[3],y1=k[4],ks=k[5],c=max(k[5]),score=round(k[0],2),n=round((k[4]-k[2])/pitch,2)) for k in keep]
def outline(f):
    x0,y0,x1,y1=f['x0'],f['y0'],f['x1'],f['y1']; a,b,c,d=f.get('ks',(f['c'],)*4)
    return np.array([(x0+a,y0),(x1-b,y0),(x1,y0+b),(x1,y1-c),(x1-c,y1),(x0+d,y1),(x0,y1-d),(x0,y0+a)])
def draw3(g,fr,path,scale=None):
    im=cv2.cvtColor(g,cv2.COLOR_GRAY2BGR)
    for f in fr: cv2.polylines(im,[outline(f)],True,(0,0,255),3)
    if scale: im=cv2.resize(im,None,fx=scale,fy=scale)
    cv2.imwrite(path,im)

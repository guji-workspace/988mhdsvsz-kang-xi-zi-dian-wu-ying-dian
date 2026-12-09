"""2e 原型 v2：按探测到的框轮廓抹框线。每条边先在 ±6px 内找墨最多的行/列（框线真位置），
只抹这条线 ±3px 内、顺边方向连成长段（≥15px）的墨；斜角在轮廓带内抹。圈按圆环抹。"""
import cv2,numpy as np,sys
sys.path.insert(0,'/home/user/kx/tools'); import octa as O
def erase_page(g, frames, circles, band=5):
    b=O.binar(g); H,W=b.shape
    hrun=cv2.morphologyEx(b,cv2.MORPH_OPEN,np.ones((1,15),np.uint8))
    vrun=cv2.morphologyEx(b,cv2.MORPH_OPEN,np.ones((15,1),np.uint8))
    kill=np.zeros_like(b)
    for f in frames:
        x0,y0,x1,y1=f['x0'],f['y0'],f['x1'],f['y1']; a,bb,c,d=f.get('ks',(f['c'],)*4); k=max(a,bb,c,d)
        for yy in (y0,y1):   # 上下边
            xa,xb=x0+k,x1-k
            rows=[(int((hrun[r,xa:xb]>0).sum()),r) for r in range(max(0,yy-6),min(H,yy+7))]
            cov,r=max(rows)
            if cov<0.5*(xb-xa): continue
            kill[max(0,r-3):r+4, x0+2:x1-1]|=hrun[max(0,r-3):r+4, x0+2:x1-1]
        for xx in (x0,x1):   # 左右边
            ya_,yb_=y0+k,y1-k
            cols=[(int((vrun[ya_:yb_,cc]>0).sum()),cc) for cc in range(max(0,xx-6),min(W,xx+7))]
            cov,cc=max(cols)
            if cov<0.4*(yb_-ya_): continue
            kill[y0+2:y1-1, max(0,cc-3):cc+4]|=vrun[y0+2:y1-1, max(0,cc-3):cc+4]
        m=np.zeros_like(b); pts=O.outline(f)
        for i in (1,3,5,7):   # 四条斜边
            p,q=pts[i],pts[(i+1)%8]
            cv2.line(m,tuple(int(v) for v in p),tuple(int(v) for v in q),255,2*band+1)
        cv2.line(m,tuple(int(v) for v in pts[7]),tuple(int(v) for v in pts[0]),255,2*band+1)
        kill|=cv2.bitwise_and(b,m)
    for c in circles:
        m=np.zeros_like(b); cv2.circle(m,(c['cx'],c['cy']),c['r'],255,2*band+3)
        kill|=cv2.bitwise_and(b,m)
    out=g.copy(); out[kill>0]=255
    return out, kill

"""圈（增、笔画数〇）探测：二值图上找细圆环。半径 55–85px；圆周墨覆盖率≥0.7，圆周内侧一圈（r-12）与外侧一圈（r+10）覆盖率低。"""
import cv2,numpy as np
from octa import binar
def ringcov(dd,cx,cy,r,n=180):
    t=np.linspace(0,2*np.pi,n,endpoint=False); xs=(cx+r*np.cos(t)).astype(int); ys=(cy+r*np.sin(t)).astype(int)
    ok=(xs>=0)&(xs<dd.shape[1])&(ys>=0)&(ys<dd.shape[0])
    return float(dd[ys[ok],xs[ok]].mean()) if ok.all() else 0.0
def detect_circles(g, rmin=55, rmax=90):
    b=binar(g); dd=cv2.dilate(b,np.ones((3,3),np.uint8))>0
    sm=cv2.GaussianBlur(g,(5,5),1.5)
    cs=cv2.HoughCircles(sm,cv2.HOUGH_GRADIENT,dp=2,minDist=120,param1=80,param2=45,minRadius=rmin,maxRadius=rmax)
    out=[]
    if cs is None: return out
    for cx,cy,r in cs[0]:
        best=None
        for dx in range(-4,5,2):
            for dy in range(-4,5,2):
                for dr in range(-4,5,2):
                    v=ringcov(dd,cx+dx,cy+dy,r+dr)
                    if best is None or v>best[0]: best=(v,cx+dx,cy+dy,r+dr)
        v,cx,cy,r=best
        inn=ringcov(dd,cx,cy,r-10); out_=ringcov(dd,cx,cy,r+10)
        if v>=0.72 and out_<=0.35 and inn<=0.45:
            out.append(dict(cx=int(cx),cy=int(cy),r=int(r),cov=round(v,2),inner=round(inn,2),outer=round(out_,2)))
    return out

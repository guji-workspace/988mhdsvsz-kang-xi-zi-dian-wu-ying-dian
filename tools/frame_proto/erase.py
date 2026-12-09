"""2e 原型：按探测到的框轮廓抹框线（只抹轮廓带内、顺着框边方向的长直墨段），圈按圆环抹；给格打 in_frame 标记。"""
import cv2,numpy as np,json,sys
sys.path.insert(0,'/home/user/kx/tools'); import octa as O
def erase_page(g, frames, circles, band=5):
    b=O.binar(g); H,W=b.shape
    kill=np.zeros_like(b)
    for f in frames:
        pts=O.outline(f)
        m=np.zeros_like(b); cv2.polylines(m,[pts],True,255,2*band+1)
        inband=cv2.bitwise_and(b,m)
        # 顺框边方向的长墨段才算框线：横、竖、两条斜向各开运算后取并
        hv=cv2.morphologyEx(inband,cv2.MORPH_OPEN,np.ones((1,15),np.uint8))|cv2.morphologyEx(inband,cv2.MORPH_OPEN,np.ones((15,1),np.uint8))
        d1=cv2.morphologyEx(inband,cv2.MORPH_OPEN,np.eye(7,dtype=np.uint8)); d2=cv2.morphologyEx(inband,cv2.MORPH_OPEN,np.fliplr(np.eye(7,dtype=np.uint8)).copy())
        kill|=cv2.dilate(hv|d1|d2,np.ones((3,3),np.uint8))&m
    for c in circles:
        m=np.zeros_like(b); cv2.circle(m,(c['cx'],c['cy']),c['r'],255,2*band+3)
        kill|=cv2.bitwise_and(b,m)
    out=g.copy(); out[kill>0]=255
    return out, kill

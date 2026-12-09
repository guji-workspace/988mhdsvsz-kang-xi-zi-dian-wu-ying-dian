import sys,json,cv2,os
sys.path.insert(0,'/home/user/kx/tools'); import octa as O
from multiprocessing import Pool
def one(p):
    g=cv2.imread(f'/home/user/kx/src/{p}.png',0)
    try: cx=O.colx_of(p)
    except Exception as e: return p,None
    fr=O.detect3(g,cx)
    for f in fr: f['ks']=list(f['ks'])
    O.draw3(g,fr,f'/home/user/kx/frame/all/o{p:02d}.png',0.4)
    return p,fr
if __name__=='__main__':
    os.makedirs('/home/user/kx/frame/all',exist_ok=True)
    with Pool(int(sys.argv[1])) as pool: res=dict(pool.map(one,range(1,89)))
    json.dump(res,open('/home/user/kx/frame/all/frames.json','w'))
    print(sum(len(v) for v in res.values() if v), [p for p,v in res.items() if v is None])

"""3d 框组校验原型：框内组文字（定字结果）对参校本对位字（align_ref）。
词表＝参校对位后框组里的参校字串（参校本是四库本文字，不是我们 OCR）。"""
import json,sys
from collections import Counter
sys.path.insert(0,'/home/user/kx/tools'); import cellmap as C
C.FR=json.load(open('/home/user/kx/frame/all/frames_f.json'))
P='/home/user/kx/prod/03'
def key(cid):
    a=cid.split(':'); s=a[3]; return (int(a[2]), int(''.join(x for x in s if x.isdigit())))
G=[]
for p in range(1,89):
    dec={c['id']:(c['char'],c['admit']) for col in json.load(open(f'{P}/char_decide/p{p:04d}.json'))['char_decide']['columns'] for c in col['chars']}
    ar=json.load(open(f'{P}/align_ref/p{p:04d}.json'))['align_ref']
    ref={c['id']:(c.get('align_char'),c.get('align_op')) for c in ar.get('chars',[])}
    by={}
    for cid,(k,f) in C.inframe(p).items(): by.setdefault(k,[]).append(cid)
    for k,ids in by.items():
        ids.sort(key=key)
        ours=''.join((dec.get(i,('?',0))[0] or '?') for i in ids)
        rs=''.join((ref.get(i,(None,))[0] or '·') for i in ids)
        ops=[ref.get(i,(None,None))[1] for i in ids]
        G.append(dict(p=p,ids=ids,ours=ours,ref=rs,ops=ops,adm=[dec.get(i,(0,None))[1] for i in ids]))
V=Counter(g['ref'] for g in G if '·' not in g['ref'])
cat=Counter(); fixes=Counter(); ex={}
for g in G:
    if '·' in g['ref']: c='参校未对上'
    elif g['ours']==g['ref']: c='一致'
    else:
        d=sum(a!=b for a,b in zip(g['ours'],g['ref']))
        c='差一字' if d==1 else '差多字'
        if d==1: fixes[(g['ours'],g['ref'])]+=1
    g['cat']=c; cat[c]+=1; ex.setdefault(c,[]).append((g['p'],g['ours'],g['ref']))
print(len(G),cat.most_common()); print('词表条数',len(V), V.most_common(30))
print('差一字', fixes.most_common(40))
print('差多字例', ex.get('差多字',[])[:25])
json.dump(G,open('/home/user/kx/frame/all/groups_v4.json','w'),ensure_ascii=False)

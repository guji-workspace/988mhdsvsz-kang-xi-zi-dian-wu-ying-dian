import json,glob,random,sys
V=sys.argv[1];R=f'/home/user/kx-more/{V}'
rows=[]
for f in sorted(glob.glob(R+'/cell_shrink/p*.json')):
    p=int(f[-9:-5]); cols=json.load(open(f))['char_index']['columns']
    nh=sum(1 for c in cols for ch in c['chars'] if 'big_head' in ch['flags'])
    if len(cols)==8 and nh>=1: rows.append((p,nh))
st={'少':[p for p,n in rows if n<=3],'中':[p for p,n in rows if 4<=n<=6],'多':[p for p,n in rows if n>=7]}
N=sum(len(v) for v in st.values()); alloc={k:round(10*len(v)/N) for k,v in st.items()}
d=10-sum(alloc.values()); alloc[max(alloc,key=lambda k:len(st[k]))]+=d
rnd=random.Random(20261209+int(V)); pick={k:sorted(rnd.sample(v,alloc[k])) for k,v in st.items()}
# 难例：每页 HARD 旗数/格数最高 5 页（不含样本）
HARD={'boundary_ink','wide_gap','off_center','sliver','suspect_empty','lost_patch'}
sc=[]
for f in sorted(glob.glob(R+'/cell_shrink/p*.json')):
    p=int(f[-9:-5]); 
    if p not in dict(rows) or any(p in v for v in pick.values()): continue
    chs=[ch for c in json.load(open(f))['char_index']['columns'] for ch in c['chars'] if 'tail_junk' not in ch['flags']]
    sc.append((sum(1 for ch in chs if HARD&set(ch['flags']))/max(1,len(chs)),p))
hard=[p for _,p in sorted(sc,reverse=True)[:5]]
out={'seed':20261209+int(V),'strata':{k:len(v) for k,v in st.items()},'alloc':alloc,'pick':pick,'hard':hard}
json.dump(out,open(f'sample{V}.json','w'),ensure_ascii=False,indent=1);print(out)

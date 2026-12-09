"""框只出现在夹注小行里：框内须有格、且全是夹注格（排除字头大字、版框边上的空框）。"""
import json,sys
sys.path.insert(0,'/home/user/kx/tools'); import cellmap as C
def filt(p, fr):
    inside={k:[] for k in range(len(fr))}
    for c,(a,b,cc,d) in C.cells(p):
        cx,cy=(a+cc)/2,(b+d)/2
        for k,f in enumerate(fr):
            if f['x0']<=cx<=f['x1'] and f['y0']<=cy<=f['y1']: inside[k].append(c)
    return [f for k,f in enumerate(fr) if inside[k] and all((c.get('step3_kind')=='jiazhu') for c in inside[k])]
if __name__=='__main__':
    FR=json.load(open(sys.argv[1])); out={p:filt(int(p),v) for p,v in FR.items()}
    json.dump(out,open(sys.argv[2],'w')); print(sum(map(len,out.values())))

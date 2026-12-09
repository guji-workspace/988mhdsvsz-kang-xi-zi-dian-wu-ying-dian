import json,sys
from PIL import Image,ImageDraw
V=sys.argv[1];p=int(sys.argv[2])
im=Image.open(f'/home/user/988mhdsvsz-kang-xi-zi-dian-wu-ying-dian/data_full/'+V+f'/{p}.png').convert('L').point(lambda v:255 if v>150 else 0).convert('RGB')
W=im.width;d=ImageDraw.Draw(im)
xs=[];ys=[]
for c in json.load(open(f'/home/user/kx-more/'+V+f'/cell_shrink/p{p:04d}.json'))['char_index']['columns']:
    for ch in c['chars']:
        if 'tail_junk' in ch['flags']: continue
        x0,y0,x1,y1=ch['bbox_page']
        col=(0,150,0) if 'big_head' in ch['flags'] else (220,0,0) if ch.get('sub')!='b' else (0,0,220)
        if 'scratch_only' in ch['flags']: col=(255,150,0)
        d.rectangle((W-1-x1,y0,W-1-x0,y1),outline=col,width=3); xs+=[W-1-x1,W-1-x0]; ys+=[y0,y1]
a,b,c_,e=int(min(xs))-10,int(min(ys))-10,int(max(xs))+10,int(max(ys))+10
cr=im.crop((a,b,c_,e)); cr=cr.resize((cr.width*9//20,cr.height*9//20)); cr.save(f'vp{V}_{p}.png'); print(cr.size)

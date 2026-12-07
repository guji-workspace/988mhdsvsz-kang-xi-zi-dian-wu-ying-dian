import json,random,sys
from PIL import Image, ImageDraw
f,k,raw,out,n=sys.argv[1],sys.argv[2],sys.argv[3],sys.argv[4],int(sys.argv[5])
items=json.load(open(f))[k]; random.seed(3); s=items if len(items)<=n else random.sample(items,n)
tiles=[]
for p,x0,y0,x1,y1 in s:
    im=Image.open(f'{raw}/{p}.png').convert('RGB'); pad=40
    c=im.crop((x0-pad,y0-pad,x1+pad,y1+pad)); ImageDraw.Draw(c).rectangle((pad,pad,pad+x1-x0,pad+y1-y0),outline=(220,0,0),width=4)
    c.thumbnail((150,200)); t=Image.new('RGB',(160,205),'white'); t.paste(c,(5,0)); ImageDraw.Draw(t).text((140,2),str(len(tiles)+1),fill=(0,0,255)); tiles.append(t)
cols=10; rows=(len(tiles)+cols-1)//cols; o=Image.new('RGB',(cols*160,rows*205),'white')
for i,t in enumerate(tiles): o.paste(t,((i%cols)*160,(i//cols)*205))
o.save(out,quality=80)

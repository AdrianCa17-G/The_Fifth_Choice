from rutas import *
import cv2, numpy as np, math
from PIL import Image, ImageDraw
im=cv2.imread(RENDERS+'sala.png')
b=cv2.resize(im,(1920,1080),interpolation=cv2.INTER_LANCZOS4)
# reloj: borrar agujas
cx,cy=939,287
m=np.zeros(b.shape[:2],np.uint8); cv2.circle(m,(cx,cy),36,255,-1)
g=cv2.cvtColor(b,cv2.COLOR_BGR2GRAY); med=cv2.medianBlur(g,51)
osc=((g.astype(int)<med.astype(int)-6)&(m>0)).astype(np.uint8)*255
osc=cv2.dilate(osc,np.ones((5,5),np.uint8))
b=cv2.inpaint(b,osc,5,cv2.INPAINT_TELEA)
# saturacion
f=b.astype(np.float32); gr=(f@np.float32([.114,.587,.299]))[...,None]
b=np.clip(gr+(f-gr)*0.60,0,255).astype(np.uint8)
# agujas 8:54
p=Image.fromarray(cv2.cvtColor(b,cv2.COLOR_BGR2RGB)); k=4
L=Image.new('RGBA',(120*k,120*k),(0,0,0,0)); d=ImageDraw.Draw(L)
def ag(ang,l,w):
    a=math.radians(ang-90); d.line([(60*k,60*k),((60+l*math.cos(a))*k,(60+l*math.sin(a))*k)],fill=(70,48,38,255),width=int(w*k))
ag(54*6,29,2.6); ag((8+54/60)*30,19,3.6); d.ellipse([(57*k,57*k),(63*k,63*k)],fill=(70,48,38,255))
for h in range(12):
    a=math.radians(h*30); r1=33; d.ellipse([((60+r1*math.cos(a))*k-1.3*k),((60+r1*math.sin(a))*k-1.3*k),((60+r1*math.cos(a))*k+1.3*k),((60+r1*math.sin(a))*k+1.3*k)],fill=(120,96,80,255))
L=L.resize((120,120),Image.LANCZOS); p.paste(L,(cx-60,cy-60),L)
p.save(SALIDA+'sala.png'); p.save(SALIDA+'sala.webp',quality=95,method=6)
print('S',np.asarray(p.convert('HSV'))[...,1].mean())
s=Image.new('RGB',(1600,1350))
s.paste(p.resize((1600,900)),(0,0)); s.paste(Image.open(G+'images/bg/comedor.webp').convert('RGB').resize((800,450)),(0,900)); s.paste(p.crop((820,170,1060,405)).resize((460,450)),(800,900)); s.save(SALIDA+'prueba_sala_cmp.png')

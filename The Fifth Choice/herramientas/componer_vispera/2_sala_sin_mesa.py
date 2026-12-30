from rutas import *
# sala sin la mesa baja ni los cojines, para los planos en que no deben verse
import cv2, numpy as np
s=cv2.imread(SALIDA+'sala.png'); o=s.astype(np.float32); H,W=1080,1920
b=o.copy(); yy,xx=np.mgrid[:H,:W]
pared=812
# pared detras de la mesa: baja la fila 738
for y in range(738,pared): b[y,745:1262]=o[736,745:1262]
# tatami: color muestreado + degradado + trama + bordes verdes hacia el punto de fuga
c0=np.median(o[850:875,430:560].reshape(-1,3),0); c1=np.median(o[975:1010,380:560].reshape(-1,3),0); print(c0,c1)
t=np.clip((yy-pared)/(H-pared),0,1)[...,None]; piso=(c0*.45+c1*.55)*(1-t)+c1*t
rng=np.random.default_rng(2); piso=piso+cv2.GaussianBlur(rng.normal(size=(H,W)).astype(np.float32),(0,0),.8)[...,None]*3
m=np.zeros((H,W),np.uint8); cv2.fillPoly(m,[np.int32([[575,1080],[565,1040],[640,905],[745,870],[745,pared],[1262,pared],[1270,870],[1460,945],[1450,1010],[1290,1080]])],255); m[:pared]=0
cv=(62,118,104)
P=piso.copy()
for x in (560,980,1400):  # juntas en fuga
    vx,vy=760,540; k=(1080-vy)/(pared-vy); x0=vx+(x-vx)*1.0; cv2.line(P,(int(vx+(x0-vx)),pared),(int(vx+(x0-vx)*k),1080),cv,6,cv2.LINE_AA)
cv2.line(P,(0,930),(1920,930),cv,5,cv2.LINE_AA)
a=cv2.GaussianBlur(m.astype(np.float32)/255,(0,0),6)[...,None]; a[:pared]=0
b=b*(1-a)+P*a; cv2.line(b,(745,pared),(1262,pared),(52,74,110),5,cv2.LINE_AA)
# fuera el reloj: la hora cambia entre escenas
q=np.zeros((H,W),np.uint8); cv2.circle(q,(941,291),62,255,-1); w=o[227:355,868:878].mean(1)
b2=b.copy()
for y in range(229,354):
    b2[y,879:1003]=o[y,872:878].mean(0)*(1-np.linspace(0,1,124)[:,None])+o[y,1004:1009].mean(0)*np.linspace(0,1,124)[:,None]
aq=cv2.GaussianBlur(q.astype(np.float32)/255,(0,0),3)[...,None]; b=b*(1-aq)+b2*aq
cv2.imwrite(SALIDA+'sala_sin_mesa.png',np.clip(b,0,255).astype(np.uint8))

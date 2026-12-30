from comun import *
U=RENDERS
im=cv2.imread(U+'camara_isanari.png'); hh,ww=im.shape[:2]
med=np.float32([np.median(im[30:400,30:350,c]) for c in range(3)]); I=im.astype(np.float32)
dm=np.abs(I-med).max(2); crom=I.max(2)-I.min(2)
g=((dm<12)&(crom<9)).astype(np.uint8)
n,l,st,_=cv2.connectedComponentsWithStats(g,connectivity=4); bg=np.zeros(g.shape,bool)
Y,Xx=np.mgrid[:hh,:ww]
# solo cuenta como fondo lo que toca los bordes o los huecos entre brazo y cuerpo y pelo
for i in range(1,n):
    x,y,w,h,ar=st[i]
    if ar>20000 or (y<150 and ar>12): bg|=(l==i)
    elif ar>60: print(i,x,y,w,h,ar)
a=np.where(bg,0,255).astype(np.uint8); a=cv2.morphologyEx(a,cv2.MORPH_OPEN,np.ones((2,2),np.uint8))
n,l,st,_=cv2.connectedComponentsWithStats(a); a[l!=1+st[1:,4].argmax()]=0
ref=np.zeros_like(im); ref[:]=med
c,m=mate(im,a,ref,E=2,rango=60.); c,m=repasar(c,m,E=2,ancho=1.2,op=.6,suave=1.1)
K=(.90,.955,.985); c=grad(c,K)
cam=Cam(yh=300,f=1500,alt=18.4)
b=fondo(300,157,1.5,3.0,'sala_955.png')
k=1.06; XI=1270-k*860
b,_=poner(b,c,m,k/2,XI,0)
b=mesa(b,cam,Zr=92,ancho=170)
yy,xx=np.mgrid[:H,:W]; sh=np.exp(-((xx-1230)/360.)**4)*np.clip(1-(yy-602)/42.,0,1)*(yy>603)*.42
b=b*(1-sh[...,None])+b*np.float32([.35,.42,.5])*sh[...,None]
for i in (4,0,3,1,2): b=caja(b,cam,i,X=(-6.6,5.9,18.4,30.9,43.4)[i],Z=76,d=15,ang=(2,-2,2,-2,1)[i])

# ---- Raiha dormida
ra=cv2.imread(U+'camara_raiha.png'); Y,Xx=np.mgrid[:720,:1280]
bg,ref=quitar_gris(ra,[(5,5),(1270,5),(400,200),(1200,560),(1105,200),(1085,150),(1270,560),(300,20)],tol=4,bolsa=20,dif=12)
hs=cv2.cvtColor(ra,cv2.COLOR_BGR2HSV).astype(int); h,s_,v=hs[...,0],hs[...,1],hs[...,2]
nar=(h>5)&(h<24)&(s_>95)&(v>95)&((Y>600)|(Xx<530)); bg|=nar
q=np.zeros((720,1280),np.uint8); cv2.fillPoly(q,[np.int32([(0,330),(530,345),(514,363),(0,364)])],1); bg|=q>0
bg|=(Xx<345)
claro=(ra.min(2)>172)&(s_<22); bg|=claro&(((Xx>1062)&(Y<645))|((Xx>985)&(Y<300))|((Y<330)&(Xx<620)))
aR=np.where(bg,0,255).astype(np.uint8); aR=cv2.morphologyEx(aR,cv2.MORPH_OPEN,np.ones((2,2),np.uint8)); aR[716:]=0
cv2.fillPoly(aR,[np.int32([(465,385),(447,385),(430,386),(412,392),(392,406),(372,430),(352,456),(346,464),(346,625),(352,654),(380,661),(428,658),(404,612),(412,585),(440,556),(500,548),(530,572),(560,560),(545,470),(545,420),(500,388)])],255)
# la punta del mechon se cortaba en el borde del render: se afila
for x in range(1236,1280):
    t=min(1,(x-1236)/40.)**1.1; ys=np.where(aR[620:656,x]>0)[0]+620
    if len(ys)>1:
        top=ys.min(); aR[620:int(round(top+t*(653-top))),x]=0
aR[675:690,1248:]=0
n,l,st,_=cv2.connectedComponentsWithStats(aR); aR[~np.isin(l,[i for i in range(1,n) if st[i,4]>400])]=0
cv2.imwrite(SALIDA+'prueba_dbg.png',aR)
# ---- sobre bajo la mejilla: sobre los brazos y por debajo de la cara
F=3; cr=cv2.resize(ra,None,fx=F,fy=F,interpolation=cv2.INTER_CUBIC).astype(np.float32)
sob=[(556,585),(872,570),(900,628),(612,680)]
linea_cara=[(520,560),(536,601),(575,605),(620,611),(660,618),(700,622),(735,625),(765,619),(790,607),(830,601),(870,600),(905,594),(960,560)]
T=svg(480,170,'<defs><linearGradient id="v" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8AD45F"/><stop offset="1" stop-color="#74CB54"/></linearGradient></defs><rect width="480" height="170" fill="url(#v)"/><rect x="2" y="2" width="476" height="166" fill="none" stroke="#264030" stroke-width="5"/>',2).astype(np.float32)
M=cv2.getPerspectiveTransform(np.float32([[0,0],[960,0],[960,340],[0,340]]),np.float32(sob)*F)
al=cv2.warpPerspective(np.full(T.shape[:2],255,np.float32),M,(1280*F,720*F)); tt=cv2.warpPerspective(T[...,:3],M,(1280*F,720*F))
cara=np.zeros((720*F,1280*F),np.uint8); cv2.fillPoly(cara,[np.int32(np.float32(linea_cara+[(960,400),(520,400)])*F)],255); cara=cv2.GaussianBlur(cara,(0,0),1.5).astype(np.float32)/255
al=al/255*(1-cara)
som=cv2.GaussianBlur(cv2.warpAffine(al,np.float32([[1,0,6],[0,1,15]]),(1280*F,720*F)),(0,0),9)*(1-cara)*.35; cr=cr*(1-som[...,None])+cr*np.float32([.55,.5,.62])*som[...,None]
sc=cv2.GaussianBlur(cv2.warpAffine(cara,np.float32([[1,0,0],[0,1,18]]),(1280*F,720*F)),(0,0),7)*.45; tt=tt*(1-sc[...,None])+tt*np.float32([.55,.62,.5])*sc[...,None]
cr=cr*(1-al[...,None])+tt*al[...,None]
cb,mR=mate(ra,aR,ref,rango=165.); cb,mR=repasar(cb,mR,E=3,ancho=.9,op=.45,suave=.7); w=np.clip(cv2.GaussianBlur(al,(0,0),2)*3,0,1)
borde=cv2.erode(cv2.resize(aR,None,fx=F,fy=F),np.ones((9,9),np.uint8))>0
C=np.where(borde[...,None],cr,cb); C=grad(C,(.90,.955,.985))
kR=.93; XR=-kR*347; YR=792-kR*716
C0=np.zeros((H,W,3),np.float32); _,A=poner(C0,C,mR,kR/3,XR,YR)
som=np.maximum(cv2.GaussianBlur(cv2.warpAffine(A,np.float32([[1,0,14],[0,1,12]]),(W,H)),(0,0),14)*.42,cv2.GaussianBlur(cv2.warpAffine(A,np.float32([[1,0,3],[0,1,6]]),(W,H)),(0,0),4)*.5)*np.clip((yy-640)/60.,0,1)
b=b*(1-som[...,None])+b*np.float32([.28,.35,.45])*som[...,None]
b,_=poner(b,C,mR,kR/3,XR,YR)
hb=[(465,384.5),(447,384),(430,385.5),(412,391),(392,405),(372,429),(352,455),(344,466)]
from scipy.interpolate import splprep,splev
tk,_u=splprep(np.float32(hb).T,s=0); cu=np.array(splev(np.linspace(0,1,40),tk)).T*kR+np.float32([XR,YR])
b=linea(b,list(zip(cu[:-1].tolist(),cu[1:].tolist())),(66,56,72),2.4)
g_=np.clip(1-yy/760.,0,1)[...,None]; b=255-(255-b)*(1-g_*np.float32([.02,.045,.07]))
b=np.clip(b,0,255).astype(np.uint8); cv2.imwrite(SALIDA+'vispera_camara.png',b); caja_texto(b).save(SALIDA+'prueba_p4c.png')

from comun import *
Y,Xx=np.mgrid[:720,:1280]
U=RENDERS
# ---- Raiha
ra=cv2.imread(U+'invitacion_raiha.png'); 
bg,ref=quitar_gris(ra,[(5,5),(1270,5),(5,690),(1270,690),(500,8),(530,20),(640,5)])
aR=np.where(bg,0,255).astype(np.uint8); aR[708:]=0
n,l,st,_=cv2.connectedComponentsWithStats(aR); aR[~np.isin(l,[i for i in range(1,n) if st[i,4]>1500])]=0
cv2.ellipse(aR,(622,290),(88,85),0,0,360,255,-1)
aR[(cv2.dilate((aR==0).astype(np.uint8),np.ones((3,3)))>0)&(ra.min(2)>172)&(ra.max(2).astype(int)-ra.min(2)<34)&(cv2.blur((aR==0).astype(np.float32),(7,7))>.35)]=0
sR=cv2.cvtColor(ra,cv2.COLOR_BGR2HSV); aR[(((Xx<462)&(Y<122))|(Xx>803)|((Xx>757)&(Y>165)&(Y<385))|(Xx<428)|((Xx>738)&(Y<370)&(Y>165)))&(ra.max(2)>140)&(sR[...,1]<34)&(np.abs(ra.astype(int)-ref).max(2)<60)&(Y<640)&~((Xx<515)&(Y>395)&(Xx>411))&~((Xx<802)&(Y>400)&(Xx>740)&(ra.min(2)>228))]=0
n,l,st,_=cv2.connectedComponentsWithStats(aR); aR[~np.isin(l,[i for i in range(1,n) if st[i,4]>40])]=0
cR,mR=mate(ra,aR,ref,rango=100.)
# ---- Yotsuba
yo=cv2.imread(U+'invitacion_yotsuba.png'); 
med=np.float32([np.median(yo[20:300,20:240,c]) for c in range(3)])
I=yo.astype(np.float32); dm=np.abs(I-med).max(2); crom=(I.max(2)-I.min(2))
# el fondo tiene textura: se admite +-22 de gris neutro
gk=((dm<24)&(crom<13)).astype(np.uint8)
gk=cv2.morphologyEx(gk,cv2.MORPH_CLOSE,np.ones((2,2),np.uint8))
n,l,st,_=cv2.connectedComponentsWithStats(gk,connectivity=4); bgY=np.zeros(gk.shape,bool)
for i in range(1,n):
    x,y,w,h,ar=st[i]
    if ar>1500 or (ar>45 and not (700<x<900 and 420<y<485)): bgY|=(l==i)
aY=np.where(bgY,0,255).astype(np.uint8)
aY=cv2.morphologyEx(aY,cv2.MORPH_OPEN,np.ones((2,2),np.uint8))
refY=np.zeros_like(yo); refY[:]=med
cv2.imwrite(SALIDA+'prueba_dbg.png',np.vstack([aR,aY]))
Z=lambda p:np.float32([[260+x/3,230+y/3] for x,y in p])
# tiburon, antes de borrarlo
aT=np.zeros_like(aY); cv2.fillPoly(aT,[np.int32(np.round(Z([(150,480),(158,450),(180,412),(210,392),(250,382),(300,385),(330,388),(345,372),(390,363),(399,385),(388,415),(430,440),(470,485),(482,490),(500,455),(549,443),(552,470),(540,515),(562,580),(545,580),(505,550),(488,540),(440,555),(390,565),(387,600),(365,600),(335,575),(300,582),(240,570),(190,545),(160,512)])))],255)
verde=cv2.cvtColor(yo,cv2.COLOR_BGR2HSV).astype(int); aT[(verde[...,0]>38)&(verde[...,0]<88)&(verde[...,1]>70)]=0
n,l,st,_=cv2.connectedComponentsWithStats(aT); aT[l!=1+st[1:,4].argmax()]=0
hueco=np.int32(np.round(Z([(614,138),(645,133),(694,140),(655,150),(618,163)]))); cv2.fillPoly(aY,[hueco],0)
# fuera el tiburon y el sobre viejo
fuera=np.zeros_like(aY); cv2.fillPoly(fuera,[np.int32(Z([(125,428),(640,446),(600,640),(120,640)]))],1); aY[fuera>0]=0
n,l,st,_=cv2.connectedComponentsWithStats(aY); aY[l!=1+st[1:,4].argmax()]=0
cY,mY=mate(yo,aY,refY,rango=70.)
KY=(.885,.955,.99); KR=(.90,.955,.985); cY,mY=repasar(cY,mY); cY=grad(cY,KY); cR=grad(cR,KR)
kY=1.74; XY=268; kR=1.528; XR=-552
P=lambda x,y:(XY+kY*x,kY*y)
b=fondo(255,331,1.6,3.2,'sala_sin_mesa.png')
b,AR=poner(b,cR,mR,kR/3,XR,0)
b,AY=poner(b,cY,mY,kY/3,XY,0)
# ---- sobre: cara del nombre
sob='<defs><linearGradient id="v" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9BE06B"/><stop offset="1" stop-color="#6CC64F"/></linearGradient></defs><rect width="480" height="340" fill="url(#v)"/>'
sob+='<g fill="none" stroke="#2F6B35" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"><path d="M84 176q10-34 22-2t18-8 12 16 20-12 14 10 20-8 12 12"/><path d="M90 206q50-8 112-2"/></g>'
sob+='<g stroke="#4E565F" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"><path d="M236 176C232 134 286 116 340 132C372 142 398 140 412 150C420 160 412 172 396 174C352 178 330 214 288 212C256 210 238 200 236 176z" fill="#A9B1BB"/><path d="M412 152l20-14M412 166l22 8" fill="none"/><path d="M322 128l10-20 16 26" fill="#A9B1BB"/><path d="M256 194q14 8 28 0" fill="none"/></g><g fill="#fff" stroke="#4E565F" stroke-width="4"><circle cx="258" cy="166" r="11"/><circle cx="288" cy="160" r="11"/></g><circle cx="260" cy="167" r="4.500" fill="#30363D"/><circle cx="290" cy="161" r="4.500" fill="#30363D"/><g fill="#EEF2F5"><circle cx="322" cy="152" r="4"/><circle cx="344" cy="160" r="4"/><circle cx="326" cy="176" r="4"/><circle cx="366" cy="154" r="4"/></g>'
T=svg(480,340,sob,2).astype(np.float32); T[...,:3]*=np.float32(KY)
q=[P(*p) for p in Z([(98,88),(607,61),(635,442),(133,423)])]
b=warp(b,T,q); b=linea(b,list(zip(q,q[1:]+q[:1])),(38,62,48),2.0)
# manos por delante del sobre
man=np.zeros_like(aY)
for pol in ([(48,104),(60,88),(85,87),(112,108),(142,145),(164,174),(166,188),(150,188),(125,174),(85,152),(52,128)],
            [(497,196),(519,165),(539,120),(560,91),(590,79),(622,81),(780,95),(780,345),(640,333),(608,326),(584,291),(581,250),(589,225),(583,200),(589,174),(617,139),(596,146),(561,176),(526,204),(505,206)]): cv2.fillPoly(man,[np.int32(np.round(Z(pol)))],255)
man[bgY]=0; cv2.fillPoly(man,[hueco],0)
cm=grad(cv2.resize(yo,None,fx=3,fy=3,interpolation=cv2.INTER_CUBIC),KY); am=np.clip((cv2.GaussianBlur(cv2.resize(man.astype(np.float32),None,fx=3,fy=3,interpolation=cv2.INTER_CUBIC),(0,0),1.6)-128)*2+128,0,255)
_,AM=poner(np.zeros((H,W,3),np.float32),cm,am,kY/3,XY,0)
som=cv2.GaussianBlur(cv2.warpAffine(AM,np.float32([[1,0,3],[0,1,6]]),(W,H)),(0,0),5)*poli(None,q)*.32
b=b*(1-som[...,None])+b*np.float32([.35,.45,.4])*som[...,None]
b,_=poner(b,cm,np.minimum(am,mY) if False else am,kY/3,XY,0)
# ---- llavero en la hebilla
kT=kY*.60; bx,by=P(731,452); tx,ty=260+372/3,230+372/3   # aleta: punto de cuelgue
ax,ay=bx-4,by+12
ct=grad(cv2.resize(yo,None,fx=3,fy=3,interpolation=cv2.INTER_CUBIC),KY); at=np.clip((cv2.GaussianBlur(cv2.resize(aT.astype(np.float32),None,fx=3,fy=3,interpolation=cv2.INTER_CUBIC),(0,0),2)-128)*2+128,0,255)
_,AT=poner(np.zeros((H,W,3),np.float32),ct,at,kT/3,ax-kT*tx,ay-kT*ty)
som=cv2.GaussianBlur(cv2.warpAffine(AT,np.float32([[1,0,7],[0,1,8]]),(W,H)),(0,0),6)*.38; b=b*(1-som[...,None])+b*np.float32([.35,.45,.4])*som[...,None]
b=linea(b,[((bx,by-14),(ax,ay+3))],(60,60,66),6); b=linea(b,[((bx,by-14),(ax,ay+3))],(178,182,190),3)
b,_=poner(b,ct,at,kT/3,ax-kT*tx,ay-kT*ty)
yy,xx=np.mgrid[:H,:W]; g_=np.clip(1-yy/760.,0,1)[...,None]; b=255-(255-b)*(1-g_*np.float32([.02,.045,.07]))
b=np.clip(b,0,255).astype(np.uint8); cv2.imwrite(SALIDA+'vispera_invitacion.png',b); caja_texto(b).save(SALIDA+'prueba_p3c.png')

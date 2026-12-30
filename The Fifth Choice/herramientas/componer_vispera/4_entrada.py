from comun import *
im=cv2.imread(RENDERS+'entrada_raiha.png')
hsv=cv2.cvtColor(im,cv2.COLOR_BGR2HSV).astype(int); h,s,v=hsv[...,0],hsv[...,1],hsv[...,2]
Y,Xx=np.mgrid[:720,:1280]
# --- figura: relleno desde las esquinas sobre el gris
ff=np.zeros((722,1282),np.uint8); t=cv2.GaussianBlur(im,(3,3),0)
for p in [(3,3),(1270,3),(3,700),(1270,700),(600,5),(760,60),(900,300)]:
    cv2.floodFill(t.copy(),ff,p,0,(4,4,4),(4,4,4),8|cv2.FLOODFILL_MASK_ONLY|(255<<8))
bg=ff[1:-1,1:-1]>0
ref=cv2.inpaint(cv2.resize(im,(320,180)),cv2.resize((~bg).astype(np.uint8),(320,180),interpolation=cv2.INTER_NEAREST),5,cv2.INPAINT_TELEA); ref=cv2.resize(cv2.GaussianBlur(ref,(0,0),6),(1280,720))
gris=(np.abs(im.astype(int)-ref.astype(int)).max(2)<14)
n,l,st,_=cv2.connectedComponentsWithStats((gris&~bg).astype(np.uint8))
for i in range(1,n):
    if st[i,4]>25 : bg|=(l==i)
ren=((Xx>765)&(Xx<890)&(Y>90)&(Y<175))|((Xx>470)&(Xx<540)&(Y>330)&(Y<458))|((Xx>815)&(Xx<915)&(Y>380)&(Y<470))|((Xx>884)&(Y>380))
bg|=ren&(v>125)&(s<60)&(np.abs(im.astype(int)-ref).max(2)<45)
a=np.where(bg,0,255).astype(np.uint8)
# fuera la tarjeta, menos el dedo
def z2(p): return np.int32([[340+x/3.3333,40+y/3.3333] for x,y in p])
tar=np.zeros_like(a); cv2.fillPoly(tar,[z2([(85,515),(200,45),(235,40),(545,125),(552,150),(435,615),(390,612),(90,540)])],1)
dedo=np.zeros_like(a); cv2.fillPoly(dedo,[z2([(262,410),(268,392),(290,384),(306,390),(312,405),(300,480),(275,562),(246,655),(160,660),(190,610),(212,560),(237,505),(252,455)])],1)
a[(tar>0)&(dedo==0)]=0
n,l,st,_=cv2.connectedComponentsWithStats(a); a[l!=1+st[1:,4].argmax()]=0
print('area',(a>0).mean())
# --- mano y brazo que van delante de la caja
def z1(p): return np.int32([[570+x/3.548,510+y/3.548] for x,y in p])
br=np.zeros_like(a)
cv2.fillPoly(br,[z1([(86,96),(100,82),(130,91),(190,117),(250,149),(330,183),(312,140),(306,112),(314,93),(328,88),(347,103),(377,143),(412,178),(437,213),(457,250),(477,293),(489,328),(542,378),(612,443),(682,503),(752,548),(832,578),(900,610),(948,650),(980,745),(665,745),(610,692),(540,612),(450,532),(383,471),(300,452),(210,418),(130,435),(98,392),(72,300),(50,180),(84,130)])],255)
for q in ([(108,132),(135,150),(182,186),(226,214),(218,224),(130,192),(100,183)],[(84,240),(192,280),(186,300),(84,284)],[(92,344),(188,354),(180,372),(104,392)]): cv2.fillPoly(br,[z1(q)],0)
azul=(h>97)&(h<113)&(s>115)&(v>85)
br[azul]=0
pelo=(((h>111)&(h<140)&(s>35)&(v<135))|(v<70))&~azul
mech=np.zeros_like(a); cv2.fillPoly(mech,[np.int32([(566,430),(604,430),(628,662),(560,662),(556,560)])],1); cv2.fillPoly(mech,[np.int32([(735,430),(806,430),(800,560),(740,665),(726,650),(752,560)])],1)
mp=((mech>0)&pelo).astype(np.uint8)*255; mp=cv2.morphologyEx(mp,cv2.MORPH_CLOSE,np.ones((3,3),np.uint8))
n,l,st,_=cv2.connectedComponentsWithStats(mp); mp[~np.isin(l,[i for i in range(1,n) if st[i,4]>250])]=0
front=np.maximum(br,mp)
mano=np.zeros_like(a); mano[(Y<330)&(Xx<470)]=1; mano=(a>0)&(mano>0)
E=3
col,aa=mate(im,a,ref)
K=(.90,.955,.985); col=grad(col,K)
up=lambda m,g=1.8: np.clip((cv2.GaussianBlur(cv2.resize(m.astype(np.float32),None,fx=E,fy=E,interpolation=cv2.INTER_CUBIC),(0,0),g)-150)*2+128,0,255)
cols=grad(cv2.resize(im,None,fx=E,fy=E,interpolation=cv2.INTER_CUBIC),K)
fa,ma=up(front),np.minimum(aa,up((mano*255).astype(np.uint8)))
cam=Cam(yh=300,f=1500,alt=18.4)
b=fondo(300,157,1.5,3.0)
k=1.08; X0=960-k*676; Y0=0
P=lambda x,y:(X0+k*x,Y0+k*y)
b,_=poner(b,col,aa,k/3,X0,Y0)
# --- entrada
def entrada(w=200,hh=286):
    pez='<path d="M52 128C70 92 118 84 146 118L176 96Q170 124 178 152L146 130C120 166 72 162 52 128z" fill="#F7FCFF" stroke="#1C5E94" stroke-width="4" stroke-linejoin="round"/><circle cx="76" cy="122" r="6" fill="#1C5E94"/><path d="M98 104q14 22 0 46" stroke="#1C5E94" stroke-width="4" fill="none"/><path d="M52 132q8 4 14 2" stroke="#1C5E94" stroke-width="3" fill="none"/>'
    bur="".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="#EAF8FF" stroke-width="3"/>' for x,y,r in((40,96,6),(30,76,4),(44,62,8)))
    ola="".join(f'<path d="M0 {y}q12.500-14 25 0t25 0t25 0t25 0t25 0t25 0t25 0t25 0V{hh}H0z" fill="{c}"/>' for y,c in((190,"#5FB6E6"),(212,"#3E97D2")))
    lin='<path d="M30 40H124M30 54H92" stroke="#EAF8FF" stroke-width="0"/><rect x="26" y="22" width="148" height="14" rx="7" fill="#EAF8FF" opacity=".85"/>'
    return svg(w,hh,f'<clipPath id="r"><rect x="3" y="3" width="{w-6}" height="{hh-6}" rx="12"/></clipPath><g clip-path="url(#r)"><rect width="{w}" height="{hh}" fill="#8FD3F4"/>{ola}{lin}{pez}{bur}<path d="M0 238H{w}" stroke="#fff" stroke-width="3" stroke-dasharray="9 7"/><path d="M24 260H110M130 260H176" stroke="#EAF8FF" stroke-width="7" stroke-linecap="round"/></g><rect x="4" y="4" width="{w-8}" height="{hh-8}" rx="11" fill="none" stroke="#2B3A55" stroke-width="4"/>',3)
def rot(cx,cy,w,hh,ang):
    c,sn=math.cos(math.radians(ang)),math.sin(math.radians(ang)); return [(cx+c*x-sn*y,cy+sn*x+c*y) for x,y in((-w/2,-hh/2),(w/2,-hh/2),(w/2,hh/2),(-w/2,hh/2))]
q=[P(*p) for p in rot(436,150,112,160,13)]
te=entrada().astype(np.float32); te[...,:3]*=np.float32([.93,.97,1.0]); b=warp(b,te,q)
sm=np.zeros((H,W),np.float32); C_,A_=poner(np.zeros((H,W,3),np.float32),cols,ma,k/3,X0,Y0)
m_=poli(None,q); som=cv2.GaussianBlur(cv2.warpAffine(A_,np.float32([[1,0,4],[0,1,4]]),(W,H)),(0,0),4)*m_*.30
b=b*(1-som[...,None])+b*np.float32([.5,.4,.4])*som[...,None]
b,_=poner(b,col,ma,k/3,X0,Y0)
# --- caja abrazada
t0,t1,t2=tex_caja(4); w_,h_=276,208; ang=-7
qf=[P(*p) for p in rot(652,592,w_,h_,ang)]
c_,s_=math.cos(math.radians(ang)),math.sin(math.radians(ang)); up_=(-s_*-1,0)
d=30; ux,uy=(s_*d*k,-c_*d*k); lado=[(qf[0][0]+ux+6,qf[0][1]+uy*.8),(qf[1][0]+ux-6,qf[1][1]+uy*.8),qf[1],qf[0]]
som=cv2.GaussianBlur(np.maximum(poli(None,qf),poli(None,lado)),(0,0),9)*.38
b=b*(1-som[...,None])+b*np.float32([.35,.35,.45])*som[...,None]
L=np.float32([.90,.965,1.0])
tl=t1.astype(np.float32); tl[...,:3]*=L; tl=cv2.resize(tl,None,fx=1.3,fy=1); b=warp(b,tl,lado); b=linea(b,list(zip(lado,lado[1:]+lado[:1])),(84,74,84),1.8)
tf=cv2.rotate(t0,cv2.ROTATE_90_CLOCKWISE); tf=t0 if False else None
cara=svg(400,300,'<rect width="400" height="300" fill="#F3F5FA"/>'+campanas(400,300,86,.82,6)+cinta(120,-12,86,130)+cinta(235,-14,97,120)+cinta(-16,150,-5,120)+cinta(300,190,7,120)+cinta(70,250,4,130)+cinta(250,262,-6,120)).astype(np.float32); cara[...,:3]*=L*.98
b=warp(b,cara,qf); b=linea(b,list(zip(qf,qf[1:]+qf[:1])),(84,74,84),1.8)
C2,A2=poner(np.zeros((H,W,3),np.float32),cols,fa,k/3,X0,Y0)
mc=np.maximum(poli(None,qf),poli(None,lado)); som=cv2.GaussianBlur(cv2.warpAffine(A2,np.float32([[1,0,5],[0,1,9]]),(W,H)),(0,0),6)*mc*.36
b=b*(1-som[...,None])+b*np.float32([.45,.42,.5])*som[...,None]
b,_=poner(b,cols,fa,k/3,X0,Y0)
# --- mesa y cuatro cajas, con el hueco de la quinta
b=mesa(b,cam,Zr=74,ancho=170)
yy,xx=np.mgrid[:H,:W]; ye=300+1500*18.4/74
sh=np.exp(-((xx-960)/300.)**4)*np.clip(1-(yy-ye)/60.,0,1)*(yy>ye+1)*.45
b=b*(1-sh[...,None])+b*np.float32([.35,.42,.5])*sh[...,None]
for i in (0,3,1,2):
    X=(-28.2,-14.4,14.4,28.2)[i]; b=caja(b,cam,i,X=X,Z=57.5,d=15,ang=(3,-2,2,-3)[i])
g_=np.clip(1-yy/760.,0,1)[...,None]; b=255-(255-b)*(1-g_*np.float32([.02,.045,.07]))
b=np.clip(b,0,255).astype(np.uint8)
cv2.imwrite(SALIDA+'vispera_entrada.png',b); caja_texto(b).save(SALIDA+'prueba_p2c.png')

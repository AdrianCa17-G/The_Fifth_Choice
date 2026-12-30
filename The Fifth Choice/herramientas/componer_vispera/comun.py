from rutas import *
import cv2, numpy as np, io, math, cairosvg
from PIL import Image
W,H=1920,1080
# ---------- textura de la caja (mismo papel y cinta que ui/album/regalo_*.png)
def g(x,y,r,z,c): return f'<g transform="translate({x} {y}) rotate({r}) scale({z})">{c}</g>'
DEF='<defs><linearGradient id="cam" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#E3E8F0"/><stop offset=".5" stop-color="#AEB7C6"/><stop offset="1" stop-color="#D6DCE6"/></linearGradient></defs>'
def campana(x,y,r,z): return g(x,y,r,z,'<path d="M0-26C16-26 17-6 20 8L26 16H-26L-20 8C-17-6-16-26 0-26z" fill="url(#cam)" stroke="#929CAD" stroke-width="2"/><circle cy="20" r="5" fill="#929CAD"/><path d="M-9-14q-4 8-5 18" stroke="#fff" stroke-width="3" fill="none" stroke-linecap="round"/><path d="M0-26C-6-40-22-38-20-30C-19-24-8-24 0-26C6-40 22-38 20-30C19-24 8-24 0-26z" fill="#C6CEDB" stroke="#929CAD" stroke-width="2"/>')
def cinta(x,y,r,w,h=34):
    n=5; s=h/n
    d="M0 0"+"".join(f"L{4 if i%2 else 0} {i*s}" for i in range(1,n))+f"L0 {h}L{w} {h}"+"".join(f"L{w-(4 if i%2 else 0)} {h-i*s}" for i in range(1,n))+f"L{w} 0z"
    return g(x,y,r,1,f'<path d="{d}" fill="#F0DFAE" fill-opacity=".74" stroke="#C9B277" stroke-width="1.6"/><path d="M8 {h*.3}H{w-10}" stroke="#fff" stroke-width="3" opacity=".65"/>')
def campanas(w,h,paso,z,ph=0):
    o="";fila=0;y=-10+ph
    while y<h+30:
        x=-10+(paso/2 if fila%2 else 0)
        while x<w+30:
            o+=campana(x,y,(-14,12,-4,16)[(fila+int(x/paso))%4],z);x+=paso
        y+=paso*.72;fila+=1
    return o
def svg(w,h,c,k=2):
    b=cairosvg.svg2png(bytestring=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w*k}" height="{h*k}">{DEF}{c}</svg>'.encode())
    return cv2.cvtColor(np.asarray(Image.open(io.BytesIO(b)).convert('RGBA')),cv2.COLOR_RGBA2BGRA)
CINTAS=[ # por caja: leves diferencias de cinta, siempre en el mismo orden 1..5
 [(60,-14,84,150),(150,-10,97,140),(-20,190,-5,120),(215,120,8,110),(70,250,3,130)],
 [(80,-14,92,150),(190,-10,80,140),(-18,150,6,110),(210,230,-7,115),(60,300,-4,120)],
 [(70,-14,97,140),(170,-10,86,160),(-20,230,4,120),(212,140,-6,110),(90,220,9,110)],
 [(95,-14,85,155),(200,-10,95,130),(-18,120,-8,118),(214,260,5,112),(50,240,-3,130)],
 [(65,-14,90,150),(180,-10,99,150),(-20,250,-3,116),(208,170,9,116),(80,190,-6,120)]]
def tex_caja(i,w=300,d=400,h=90):
    c=CINTAS[i%5]
    cara=f'<rect width="{w}" height="{d}" fill="#FDFDFE"/>'+campanas(w,d,86,.82)+"".join(cinta(*t) for t in c)
    fr=f'<rect width="{w}" height="{h}" fill="#F0F2F7"/>'+campanas(w,h,86,.82,20)+cinta(40+i*9,-30,88,130)+cinta(190-i*7,-20,95,130)+cinta(-10,40,4,90)+cinta(230,30,-6,90)
    la=f'<rect width="{d}" height="{h}" fill="#DFE3EB"/>'+campanas(d,h,86,.82,20)+cinta(150,-20,92,130)
    return svg(w,d,cara),svg(w,h,fr),svg(d,h,la)
# ---------- camara
class Cam:
    def __init__(s,yh,f,alt,cx=960): s.yh,s.f,s.alt,s.cx=yh,f,alt,cx
    def p(s,X,Y,Z): return (s.cx+s.f*X/Z, s.yh+s.f*(s.alt-Y)/Z)
SS=2
def warp(base,tex,quad):
    h,w=tex.shape[:2]
    M=cv2.getPerspectiveTransform(np.float32([[0,0],[w,0],[w,h],[0,h]]),np.float32(quad)*SS)
    t=tex.astype(np.float32); a=t[...,3:]/255; t=np.dstack([t[...,:3]*a,t[...,3]])
    o=cv2.warpPerspective(t,M,(W*SS,H*SS),flags=cv2.INTER_AREA)
    o=cv2.resize(o,(W,H),interpolation=cv2.INTER_AREA); al=o[...,3:]/255
    return base*(1-al)+o[...,:3]
def poli(sh,q,blur=0,v=1.0):
    m=np.zeros((H*SS,W*SS),np.uint8); cv2.fillPoly(m,[np.int32(np.float32(q)*SS)],255)
    m=cv2.resize(m,(W,H),interpolation=cv2.INTER_AREA).astype(np.float32)/255
    return (cv2.GaussianBlur(m,(0,0),blur) if blur else m)*v
def linea(base,qs,col,gr):
    m=np.zeros((H*SS,W*SS),np.uint8)
    for a,b in qs: cv2.line(m,tuple(np.int32(np.float32(a)*SS)),tuple(np.int32(np.float32(b)*SS)),255,int(gr*SS),cv2.LINE_AA)
    m=cv2.resize(m,(W,H),interpolation=cv2.INTER_AREA).astype(np.float32)[...,None]/255
    return base*(1-m)+np.float32(col)*m
def caja(base,cam,i,X,Z,ang=0,w=12,d=16,h=3.6,luz=(0.90,0.965,1.0),linea_g=1.7,mask=None):
    """X centro, Z borde cercano al centro; ang en grados. BGR luz calida."""
    c,s=math.cos(math.radians(ang)),math.sin(math.radians(ang)); Zc=Z+d/2
    R=lambda x,z:(X+c*x-s*z, Zc+s*x+c*z)
    fl,fr,br,bl=[R(-w/2,-d/2),R(w/2,-d/2),R(w/2,d/2),R(-w/2,d/2)]
    P=lambda q,y:cam.p(q[0],y,q[1])
    t0,t1,t2=tex_caja(i)
    L=np.float32(luz)
    def tint(t,k): t=t.astype(np.float32); t[...,:3]*=L*k; return t
    # sombra de contacto
    sm=poli(None,[P(fl,0),P(fr,0),P(br,0),P(bl,0)])
    M=np.float32([[1,0,10],[0,1,9]]); sh=cv2.GaussianBlur(cv2.warpAffine(sm,M,(W,H)),(0,0),11)*.50
    sh=np.maximum(sh,cv2.GaussianBlur(cv2.warpAffine(sm,np.float32([[1,0,3],[0,1,4]]),(W,H)),(0,0),3)*.55)[...,None]
    base=base*(1-sh)+base*np.float32([.25,.32,.42])*sh
    lados=[]
    # lateral visible
    if P(fr,0)[0] < P(br,0)[0]: lados.append((t2,[P(fr,h),P(br,h),P(br,0),P(fr,0)]))
    if P(fl,0)[0] > P(bl,0)[0]: lados.append((t2,[P(bl,h),P(fl,h),P(fl,0),P(bl,0)]))
    for t,q in lados: base=warp(base,tint(t,.90),q); base=linea(base,[(q[0],q[1]),(q[1],q[2]),(q[2],q[3]),(q[3],q[0])],(84,74,84),linea_g)
    q=[P(fl,h),P(fr,h),P(fr,0),P(fl,0)]; base=warp(base,tint(t1,.94),q); base=linea(base,list(zip(q,q[1:]+q[:1])),(84,74,84),linea_g)
    q=[P(bl,h),P(br,h),P(fr,h),P(fl,h)]; base=warp(base,tint(t0,1.0),q); base=linea(base,list(zip(q,q[1:]+q[:1])),(84,74,84),linea_g)
    return base
# ---------- mesa
def mesa(base,cam,Zr,ancho,Zf=20,grosor=0,seed=3):
    rng=np.random.default_rng(seed); th,tw=1200,1600
    n=cv2.GaussianBlur(cv2.resize(rng.normal(size=(300,24)).astype(np.float32),(tw,th),interpolation=cv2.INTER_CUBIC),(0,0),2)
    n2=cv2.resize(rng.normal(size=(900,10)).astype(np.float32),(tw,th),interpolation=cv2.INTER_CUBIC)
    onda=np.sin(np.linspace(0,1,th)[:,None]*70+1.6*cv2.resize(rng.normal(size=(5,6)).astype(np.float32),(tw,th),interpolation=cv2.INTER_CUBIC))
    v=np.clip(.55*n+.30*n2+.35*onda,-2,2)[...,None]
    col=np.float32([64,114,178])+v*np.float32([7,10,11])
    # brillo de la lampara
    yy,xx=np.mgrid[:th,:tw]; br=np.exp(-(((xx/tw-.5)/.36)**2+((yy/th-.10)/.40)**2))[...,None]
    col=col+br*np.float32([48,58,42])
    t=np.dstack([np.clip(col,0,255),np.full((th,tw),255,np.float32)])
    q=[cam.p(-ancho/2,0,Zr),cam.p(ancho/2,0,Zr),cam.p(ancho/2,0,Zf),cam.p(-ancho/2,0,Zf)]
    base=warp(base,t,q)
    base=linea(base,[(q[0],q[1]),(q[1],q[2]),(q[0],q[3])],(38,58,96),4)
    base=linea(base,[((q[0][0]+4,q[0][1]+5),(q[1][0]-4,q[1][1]+5))],(140,205,245),2.4)
    return base
def fondo(x0,y0,esc,blur,f='sala.png'):
    s=cv2.imread(SALIDA+f); w,h=int(W/esc),int(H/esc)
    c=cv2.resize(s[y0:y0+h,x0:x0+w],(W,H),interpolation=cv2.INTER_CUBIC)
    return cv2.GaussianBlur(c,(0,0),blur).astype(np.float32)
def poner(base,rgb,a,esc,x,y):
    if esc<.8:
        rgb=cv2.resize(rgb.astype(np.float32),None,fx=esc,fy=esc,interpolation=cv2.INTER_AREA); a=cv2.resize(a.astype(np.float32),None,fx=esc,fy=esc,interpolation=cv2.INTER_AREA); esc=1.0
    M=np.float32([[esc,0,x],[0,esc,y]]); A=a.astype(np.float32)/255
    C=cv2.warpAffine(rgb.astype(np.float32),M,(W,H),flags=cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_REPLICATE); A=np.clip(cv2.warpAffine(A,M,(W,H),flags=cv2.INTER_CUBIC),0,1)[...,None]
    return base*(1-A)+C*A, A[...,0]
def caja_texto(img):
    b=Image.fromarray(cv2.cvtColor(np.clip(img,0,255).astype(np.uint8),cv2.COLOR_BGR2RGB)).convert('RGBA'); b.alpha_composite(Image.open(GAME+'ui/caja.png').convert('RGBA'),(290,804)); return b.convert('RGB')
def recorte_madera(im):
    """Raiha de Haruka sobre suelo de madera naranja."""
    hsv=cv2.cvtColor(im,cv2.COLOR_BGR2HSV).astype(int); h,s,v=hsv[...,0],hsv[...,1],hsv[...,2]
    m=np.full(im.shape[:2],cv2.GC_PR_FGD,np.uint8)
    fondo=((h<26)&(s>125))
    m[cv2.erode(fondo.astype(np.uint8),np.ones((3,3)))>0]=cv2.GC_BGD
    return m
def grad(rgb,k): return np.clip(rgb.astype(np.float32)*np.float32(k),0,255)
def tira(base,cx,cy,ang,w,h,alfa=.80,sombra=True):
    """trozo de cinta adhesiva suelto, en pixeles"""
    t=svg(w+8,h+8,cinta(4,4,0,w,h),4).astype(np.float32); t[...,:3]*=np.float32([.92,.97,1.0])
    c,s=math.cos(math.radians(ang)),math.sin(math.radians(ang)); W2,H2=(w+8)/2,(h+8)/2
    R=lambda x,y:(cx+c*x-s*y,cy+s*x+c*y); q=[R(-W2,-H2),R(W2,-H2),R(W2,H2),R(-W2,H2)]
    if sombra:
        m=cv2.warpAffine(poli(None,q),np.float32([[1,0,2],[0,1,3]]),(W,H)); m=cv2.GaussianBlur(m,(0,0),2.2)[...,None]*.28; base=base*(1-m)+base*np.float32([.35,.35,.5])*m
    return warp(base,t,q)
def tubo(base,x0,x1,y,r,inc=0):
    """tubo de carton tumbado, de x0 a x1 (pixeles), boca a la derecha"""
    s=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W*2}" height="{H*2}"><defs><linearGradient id="t" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#C79A68"/><stop offset=".3" stop-color="#DDB583"/><stop offset="1" stop-color="#8F6540"/></linearGradient></defs>
    <g transform="rotate({inc} {(x0+x1)/2} {y})"><path d="M{x0} {y-r}H{x1}V{y+r}H{x0}A{r*.42} {r} 0 0 1 {x0} {y-r}z" fill="url(#t)" stroke="#4B3324" stroke-width="2.4"/>
    <path d="M{x0+70} {y-r}q26 {r} 0 {2*r}M{x0+190} {y-r}q26 {r} 0 {2*r}M{x0+310} {y-r}q26 {r} 0 {2*r}" stroke="#A87C50" stroke-width="2" fill="none"/>
    <ellipse cx="{x1}" cy="{y}" rx="{r*.42}" ry="{r}" fill="#C39866" stroke="#4B3324" stroke-width="2.4"/><ellipse cx="{x1}" cy="{y}" rx="{r*.33}" ry="{r*.80}" fill="#55392A"/></g></svg>'''
    t=cv2.cvtColor(np.asarray(Image.open(io.BytesIO(cairosvg.svg2png(bytestring=s.encode()))).convert('RGBA')),cv2.COLOR_RGBA2BGRA)
    t=cv2.resize(t,(W,H),interpolation=cv2.INTER_AREA).astype(np.float32); a=t[...,3:]/255
    return base*(1-a)+t[...,:3]*a

def contornear(col,a,E=3,grosor=1.5,meter=1.2):
    """Devuelve color y alfa a x3 con el contorno redibujado: linea fina, oscura, del tono de lo que rodea."""
    k3=np.ones((3,3),np.uint8); den=cv2.erode(a,k3,iterations=2); f=(den>0).astype(np.float32)
    num,dd=np.zeros_like(col),np.zeros(f.shape,np.float32)
    ext=col.copy(); lleno=f>0
    for sg in (1.2,2.5,5):
        n_=cv2.GaussianBlur(col*f[...,None],(0,0),sg); d_=cv2.GaussianBlur(f,(0,0),sg)
        p=(~lleno)&(d_>.02); ext[p]=(n_/np.maximum(d_,1e-3)[...,None])[p]; lleno|=p
    C=cv2.resize(ext,None,fx=E,fy=E,interpolation=cv2.INTER_CUBIC)
    A=cv2.GaussianBlur(cv2.resize(a.astype(np.float32)/255,None,fx=E,fy=E,interpolation=cv2.INTER_CUBIC),(0,0),E*.75)
    M=(A>.5).astype(np.uint8); dentro=cv2.distanceTransform(M,cv2.DIST_L2,5); fuera=cv2.distanceTransform(1-M,cv2.DIST_L2,5); d=dentro-fuera
    alfa=np.clip(d+E*.5+.5,0,1)
    lin=np.clip((E*(grosor-.5)-d)/1.5,0,1)*(alfa>0)
    # no repasar la zona cortada por el borde del cuadro
    lum=C@np.float32([.114,.587,.299]); lin*=np.clip((lum-70)/60,0,1)*.9+.1
    osc=C*np.float32([.36,.30,.36]); osc=np.minimum(osc,np.float32([85,70,105]))
    lin=cv2.GaussianBlur(lin.astype(np.float32),(0,0),.8)[...,None]
    return C*(1-lin)+osc*lin,(alfa*255).astype(np.float32)

def suavizar(im,a,E=3,meter=.45):
    """Recorte sobre gris liso: conserva la linea original y solo suaviza el borde (x3)."""
    k3=np.ones((3,3),np.uint8); den=cv2.erode(a,k3); f=(den>0).astype(np.float32); col=im.astype(np.float32); ext=col.copy(); lleno=f>0
    for sg in (1.0,2.5,5):
        n_=cv2.GaussianBlur(col*f[...,None],(0,0),sg); d_=cv2.GaussianBlur(f,(0,0),sg); p=(~lleno)&(d_>.02); ext[p]=(n_/np.maximum(d_,1e-3)[...,None])[p]; lleno|=p
    ring=(a>0)&(den==0); osc=(col.max(2)<ext.max(2)); usa=np.where((ring&osc)[...,None],col,ext); C0=np.where((den>0)[...,None],col,usa)
    C=cv2.resize(C0,None,fx=E,fy=E,interpolation=cv2.INTER_CUBIC)
    A=cv2.GaussianBlur(cv2.resize(a.astype(np.float32)/255,None,fx=E,fy=E,interpolation=cv2.INTER_CUBIC),(0,0),E*.7)
    M=(A>.5).astype(np.uint8); d=cv2.distanceTransform(M,cv2.DIST_L2,5)-cv2.distanceTransform(1-M,cv2.DIST_L2,5)
    return np.clip(C,0,255),(np.clip(d/2.0+.5-E*meter/2,0,1)*255).astype(np.float32)

def mate(im,a,ref,E=3,rango=85.):
    """Alfa por diferencia con el gris en el anillo exterior; la linea original queda intacta."""
    I=im.astype(np.float32); R=ref.astype(np.float32); k3=cv2.getStructuringElement(cv2.MORPH_CROSS,(3,3))
    d=np.abs(I-R).max(2); e1=cv2.erode(a,k3)>0
    soft=np.clip((d-4)/rango,0,1); al=np.where(e1,1.0,np.where(a>0,soft,0.0)).astype(np.float32)
    # segundo anillo: solo si sigue siendo casi gris
    e2=cv2.erode(a,k3,iterations=2)>0; r2=e1&~e2&(d<28)&(I.max(2)<R.max(2)+4); al[r2]=np.clip((d[r2]+20)/rango,0,1)
    col=(I-(1-al[...,None])*R)/np.maximum(al[...,None],.12)
    # fuera y en alfas bajas, color de la linea vecina
    ok=(al>.6).astype(np.float32); num=cv2.GaussianBlur(np.clip(col,0,255)*ok[...,None],(0,0),1.0); dd=cv2.GaussianBlur(ok,(0,0),1.0)[...,None]
    ext=np.where(dd>.01,num/np.maximum(dd,.01),I); col=np.where((al>.6)[...,None],np.clip(col,0,255),ext)
    up=lambda z:cv2.resize(z.astype(np.float32),None,fx=E,fy=E,interpolation=cv2.INTER_CUBIC)
    return np.clip(up(col),0,255),np.clip(up(al)*255,0,255)

def quitar_gris(im,semillas,tol=4,bolsa=25,dif=14,extra=None):
    ff=np.zeros((im.shape[0]+2,im.shape[1]+2),np.uint8); t=cv2.GaussianBlur(im,(3,3),0)
    for p in semillas: cv2.floodFill(t.copy(),ff,p,0,(tol,)*3,(tol,)*3,8|cv2.FLOODFILL_MASK_ONLY|(255<<8))
    bg=ff[1:-1,1:-1]>0
    peq=(320,180); ref=cv2.inpaint(cv2.resize(im,peq,interpolation=cv2.INTER_AREA),cv2.dilate(cv2.resize((~bg).astype(np.uint8),peq,interpolation=cv2.INTER_NEAREST),np.ones((3,3))),5,cv2.INPAINT_TELEA)
    ref=cv2.resize(cv2.GaussianBlur(ref,(0,0),6),(im.shape[1],im.shape[0]))
    g_=np.abs(im.astype(int)-ref.astype(int)).max(2)<dif
    n,l,st,_=cv2.connectedComponentsWithStats((g_&~bg).astype(np.uint8))
    for i in range(1,n):
        if st[i,4]>bolsa: bg|=(l==i)
    return bg,ref

def repasar(C,A,E=3,ancho=1.1,op=.62,suave=1.0):
    """Suaviza el borde y repasa el contorno con una linea fina del tono de lo que rodea. C y A ya van a x3."""
    S=cv2.GaussianBlur(A/255.,(0,0),E*suave); M=(S>.5).astype(np.uint8)
    d=cv2.distanceTransform(M,cv2.DIST_L2,5)-cv2.distanceTransform(1-M,cv2.DIST_L2,5)
    alfa=np.clip(d/1.5+.5,0,1); f=(d>E*1.2).astype(np.float32)
    n_=cv2.GaussianBlur(C*f[...,None],(0,0),E*1.6); q_=cv2.GaussianBlur(f,(0,0),E*1.6)[...,None]
    dentro=np.where(q_>.01,n_/np.maximum(q_,.01),C)
    base=np.where((d<E*.8)[...,None],np.minimum(C,dentro),C)
    lin=np.clip((E*ancho-np.abs(d-E*ancho*.4))/1.5,0,1)[...,None]*op
    osc=dentro*np.float32([.30,.30,.42])
    return base*(1-lin)+np.minimum(osc,base)*lin,(alfa*255).astype(np.float32)

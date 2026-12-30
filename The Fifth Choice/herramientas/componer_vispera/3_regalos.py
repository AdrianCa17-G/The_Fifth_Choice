from comun import *
im=cv2.imread(RENDERS+'regalos_raiha.png')
hsv=cv2.cvtColor(im,cv2.COLOR_BGR2HSV).astype(int); h,s,v=hsv[...,0],hsv[...,1],hsv[...,2]
Y,Xx=np.mgrid[:720,:1280]
m=np.full(im.shape[:2],cv2.GC_PR_FGD,np.uint8)
m[cv2.erode(((h<27)&(s>125)).astype(np.uint8),np.ones((3,3)))>0]=cv2.GC_BGD
m[((h>85)&(h<135)&(s>40))|((s<70)&(v>190))]=cv2.GC_FGD
cv2.ellipse(m,(642,335),(130,112),0,0,360,cv2.GC_FGD,-1)
m[676:]=cv2.GC_BGD
cv2.grabCut(im,m,None,np.zeros((1,65)),np.zeros((1,65)),4,cv2.GC_INIT_WITH_MASK)
a=(((m==1)|(m==3))*255).astype(np.uint8)
n,l,st,_=cv2.connectedComponentsWithStats(a); a[~np.isin(l,[i for i in range(1,n) if st[i,4]>900])]=0
a[(Xx<345)&(Y<200)&(h<30)&(s>60)]=0; a[(Xx>748)&(Xx<774)&(Y>250)&(Y<300)]=255
a[(Xx>388)&(Xx<406)&(Y>404)&(Y<422)&(h<40)&(s>70)]=0
piel=np.median(im[395:410,700:720].reshape(-1,3),0)
ama=((Xx>755)&(Xx<776)&(Y>250)&(Y<292)&(h>13)&(h<45)&(s>45)&(v>95)).astype(np.uint8)
ama=cv2.GaussianBlur(cv2.dilate(ama,np.ones((3,3),np.uint8)).astype(np.float32),(0,0),.7)[...,None]
col=im.astype(np.float32)*(1-ama)+piel.astype(np.float32)*ama
col,aa=contornear(col,a)
col=grad(col,(.90,.955,.985))
cam=Cam(yh=300,f=1500,alt=18.4)
b=fondo(300,157,1.5,3.0)
k=1.5*.745; X0=960-k*640
b,A=poner(b,col,aa,k/3,X0,0)
P=lambda x,y:(X0+k*x,k*y)
# cinta: dedos y pelo
for x,y,an,w,hh in [(286,342,-38,34,20),(345,322,68,36,19),(1072,342,-52,36,20)]:
    b=tira(b,*P(x,y),an,w,hh)
b=tira(b,*P(742,205),24,64,25)
b=mesa(b,cam,Zr=92,ancho=170)
# sombra de ella sobre el borde de la mesa
yy,xx=np.mgrid[:H,:W]; sh=np.exp(-((xx-960)/330.)**4)*np.clip(1-(yy-602)/42.,0,1)*(yy>603)*.42
b=b*(1-sh[...,None])+b*np.float32([.35,.42,.5])*sh[...,None]
b=tubo(b,1500,1862,575,33,2.0)
for i in (0,4,1,3,2): b=caja(b,cam,i,X=(i-2)*13.7,Z=60,ang=(3,-3,1,-2,-4)[i])
# luz calida comun desde arriba
g_=np.clip(1-yy/760.,0,1)[...,None]; b=255-(255-b)*(1-g_*np.float32([.02,.045,.07]))
r=b[448:470,684:700]; q=(r@np.float32([.114,.587,.299])>95)&(np.arange(684,700)[None]>686+ (468-np.arange(448,470)[:,None])*.35-0); r[q]=np.float32([78,84,94]); b[448:470,684:700]=cv2.GaussianBlur(r,(0,0),.6)*q[...,None]+r*(~q[...,None])
b=np.clip(b,0,255).astype(np.uint8)
cv2.imwrite(SALIDA+'vispera_regalos.png',b); caja_texto(b).save(SALIDA+'prueba_p1c.png')
print('S',cv2.cvtColor(b,cv2.COLOR_BGR2HSV)[...,1].mean())

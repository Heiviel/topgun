"""Vencejo, interceptor industrial biplaza de motor. Morro -Y, izquierda +X, suelo z=0 con el tren fuera. Metros."""
import sys;sys.path.insert(0,__import__("os").getcwd())
import taller
from taller import *
from scipy.interpolate import PchipInterpolator as PC
NOMBRE='Vencejo';AF=AR=TR=0;R=.3;wc=V((0,0,0))
taller.warp=lambda p:p;taller.cuts=lambda b,m,w:None
def cur(d):
    k=sorted(d);q=PC(k,[d[i] for i in k]);return lambda x:float(q(min(k[-1],max(k[0],x))))
pw=lambda v,e:math.copysign(abs(v)**e,v)
# ================= fuselaje: superficie maestra F(y,u,s), u=0 quilla, u=1 lomo
w=cur({-5.46:.05,-5.30:.17,-4.9:.31,-4.2:.47,-3.2:.62,-2.0:.72,-1.0:.79,0:.80,1.5:.76,2.8:.58,3.6:.34,4.05:.12})
zt=cur({-5.46:1.60,-5.30:1.68,-4.9:1.78,-4.2:1.92,-3.35:2.06,-2.0:2.20,-1.35:2.44,-.6:2.47,.6:2.42,1.8:2.30,2.8:2.14,3.6:1.98,4.05:1.86})
zq=cur({-5.46:1.54,-5.30:1.45,-4.9:1.36,-4.2:1.24,-3.2:1.13,-2.0:1.06,-1.0:1.04,0:1.05,1.5:1.12,2.8:1.32,3.6:1.52,4.05:1.70})
ne=cur({-5.46:2.2,-4.9:2.7,-3.5:3.2,0:3.4,2.8:3.0,4.05:2.3})
def F(y,u,s=1,d=0):
    a=math.pi*min(1,max(0,u));e=2/ne(y);zc=zq(y)+.46*(zt(y)-zq(y));h=(zt(y)-zc if a>math.pi/2 else zc-zq(y))+d
    return V((s*(w(y)+d)*abs(math.sin(a))**e,y,zc-h*pw(math.cos(a),e)))
def ux(y,x,alto=0):    # u donde el semiancho vale x (por abajo o por arriba)
    a,b=(.5,1.) if alto else (0.,.5)
    for _ in range(40):
        m=(a+b)/2
        if (F(y,m).x<x)!=bool(alto): a=m
        else: b=m
    return (a+b)/2
UU=[.03,.07,.12,.17,.22,.27,.32,.37,.42,.46,.5,.54,.58,.63,.68,.73,.78,.83,.88,.93,.97]
def ys(a,b,p=.16): n=max(2,int((b-a)/p)+1);return linsp(a,b,n)[1:-1]
US=.655;YC0,YC1=-3.35,-1.35                     # borde y extremos de la cabina
BF=(-3.22,-1.72,.21)                            # pozo del tren delantero
for s,L in((1,'L'),(-1,'R')):
    f=lambda y,u,s=s:F(y,u,s);o=(s,0,.05)
    def pan(n,P,m='PINTURA',t=.03,b='chasis',bev=.006):
        a_=[p[0] for p in P];piel(n+' '+L,P,f,ys(min(a_),max(a_)),UU,t,b,m,o,bev,32)
    pan('Morro',[(-5.46,0),(-4.86,0),(-4.86,1),(-5.46,1)],'PLASTICO')
    pan('Proa',[(-4.85,0),(-3.36,0),(-3.36,1),(-4.85,1)])
    y0,y1,xb=BF;bo=[(y,ux(y,xb)) for y in linsp(y0,y1,9)]
    pan('Vientre',[(-3.35,0),(y0,0)]+bo+[(y1,0),(-1.35,0),(-1.35,.36),(-3.35,.36)])
    pan('Flanco cabina',[(-3.35,.363),(-1.35,.363),(-1.35,US),(-3.35,US)])
    pan('Dorso',[(-1.34,.36),(.30,.36),(.30,1),(-1.34,1)]);pan('Panza',[(-1.34,0),(.30,0),(.30,.357),(-1.34,.357)])
    pan('Popa',[(.31,0),(2.05,0),(2.05,1),(.31,1)]);pan('Cola',[(2.06,0),(4.05,0),(4.05,1),(2.06,1)])
    # compuertas del tren delantero
    piel('Compuerta F'+L,[(y0+.008,0)]+[(y,ux(y,xb-.008)) for y in linsp(y0+.008,y1-.008,9)]+[(y1-.008,0)],f,ys(y0,y1),[.03,.07,.12],.022,'comp_F'+L,'PINTURA',(0,0,-1),.004)
    # regala de la cabina
    grid('Regala '+L,[[F(y,US,s)+V((s*dx,0,dz)) for y in linsp(YC0,YC1,18)] for dx,dz in((.012,-.03),(.014,.012),(-.06,.014),(-.075,-.10))],.008,'chasis','PLASTICO',(s,0,.5),0)
    # tomas y rejillas del costado
    for i in range(6): y=-.95+i*.085;grid('Branquia '+L,[[F(y+dy+.10*(u-.45)*3,u,s,dx) for u in linsp(.40,.56,6)] for dy,dx in((0,-.012),(.022,.022),(.045,.020),(.05,-.012))],.006,'chasis','PLASTICO',(s,0,0),0)
def recuadro(x0,x1,z0,z1,r_=(.03,.03),k=5):
    a,b=r_;P=[]
    for cx,cz,t0 in((x1-a,z0+b,-90),(x1-a,z1-b,0),(x0+a,z1-b,90),(x0+a,z0+b,180)):
        for i in range(k+1): t=math.radians(t0+90*i/k);P.append((cx+a*math.cos(t),cz+b*math.sin(t)))
    return P
def registro(n,f,cx,cy,sx,sy,out,m='PINTURA',d=.010,b='chasis',r_=.3):   # tapa de mantenimiento con volumen, sobre f(a,b,altura)
    P=recuadro(cx-sx/2,cx+sx/2,cy-sy/2,cy+sy/2,(sx*r_,sy*r_));piel(n,P,lambda a,c:f(a,c,d),linsp(cx-sx/2,cx+sx/2,5)[1:-1],linsp(cy-sy/2,cy+sy/2,4)[1:-1],.018,b,m,out,.004,32)
for s,L in((1,'L'),(-1,'R')):
    g_=lambda y,u,d,s=s:F(y,u,s,d)
    for y,u,a,b,m in((-4.45,.55,.42,.10,'PINTURA'),(-3.85,.40,.34,.09,'PLASTICO'),(-2.50,.47,.46,.09,'PINTURA'),(-.45,.70,.46,.10,'PLASTICO'),(.95,.62,.60,.11,'PINTURA'),(1.55,.42,.36,.10,'PLASTICO'),(2.55,.60,.50,.14,'PINTURA'),(-.40,.22,.55,.10,'PINTURA'),(1.10,.20,.62,.10,'PINTURA')): registro('Registro '+L,g_,y,u,a,b,(s,0,0),m)
    lathe('Tobera RCS '+L,[(.055,-.01),(.055,.012),(.042,.016),(.03,-.03),(0,-.03)],F(-4.62,.50,s),(s,0,0),'chasis','METAL',14,'car');lathe('Tobera RCS '+L,[(.055,-.01),(.055,.012),(.042,.016),(.03,-.03),(0,-.03)],F(-4.62,.86,s),F(-4.62,.86,s,.1)-F(-4.62,.86,s),'chasis','METAL',14,'car')
    lathe('Tubo pitot '+L,[(.022,-.05),(.020,.0),(.012,.10),(.010,.55),(0,.56)],F(-5.02,.44,s),(s*.10,-1,0),'chasis','CROMO',10,'car')
# espina dorsal con aerofrenos
def E_(y,a,d=0): z=zt(y)+(.115+d)*ss(-1.25,-.75,y)*ss(3.35,2.2,y);h=.27-.05*ss(1,3.3,y);k=abs(a);return V((a*h*(1+.35*max(0,k-.8)*5*.4),y,zt(y)-.02+(z-zt(y)+.02)*(1-max(0,(k-.62)/.38)**2.2)))
AFR=(.55,1.55)
for a,b in((-1.25,AFR[0]-.01),(AFR[1]+.01,3.3)): piel('Espina',[(a,-1),(b,-1),(b,1),(a,1)],lambda y,k:E_(y,k),ys(a,b),[-.95,-.88,-.8,-.7,-.62,-.3,0,.3,.62,.7,.8,.88,.95],.02,'chasis','PLASTICO',(0,0,1),.004)
piel('Fondo aerofreno',[(AFR[0]-.03,-1),(AFR[1]+.03,-1),(AFR[1]+.03,1),(AFR[0]-.03,1)],lambda y,k:E_(y,k)-V((0,0,.055)),ys(*AFR),[-.8,-.62,0,.62,.8],.01,'chasis','NEGRO',(0,0,1),0)
piel('Aerofreno',[(AFR[0],-1),(AFR[1],-1),(AFR[1],1),(AFR[0],1)],lambda y,k:E_(y,k),ys(*AFR),[-.95,-.88,-.8,-.7,-.62,-.3,0,.3,.62,.7,.8,.88,.95],.03,'freno','PINTURA',(0,0,1),.004)
tube('Gato aerofreno',[(0,AFR[0]+.12,zt(.67)+.01),(0,AFR[0]+.62,zt(1.17)+.045)],.022,'freno','CROMO',10,'car')
for y in(-.95,-.80,-.65,-.50,-.35,-.20): box('Rejilla dorsal',E_(y,0,.0)+V((0,0,.004)),(.30,.07,.022),'chasis','NEGRO',.004,M.Rotation(-.35,4,'X'),g='car')
tube('Antena',[(.10,2.30,2.24),(.10,2.42,2.86)],[.016,.006],'chasis','CHASIS',8,'car');tube('Antena',[(-.10,2.45,2.22),(-.10,2.53,2.62)],[.016,.006],'chasis','CHASIS',8,'car')
lathe('Luz de cola',[(.075,-.03),(.080,.03),(.055,.09),(0,.115)],(0,4.04,1.785),(0,1,0),'chasis','PILOTO',18,'car')
# ================= cabina
zc_=cur({YC0:2.055,-3.05:2.27,-2.7:2.46,-2.2:2.565,-1.8:2.565,YC1:2.445})
def C(y,a,d=0):
    A=F(y,US);fi=(1-a)*math.pi/2;e=2/2.7;return V(((A.x+d)*pw(math.cos(fi),e),y-d*1.2*ss(-3.0,-3.35,y),A.z+.012+(zc_(y)-A.z-.012+d)*max(0,math.sin(fi))**e))
aa=[-.97,-.92,-.85,-.75,-.62,-.48,-.32,-.16,0,.16,.32,.48,.62,.75,.85,.92,.97]
piel('Cupula',[(YC0+.02,-1),(YC1-.02,-1),(YC1-.02,1),(YC0+.02,1)],lambda y,a:C(y,a),ys(YC0,YC1,.13),aa,.010,'cabina','CRISTAL',(0,0,1),0,60)
def marco(P,uu=None): piel('Marco cabina',P,lambda y,a:C(y,a,.016),ys(YC0,YC1,.13),aa,.034,'cabina','PLASTICO',(0,0,1),.005,32)
for a,b in((YC0,YC0+.10),(-2.74,-2.66),(-2.04,-1.97),(YC1-.12,YC1-.004)): marco([(a,-1),(b,-1),(b,1),(a,1)])
for q in(-1,1): marco([(YC0+.09,q),(YC1-.11,q),(YC1-.11,q*.915),(YC0+.09,q*.915)])
for q in(-.36,.36): marco([(YC0+.09,q-.022),(-2.70,q-.022),(-2.70,q+.022),(YC0+.09,q+.022)])
nq=25;fr=[(a_:=-1+2*i/(nq-1),1-(1-US)*abs(a_)) for i in range(nq)]
grid('Cierre parabrisas',[[F(-3.43,u,1 if a_>=0 else -1,.004) for a_,u in fr],[F(-3.40,u,1 if a_>=0 else -1,.022) for a_,u in fr],[C(YC0+.012,a_,.022) for a_,u in fr],[C(YC0+.02,a_,-.03) for a_,u in fr]],.008,'chasis','PLASTICO',(0,-.6,1),0)
# interior
zs_=lambda y:F(y,US).z
grid('Banera',[[V((x*(F(y,.5).x-.10),y,z)) for x,z in((-1,2.0),(-1,1.60),(-.8,1.56),(.8,1.56),(1,1.60),(1,2.0))] for y in linsp(-3.30,-1.40,8)],.01,'chasis','INTERIOR',(0,0,1),0)
for y,n in((-1.40,'trasero'),): add('Mamparo '+n,[(-.62,y,1.56),(.62,y,1.56),(.56,y,2.16),(.30,y,2.40),(-.30,y,2.40),(-.56,y,2.16)],[(0,1,2,3,4,5)],'chasis','INTERIOR',0,g='car')
box('Asiento',(0,-1.98,1.74),(.50,.50,.14),'chasis','ASIENTO',.05,M.Rotation(.12,4,'X'),g='car');box('Respaldo',(0,-1.66,2.02),(.48,.13,.66),'chasis','ASIENTO',.05,M.Rotation(-.20,4,'X'),(.78,1),g='car');box('Cabezal',(0,-1.575,2.36),(.26,.12,.17),'chasis','ASIENTO',.04,g='car')
for s in(-1,1):
    box('Petalo',(s*.25,-1.98,1.82),(.05,.46,.16),'chasis','ASIENTO',.02,g='car');grid('Arnes',[[V((s*(.08+.03*t)+e,y,z)) for t,y,z in((0,-1.86,1.835),(.3,-1.775,1.93),(1,-1.705,2.24))] for e in(-.026,.026)],.007,'chasis','NARANJA',(0,-1,.3),0)
    box('Consola',(s*.44,-2.25,1.72),(.20,.95,.26),'chasis','INTERIOR',.02,g='car')
    for i in range(6): box('Mando',(s*.44+(.035 if i%2 else -.035),-2.55+i*.11,1.862),(.04,.05,.03),'chasis',('ROJO','CROMO','NARANJA')[i%3],.006,g='car')
box('Tablero',(0,-2.86,1.94),(.92,.20,.26),'chasis','INTERIOR',.04,M.Rotation(.25,4,'X'),g='car');box('Visera',(0,-2.88,2.075),(.86,.32,.035),'chasis','PLASTICO',.015,g='car')
for x,a in((-.27,.20),(0,.24),(.27,.20)): box('Pantalla',(x,-2.752,1.945),(a,.012,.155),'chasis','PANTALLA',.006,M.Rotation(.25,4,'X'),g='car')
tube('Palanca',[(0,-2.36,1.57),(0,-2.38,1.80),(0,-2.35,1.90)],[.016,.018,.024],'palanca','CHASIS',10,'car');lathe('Acelerador',[(.03,-.05),(.035,0),(.03,.05)],(.44,-2.12,1.90),(1,0,0),'chasis','CHASIS',12,'car')
# ================= gondolas de motor
XN,ZN=1.66,1.74
hw=cur({-1.75:.55,-1.2:.62,-.3:.67,1.2:.68,2.2:.64,3.05:.54});hh=cur({-1.75:.47,-1.2:.54,-.3:.60,1.2:.60,2.2:.54,3.05:.41})
def N(y,t,s=1,d=0):    # t en radianes: 0 = exterior (+x*s), pi/2 = arriba. Boca inclinada: el labio superior va delante
    e=2/3.8;x=(hw(y)+d)*pw(math.cos(t),e);z=(hh(y)+d)*pw(math.sin(t),e);k=1-ss(-1.75,-.2,y);return V((s*(XN+x),y-(.42*z/.5+.10*x)*k,ZN+z))
TT=[0,.10,.22,.36,.5,.64,.785,.93,1.07,1.21,1.35,1.47,math.pi/2];TT=TT+[math.pi-q for q in TT[-2::-1]]
PZ=(.36,2.12,.30)                              # pozo del tren principal
def tb(y,x):  # angulo inferior donde el semiancho vale |x|
    a,b=-math.pi/2,0
    for _ in range(40):
        m=(a+b)/2
        if N(y,m).x-XN<abs(x): a=m
        else: b=m
    return a if x>0 else -math.pi-a
for s,L in((1,'L'),(-1,'R')):
    f=lambda y,t,s=s:N(y,t,s);sup=TT;inf=[-q for q in TT]
    def gon(n,a,b,m='PINTURA',t=.03):
        piel(n+' sup '+L,[(a,0),(b,0),(b,math.pi),(a,math.pi)],f,ys(a,b),sup[1:-1],t,'chasis',m,(0,0,1),.006,30)
        P=[(a,-math.pi),(b,-math.pi),(b,0),(a,0)]
        if a<PZ[0]<b:    # hueco del tren
            q=[(y,tb(y,-PZ[2])) for y in linsp(PZ[0],PZ[1],9)];r_=[(y,tb(y,PZ[2])) for y in linsp(PZ[1],PZ[0],9)]
            piel(n+' inf '+L,[(a,-math.pi),(b,-math.pi),(b,-math.pi/2),(PZ[1],-math.pi/2)]+q[::-1]+[(PZ[0],-math.pi/2),(a,-math.pi/2)],f,ys(a,b),inf,t,'chasis',m,(0,0,-1),.006,30)
            piel(n+' inf '+L,[(a,-math.pi/2),(PZ[0],-math.pi/2)]+r_[::-1]+[(PZ[1],-math.pi/2),(b,-math.pi/2),(b,0),(a,0)],f,ys(a,b),inf,t,'chasis',m,(0,0,-1),.006,30)
        else: piel(n+' inf '+L,P,f,ys(a,b),inf[1:-1],t,'chasis',m,(0,0,-1),.006,30)
    gon('Labio toma',-1.75,-1.52,'PLASTICO',.05);gon('Gondola',-1.51,.28);gon('Gondola central',.29,2.16);gon('Gondola trasera',2.17,3.05)
    for k,e in((1,'e'),(-1,'i')):   # compuertas
        q=[(y,tb(y,k*(PZ[2]-.008))) for y in linsp(PZ[0]+.008,PZ[1]-.008,9)];piel('Compuerta '+L+e,[(PZ[0]+.008,-math.pi/2)]+q+[(PZ[1]-.008,-math.pi/2)],f,ys(*PZ[:2]),[-1.7,-1.45],.022,'comp_'+L+e,'PINTURA',(0,0,-1),.004)
    # conducto, ventilador y cono
    ro=[t for t in linsp(-math.pi,math.pi,49)]
    def D_(y): k=ss(-1.4,-.35,y);return [N(y,t,s,-.052).lerp(V((s*(XN+.44*math.cos(t)),y,ZN+.44*math.sin(t))),k) for t in ro]
    for a,b in((0,25),(24,49)): grid('Conducto '+L,[D_(y)[a:b] for y in linsp(-1.73,-.05,12)],.006,'chasis','NEGRO',(0,0,1 if a==0 else -1),0)
    c=V((s*XN,-.12,ZN));lathe('Disco ventilador',[(.44,.05),(0,.05)],c,(0,1,0),'chasis','NEGRO',28,'car');lathe('Cono ventilador',[(0,-.34),(.05,-.30),(.10,-.20),(.14,-.06),(.145,.05)],c,(0,1,0),'chasis','METAL',20,'car')
    for i in range(18):
        T=M.Rotation(2*math.pi*i/18,4,'Y');add('Alabe',[c+T@V(p) for p in((-.012,-.10,.13),(.030,.03,.13),(.075,.03,.43),(-.055,-.05,.43),(-.004,-.10,.13),(.038,.03,.13),(.083,.03,.43),(-.047,-.05,.43))],[(0,1,2,3),(4,7,6,5),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0)],'chasis','METAL',0,20,g='car')
    g_=lambda y,t,d,s=s:N(y,t,s,d)
    for y,t,a,b,m,o in((-.75,.34,.52,.34,'PLASTICO',(s,0,.3)),(.05,1.15,.40,.34,'PINTURA',(0,0,1)),(.95,1.75,.66,.36,'PINTURA',(0,0,1)),(1.75,1.30,.40,.40,'PLASTICO',(0,0,1)),(2.6,.05,.44,.40,'PINTURA',(s,0,0)),(.55,.0,.40,.36,'PINTURA',(s,0,0)),(-.6,-1.3,.60,.5,'PINTURA',(0,0,-1)),(2.6,-1.5,.44,.5,'PLASTICO',(0,0,-1))): registro('Registro motor '+L,g_,y,t,a,b,o,m)
    for i in range(7): grid('Salida aire '+L,[[N(2.32+i*.075+dy,t,s,d) for t in linsp(1.12,2.02,9)] for dy,d in((0,-.012),(.03,.026),(.055,.024),(.06,-.012))],.006,'chasis','PLASTICO',(0,0,1),0)
    # cintura mecanica y tobera rectangular
    def anillo(y,a,b,n=4,k=33): return [V((s*(XN+a*pw(math.cos(t),2/n)),y,ZN+b*pw(math.sin(t),2/n))) for t in linsp(0,2*math.pi,k)]
    for i,(y,a,b,m) in enumerate(((3.02,.47,.33,'CHASIS2'),(3.10,.47,.33,'CHASIS2'),(3.12,.50,.36,'METAL'),(3.17,.50,.36,'METAL'),(3.19,.45,.32,'CHASIS2'),(3.27,.45,.32,'CHASIS2'),(3.29,.51,.37,'METAL'),(3.34,.51,.37,'METAL'))[::2]):
        q=((3.02,3.13),(3.12,3.18),(3.17,3.30),(3.29,3.36))[i]
        for a0,a1,o in((0,17,1),(16,33,-1)): grid('Cintura '+L,[anillo(q[0]-.0,a-.03,b-.03)[a0:a1],anillo(q[0],a,b)[a0:a1],anillo(q[1],a,b)[a0:a1],anillo(q[1],a-.03,b-.03)[a0:a1]],.01,'chasis',m,(0,0,o),0)
    for i in range(10): t=2*math.pi*(i+.5)/10;p=V((s*(XN+.50*pw(math.cos(t),.5)),0,ZN+.36*pw(math.sin(t),.5)));tube('Conducto motor '+L,[p+V((0,2.98,0)),p*1+V((0,3.10,0))+(p-c)*.0+V((0,0,.0)),p+V((0,3.40,0))],.016 if i%2 else .024,'chasis','CROMO' if i%3 else 'NARANJA',8,'car')
    for a0,a1,o in((0,17,1),(16,33,-1)): grid('Bastidor tobera '+L,[anillo(3.35,.44,.31)[a0:a1],anillo(3.36,.535,.395,6)[a0:a1],anillo(3.62,.555,.405,7)[a0:a1],anillo(3.66,.54,.39,7)[a0:a1],anillo(3.66,.49,.335,7)[a0:a1],anillo(3.40,.44,.30,6)[a0:a1]],.012,'chasis','CHASIS',(0,0,o),0)
    add('Camara '+L,[p for p in anillo(3.46,.45,.31,6)[:-1]],[tuple(range(32))],'chasis','MOTOR',0,g='car')
    for i in range(-3,4): box('Lama camara '+L,(s*XN+i*.115,3.50,ZN),(.018,.05,.58),'chasis','METAL',0,g='car')
    for q in(-1,1):
        for i in range(5):
            x=s*XN+(-.40+i*.20);add('Petalo '+L,[V((x+a,y,ZN+q*z)) for a in(-.093,.093) for y,z in((3.64,.375),(3.95,.385),(4.42,.265),(4.42,.240),(3.95,.335),(3.64,.325))],[(0,1,2,3,4,5),(11,10,9,8,7,6)]+[(j,j+6,(j+1)%6+6,(j+1)%6) for j in range(6)],'tobera_'+L,'METAL' if i%2 else 'LLANTA',.004,30)
        add('Lateral tobera '+L,[V((s*XN+q*x,y,ZN+z)) for x in(.505,.530) for y,z in((3.64,.36),(4.02,.36),(4.34,.22),(4.34,-.22),(4.02,-.36),(3.64,-.36))],[(0,1,2,3,4,5),(11,10,9,8,7,6)]+[(j,j+6,(j+1)%6+6,(j+1)%6) for j in range(6)],'tobera_'+L,'CHASIS',.005,30)
        tube('Actuador tobera '+L,[(s*XN+q*.30,3.50,ZN+.43),(s*XN+q*.30,3.98,ZN+.42)],.022,'tobera_'+L,'CROMO',10,'car');box('Anclaje',(s*XN+q*.30,3.98,ZN+.40),(.07,.09,.06),'tobera_'+L,'CHASIS',.01,g='car')
    # union con el fuselaje
    for y,l in((-.35,.9),(1.55,.8)): box('Union '+L,(s*.90,y+l/2-.2,ZN+.02),(.40,l,.30),'chasis','CHASIS',.05,g='car')
# ================= alas en flecha invertida, con quiebro de gaviota
xa=[1.9,3.5,5.55];LE=cur({1.9:-.30,3.5:-1.25,5.55:-2.55});TE=cur({1.9:2.35,3.5:1.05,5.55:-1.25});ZA=cur({1.9:1.80,2.6:1.93,3.5:2.12,4.4:2.06,5.55:1.82});EA=cur({1.9:.125,3.5:.095,5.55:.080})
def perf(c): return 5*(.2969*math.sqrt(c)-.1260*c-.3516*c*c+.2843*c**3-.1015*c**4)+.012*c
def ala(n,s,x0,x1,c0,c1,bone,m,nx=9,nc=14,puntas=1,d=0,LE=LE,TE=TE,ZA=ZA,EA=EA,T=None):
    v=[];cc=[c0+(c1-c0)*(1-math.cos(math.pi*i/(nc-1)))/2 for i in range(nc)] if c0==0 else linsp(c0,c1,nc);k=2*nc
    for x in linsp(x0,x1,nx):
        l=TE(x)-LE(x)
        for up,cs in((1,cc),(-1,cc[::-1])):
            for c in cs: v.append(V((x,LE(x)+l*c,ZA(x)+up*(l*EA(x)*perf(c)*(1 if up>0 else .72)+d))))
    if T: v=[T(p) for p in v]
    v=[V((s*p.x,p.y,p.z)) for p in v];fa=[(i*k+j,i*k+(j+1)%k,(i+1)*k+(j+1)%k,(i+1)*k+j) for i in range(nx-1) for j in range(k)]+[tuple(range(k)),tuple(range((nx-1)*k,nx*k))]
    return add(n,v,fa,bone,m,0,34,g='car')
def sa(x,c,up,d,s): l=TE(x)-LE(x);return V((s*x,LE(x)+l*c,ZA(x)+up*(l*EA(x)*perf(c)*(1 if up>0 else .72)+d)))
HX=(2.55,5.20);HC=.745
for s,L in((1,'L'),(-1,'R')):
    ala('Borde ataque '+L,s,1.9,5.50,0,.105,'chasis','PLASTICO',11,8);ala('Ala '+L,s,1.9,5.50,.110,.735,'chasis','PINTURA',15,15)
    ala('Raiz ala '+L,s,1.9,HX[0]-.012,.735,1.,'chasis','PINTURA',4,7);ala('Punta ala '+L,s,HX[1]+.012,5.50,.735,1.,'chasis','PINTURA',3,7);ala('Aleron '+L,s,HX[0],HX[1],HC,1.,'aleron_'+L,'PINTURA',10,8)
    for x in(2.95,3.85,4.75): p=sa(x,.70,-1,.03,s);lathe('Carena aleron '+L,[(0,-.34),(.03,-.28),(.05,-.12),(.052,.08),(.03,.26),(0,.32)],p,(0,1,.05),'chasis','PINTURA',12,'car')
    for x,c,a,b,u,m in((2.55,.42,.52,.20,1,'PINTURA'),(3.15,.52,.40,.16,1,'PLASTICO'),(4.05,.40,.52,.20,1,'PINTURA'),(4.80,.45,.34,.20,1,'PINTURA'),(3.0,.40,.60,.22,-1,'PINTURA'),(4.3,.42,.60,.22,-1,'PLASTICO')): registro('Registro ala '+L,lambda xx,cc,d,u=u,s=s:sa(xx,cc,u,d,s),x,c,a,b,(0,0,u),m)
    grid('Refuerzo raiz '+L,[[sa(x,c,1,.012+.03*(1 if 0<i<3 else -1),s) for c in linsp(.06,.98,16)] for i,x in enumerate((2.30,2.325,2.42,2.445))],.008,'chasis','PLASTICO',(0,0,1),0)
    # carril y misil bajo el ala
    p=sa(3.45,.40,-1,0,s);box('Soporte arma '+L,p+V((0,0,-.10)),(.07,1.0,.24),'chasis','CHASIS',.02,g='car');q=p+V((0,-.1,-.30));lathe('Contenedor '+L,[(0,-1.02),(.06,-1.01),(.12,-.93),(.155,-.75),(.16,-.70),(.16,.80),(.15,.84),(.13,.95),(.09,.96),(.08,.90),(0,.90)],q,(0,1,0),'chasis','CHASIS2',24,'car')
    for y in(-.62,-.05,.62): lathe('Zuncho '+L,[(.158,-.03),(.170,-.025),(.170,.025),(.158,.03)],q+V((0,y,0)),(0,1,0),'chasis','NARANJA' if y<0 and y>-.1 else 'CHASIS',24,'car')
    # gondola de punta con luz y aleta
    p=V((s*5.60,-1.75,ZA(5.55)));lathe('Barquilla '+L,[(0,-1.30),(.05,-1.27),(.10,-1.12),(.145,-.80),(.150,-.75),(.158,-.74),(.165,.55),(.155,.62),(.13,.95),(.09,1.05),(0,1.06)],p,(0,1,0),'chasis','PINTURA',24,'car')
    lathe('Luz punta '+L,[(.147,-.86),(.170,-.82),(.170,-.76),(.150,-.74)],p,(0,1,0),'chasis','PILOTO' if s>0 else 'VERDE',24,'car');lathe('Aro barquilla '+L,[(.160,.46),(.176,.48),(.176,.56),(.160,.58)],p,(0,1,0),'chasis','PLASTICO',24,'car')
    for q in(-1,1):
        P_=[(-.15,.10),(.55,.10),(.95,.55 if q<0 else .42),(.60,.55 if q<0 else .42)];add('Aleta punta '+L,[p+V((s*(e+.10*z),y,q*z)) for e in(-.014,.014) for y,z in P_],[(0,1,2,3),(7,6,5,4)]+[(j,j+4,(j+1)%4+4,(j+1)%4) for j in range(4)],'chasis','PINTURA' if q>0 else 'PLASTICO',.006,g='car')
# ================= derivas inclinadas
LF=cur({0:1.35,1.65:2.72});TF=cur({0:3.10,1.65:3.72});ZF=lambda x:0.;EF=cur({0:.075,1.65:.06});CAN=math.radians(24)
def td(s=1):
    def T(p): h,y,z=p;return V((XN+.20+h*math.sin(CAN)+z*math.cos(CAN),y,ZN+.50+h*math.cos(CAN)-z*math.sin(CAN)))
    return T
for s,L in((1,'L'),(-1,'R')):
    a=dict(LE=LF,TE=TF,ZA=ZF,EA=EF,T=td())
    ala('Deriva '+L,s,0,1.65,.10,.70,'chasis','PINTURA',9,12,**a);ala('Borde deriva '+L,s,0,1.65,0,.095,'chasis','PLASTICO',9,7,**a);ala('Base deriva '+L,s,0,.24,.70,1,'chasis','PINTURA',3,6,**a);ala('Timon '+L,s,.255,1.55,.715,1,'timon_'+L,'PINTURA',7,7,**a);ala('Remate deriva '+L,s,1.56,1.65,.70,1,'chasis','PINTURA',2,6,**a)
    T=td();lathe('Faro deriva '+L,[(.032,-.10),(.045,0),(.045,.30),(.03,.42),(0,.44)],(lambda p:V((s*p.x,p.y,p.z)))(T((1.68,3.0,0))),(0,1,0),'chasis','PILOTO',14,'car')
    grid('Zapata deriva '+L,[[(lambda p:V((s*p.x,p.y,p.z)))(T((h,y,z*(1-abs((y-2.25)/1.02)**4*.8)))) for y in linsp(1.25,3.22,12)] for h,z in((-.10,.20),(.02,.11),(.09,.075))],.012,'chasis','PLASTICO',(s,0,0),0);grid('Zapata deriva '+L,[[(lambda p:V((s*p.x,p.y,p.z)))(T((h,y,-z*(1-abs((y-2.25)/1.02)**4*.8)))) for y in linsp(1.25,3.22,12)] for h,z in((-.02,.20),(.04,.11),(.09,.075))],.012,'chasis','PLASTICO',(-s,0,0),0)
    # aleta ventral
    P_=[(1.95,1.32),(2.95,1.42),(3.05,.92),(2.62,.92)];add('Aleta ventral '+L,[V((s*(XN+.30+e+(1.32-z)*.35),y,z)) for e in(-.02,.02) for y,z in P_],[(0,1,2,3),(7,6,5,4)]+[(j,j+4,(j+1)%4+4,(j+1)%4) for j in range(4)],'chasis','PLASTICO',.008,g='car')
# ================= torreta bajo el morro
ct=V((0,-4.20,1.22));lathe('Corona torreta',[(.25,.05),(.25,-.02),(.23,-.045),(.20,-.05)],ct,(0,0,1),'chasis','PLASTICO',28,'car')
lathe('Torreta',[(.20,.02),(.20,-.05),(.185,-.12),(.13,-.185),(0,-.205)],ct,(0,0,1),'torreta','CHASIS',28);co=ct+V((0,-.02,-.10))
box('Cuna canon',co,(.17,.24,.13),'canon','PLASTICO',.03)
for x in(-.045,.045):
    lathe('Canon',[(.030,-.05),(.030,.18),(.022,.20),(.022,.72),(.029,.73),(.029,.86),(.016,.86),(.016,.80),(0,.80)],co+V((x,0,0)),(0,-1,0),'canon','METAL',14)
lathe('Visor torreta',[(.045,-.03),(.050,.02),(.040,.035),(0,.030)],co+V((.12,-.08,.0)),(0,-1,0),'canon','CROMO',14);lathe('Lente visor',[(.036,.036),(0,.040)],co+V((.12,-.08,.0)),(0,-1,0),'canon','PANTALLA',14)
piel('Sensor morro',recuadro(-5.18,-4.96,-.42,.42,(.05,.12)),lambda y,k:F(y,1-.16*abs(k)-.02,1 if k>=0 else -1,.012),linsp(-5.1,-5.0,3),[-.3,-.15,0,.15,.3],.016,'chasis','PANTALLA',(0,0,1),.004)
# ================= tren
def tren(n,x,y,zp,zr_,r_,an,bone,doble=0):
    p=V((x,y,zp));c=V((x,y,zr_));lathe('Pivote '+n,[(.05,-.13),(.055,-.12),(.055,.12),(.05,.13)],p,(1,0,0),bone,'CHASIS',16)
    tube('Pata '+n,[p,p.lerp(c,.60)],.058,bone,'CHASIS2',14);tube('Vastago '+n,[p.lerp(c,.55),c+V((0,0,.02))],.036,bone,'CROMO',14);lathe('Collar '+n,[(.056,-.03),(.072,-.025),(.072,.025),(.056,.03)],p.lerp(c,.58),(0,0,1),bone,'METAL',18)
    for q in(-1,1):   # tijera
        m=p.lerp(c,.76)+V((0,.13,0));tube('Tijera '+n,[p.lerp(c,.58)+V((q*.03,.05,0)),m+V((q*.03,0,0))],.013,bone,'CHASIS',8);tube('Tijera '+n,[m+V((q*.03,0,0)),p.lerp(c,.95)+V((q*.03,.03,0))],.013,bone,'CHASIS',8)
    tube('Latiguillo '+n,[p.lerp(c,.08)+V((.065,-.03,0)),p.lerp(c,.4)+V((.085,-.04,0)),p.lerp(c,.75)+V((.06,-.05,0)),p.lerp(c,.96)+V((.03,-.03,0))],.009,bone,'NEGRO',8)
    box('Faro tren '+n,p.lerp(c,.34)+V((0,-.075,0)),(.10,.05,.10),bone,'CHASIS',.015);lathe('Luz tren '+n,[(.038,.0),(.03,.012),(0,.016)],p.lerp(c,.34)+V((0,-.100,0)),(0,-1,0),bone,'FARO',14)
    lathe('Eje '+n,[(.03,-an/2-.05),(.03,an/2+.05)],c,(1,0,0),'eje_'+n,'CROMO',12);W=an/2
    lathe('Neumatico '+n,[(r_*.60,-W+.01),(r_*.70,-W),(r_*.90,-W+.004),(r_*.97,-W+.022),(r_,-W+.045)]+sum([[(r_,k-.006),(r_-.010,k-.004),(r_-.010,k+.004),(r_,k+.006)] for k in(-W*.35,0,W*.35)],[])+[(r_,W-.045),(r_*.97,W-.022),(r_*.90,W-.004),(r_*.70,W),(r_*.60,W-.01)],c,(1,0,0),'eje_'+n,'GOMA',32)
    for q in(-1,1): lathe('Llanta '+n,[(r_*.61,q*(W-.012)),(r_*.55,q*(W-.004)),(r_*.50,q*(W-.04)),(r_*.30,q*(W-.045)),(r_*.26,q*(W-.01)),(0,q*(W-.008))],c,(1,0,0),'eje_'+n,'LLANTA',28)
    for i in range(6): t=2*math.pi*i/6;lathe('Tuerca '+n,[(.012,0),(.012,.012),(0,.013)],c+V((W-.044,r_*.40*math.cos(t),r_*.40*math.sin(t))),(1,0,0),'eje_'+n,'CROMO',6)
PF=(0,-3.09,1.32);PM=(XN,.54,1.52)
tren('F',*PF,.22,.22,.17,'tren_F')
for s,L in((1,'L'),(-1,'R')): tren(L,s*PM[0],PM[1],PM[2],.30,.30,.24,'tren_'+L)
def pozo(n,x0,x1,y0,y1,z0,z1): v=[(x,y,z) for z in(z0,z1) for x,y in((x0,y0),(x1,y0),(x1,y1),(x0,y1))];thick('Pozo '+n,[V(p) for p in v],[(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],.008,'chasis','INTERIOR',0,30,(0,0,1))
pozo('F',-.205,.205,BF[0]+.005,BF[1]-.005,zq(-2.5)+.05,1.545)
for s in(1,-1): a,b=sorted((s*(XN-.295),s*(XN+.295)));pozo('M',a,b,PZ[0]+.005,PZ[1]-.005,ZN-.55,1.86)
tot={}
for o in OBJ: tot[o['g']]=tot.get(o['g'],0)+sum(len(p.vertices)-2 for p in o.data.polygons)
print('PARTES',len(OBJ),'TRIS',tot,'total',sum(tot.values()))
# ================= datos para bake.py
LIV=dict(prefijo='vencejo_',z0=.6,z1=3.9,tz0=.6,tz1=3.9,tw=12.6,y_tras=99,frente=None,ly=12.6,lx=12.6,esc=.42,xmax=4.6)
SUCIO=.34;ZS=(1.55,1.0,1.9,1.1)
COLOR={'PINTURA':(.56,.53,.45),'NARANJA':(.70,.27,.02),'CHASIS2':(.40,.38,.33),'INTERIOR':(.05,.052,.055),'ASIENTO':(.07,.045,.03),'LLANTA':(.13,.12,.115),'MOTOR':(.35,.80,1.),'VERDE':(.05,.75,.25),'PLASTICO':(.040,.043,.050),'PANTALLA':(.10,.75,.62)}
RUEDAS=[];AN={};PADRE={}
def ESQUELETO():
    B=[('CTRL',(0,0,0),(0,1.2,0),None,0),('chasis',(0,0,1.7),(0,.8,1.7),'CTRL',1),('cabina',(0,YC1,2.36),None,'chasis',1),('freno',(0,AFR[0],zt(AFR[0])+.09),None,'chasis',1),('palanca',(0,-2.36,1.57),None,'chasis',1),
       ('torreta',tuple(ct),tuple(ct+V((0,0,.25))),'chasis',1),('canon',tuple(co),None,'torreta',1),('tren_F',PF,None,'chasis',1),('eje_F',(0,PF[1],.22),None,'tren_F',1)]
    for s,L in((1,'L'),(-1,'R')):
        a,b=[sa(x,HC,1,0,s).lerp(sa(x,HC,-1,0,s),.5) for x in HX];B.append(('aleron_'+L,tuple(a),tuple(b),'chasis',1))
        T=td();q=[(lambda p:V((s*p.x,p.y,p.z)))(T((h,LF(h)+(TF(h)-LF(h))*.715,0))) for h in(.255,1.55)];B.append(('timon_'+L,tuple(q[0]),tuple(q[1]),'chasis',1))
        B+=[('tobera_'+L,(s*XN,3.66,ZN),None,'chasis',1),('tren_'+L,(s*PM[0],PM[1],PM[2]),None,'chasis',1),('eje_'+L,(s*PM[0],PM[1],.30),None,'tren_'+L,1),('comp_F'+L,(s*BF[2],BF[0],F(BF[0],ux(BF[0],BF[2])).z),tuple(V((s*BF[2],BF[0]+.4,F(BF[0]+.4,ux(BF[0]+.4,BF[2])).z))),'chasis',1)]
        for k,e in((1,'e'),(-1,'i')): B.append(('comp_'+L+e,tuple(N(PZ[0],tb(PZ[0],k*PZ[2]),s)),tuple(N(PZ[1],tb(PZ[1],k*PZ[2]),s)),'chasis',1))
    return B
PROPS=[('tren',0,1,'0 dentro, 1 fuera'),('cabina',0,1,''),('freno',0,1,'aerofreno'),('alabeo',-1,1,'alerones'),('cabeceo',-1,1,'toberas y alerones'),('guinada',-1,1,'timones'),('torreta_giro',-1,1,''),('torreta_alza',0,1,'cañones hacia abajo'),('giro_ruedas',-1000,1000,'vueltas')]
pata='(1-min(1,max(0,(v-.30)/.70)))*1.5708';tapa='min(1,v*2.6)*1.55'
DRIVERS=[('tren_'+x,'rotation_euler',0,'tren',pata) for x in 'FLR']+[('comp_FL','rotation_euler',1,'tren','-'+tapa),('comp_FR','rotation_euler',1,'tren',tapa),('comp_Le','rotation_euler',1,'tren','-'+tapa),('comp_Li','rotation_euler',1,'tren',tapa),('comp_Re','rotation_euler',1,'tren',tapa),('comp_Ri','rotation_euler',1,'tren','-'+tapa),
 ('cabina','rotation_euler',0,'cabina','-v*0.85'),('freno','rotation_euler',0,'freno','v*0.95'),('timon_L','rotation_euler',1,'guinada','v*0.4'),('timon_R','rotation_euler',1,'guinada','v*0.4'),('tobera_L','rotation_euler',0,'cabeceo','v*0.35'),('tobera_R','rotation_euler',0,'cabeceo','v*0.35'),
 ('torreta','rotation_euler',1,'torreta_giro','v*1.6'),('canon','rotation_euler',0,'torreta_alza','v*0.7'),('aleron_L','rotation_euler',1,'alabeo','v*0.4'),('aleron_R','rotation_euler',1,'alabeo','v*0.4'),('palanca','rotation_euler',1,'alabeo','-v*0.25')]+[('eje_'+x,'rotation_euler',0,'giro_ruedas','v*6.28319') for x in 'FLR']
LIMITES=[]

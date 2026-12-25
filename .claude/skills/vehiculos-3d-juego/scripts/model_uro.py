"""Uro R, muscle de carreras de carroceria ancha. Frente -Y, izquierda +X, suelo z=0."""
import sys;sys.path.insert(0,__import__("os").getcwd())
import taller
from taller import *
from scipy.interpolate import PchipInterpolator as PC
NOMBRE='Uro';AF,AR,R,TR=-1.44,1.40,.335,.865;TWF,TWR=.33,.33;DX=TR-.785
cur=lambda d:(lambda q:lambda x:float(q(x)))(PC(sorted(d),[d[k] for k in sorted(d)]))
def warp(p):
    x,y,z=p;a=min(1.1,abs(x)/.82);return V((x,y+.150*a**2.5*ss(-1.72,-2.22,y)-.075*a**2.5*ss(1.85,2.25,y),z))
taller.warp=warp;taller.cuts=lambda b,m,w:None
# ---- superficies maestras
zb=cur({-2.3:.735,-1.9:.782,-1.44:.822,-.62:.856,.2:.862,.7:.880,1.0:.922,1.40:.958,1.66:.955,2.0:.950,2.3:.958})
w=cur({-2.3:.812,-1.9:.856,-1.44:.880,-.6:.862,.1:.842,.7:.862,1.40:.905,1.9:.880,2.3:.820})
xt=lambda y:w(y)-.085
zr=cur({-.2:1.172,-.07:1.198,.1:1.217,.3:1.222,.55:1.210,.8:1.178,1.2:1.094,1.5:1.030,1.66:.998,2.0:.993,2.3:1.001})
RA=.378
def S(y,h,s=1):      # costado: h=0 abajo (z .20), h=1 cintura
    z=.20+h*(zb(y)-.20);W=w(y);x=W-.075*max(0,(.55-h)/.55)**2-.012*math.exp(-((h-.40)/.11)**2)
    if h>.60: t=(h-.60)/.40;x=xt(y)+(W-xt(y))*max(0,1-t**2.6)**(1/2.6)
    for ya,A in((AF,.012),(AR,.016)):
        k=max(0,min(1,1-(math.hypot(y-ya,z-R)-RA)/.20));x+=A*k*k*(3-2*k)*(1-max(0,h)**6)
    return V((s*x,y,z))
hz=lambda y,z:(z-.20)/(zb(y)-.20)
xe=lambda y:xt(y)-.50*max(0,zr(y)-.043-zb(y))
G=lambda y,z,s=1:V((s*(xt(y)-.50*(z-zb(y))+.018*math.sin(math.pi*min(1,max(0,(z-zb(y))/.32)))),y,z))     # pared del habitaculo
FB=lambda a,y:V((a*xe(y),y,zr(y)-.043*abs(a)**3))                                     # techo, luneta y maletero
def CAP(a,y): return V((a*xt(y),y,zb(y)+.034*(1-a**4)+.020*ss(.50,.36,abs(a))*ss(-2.2,-1.7,y)+.012*ss(.16,.08,abs(a))*ss(-2.2,-1.5,y)))
yh=lambda a:-.07-.055*(1-a*a);yw=lambda a:-.60-.105*(1-a*a)
def WS(a,t): B=V((a*xt(-.6),yw(a),zb(-.6)+.028*(1-a**4)));T=FB(a,yh(a));return B.lerp(T,t)+V((0,-.016,.012))*4*t*(1-t)*(1-a*a)
hs=[.08,.16,.24,.32,.40,.48,.55,.60,.66,.72,.78,.83,.87,.905,.935,.96,.98,.993]
def aletin(s,ya,L):   # carroceria ancha: pieza propia con seccion de 9 puntos, plano exterior y vuelta hacia dentro
    X=TR+(.02 if ya>0 else 0)+TWR/2+.012;Q=[];n=46;P=[]
    for i in range(n+1):
        t=math.radians(-17+214*i/n);cola=1-.30*ss(150,197,math.degrees(t))*(1 if ya<0 else .6)-.16*ss(22,-17,math.degrees(t))
        def B(d): y,z=ya-(RA+d)*math.cos(t),R+(RA+d)*math.sin(t);return y,z,S(y,max(0,min(.97,hz(y,z))),1).x
        fila=[]
        for d,k in((.122,-.02),(.112,.05),(.092,.42),(.066,.74),(.040,.93),(.018,1.),(.002,1.),(-.007,.985),(-.007,.90)):
            y,z,x=B(d);fila.append(V((s*(x+.004+(X-x)*cola*k),y,z)))
        y,z,x=B(-.007);fila.append(V((s*(x-.02),y,z)));Q.append(fila)
        if i%4==2 and 2<i<n-1: P.append((Q[-1][1],Q[-1][0],Q[-1][2]))
    grid('Aletin '+L,Q,.004,'chasis','PLASTICO',(s,0,.2),0)
    for p,a_,b_ in P: q=p.lerp(b_,.30);nn=V((s,0,0))*1.0+(p-V((p.x,ya,R))).normalized()*.55;lathe('Remache',[(.0085,-.004),(.0085,.002),(.005,.0055),(0,.006)],q,nn,'chasis','CROMO',5,'car')
for s,L in((1,'L'),(-1,'R')):
    f=lambda y,h,s=s:S(y,h,s);o=(s,0,.1);arco=lambda ya:[(ya-RA*math.cos(t),R+RA*math.sin(t)) for t in [math.radians(-20.5+221*i/30) for i in range(31)]]
    P=lambda pts:[(y,hz(y,z)) for y,z in pts];cint=lambda a,b,n:[(y,1.) for y in linsp(a,b,n)]
    ysd=lambda a,b:[a+.07*i for i in range(1,int((b-a)/.07)+1) if a+.07*i<b-.02]
    piel('Aleta delantera '+L,P([(-2.20,.20)]+arco(AF)+[(-.605,.20)])+cint(-.605,-2.20,20),f,ysd(-2.2,-.605),hs,.016,'chasis','PINTURA',o,.004)
    piel('Puerta '+L,P([(-.595,.245),(.655,.245)])+cint(.655,-.595,18),f,ysd(-.595,.655),hs,.03,'puerta_'+L,'PINTURA',o,.005)
    piel('Costado trasero '+L,P([(.665,.20)]+arco(AR)+[(2.20,.20)])+cint(2.20,.665,24),f,ysd(.665,2.2),hs,.016,'chasis','PINTURA',o,.004)
    piel('Talonera '+L,P([(-.93,.20),(.93,.20),(.93,.238),(-.93,.238)]),lambda y,h,s=s:S(y,h,s)+V((s*.012,0,0)),ysd(-.93,.93),[],.04,'chasis','PLASTICO',o,.008)
    # labio de paso de rueda y forro
    for ya in(AF,AR):
        ang=[math.radians(-20+220*i/36) for i in range(37)];aletin(s,ya,L)
        grid('Forro rueda '+L,[[V((x,ya-(RA+.004)*math.cos(t),R+(RA+.004)*math.sin(t))) for x in(s*.83,s*.44)] for t in ang],.006,'chasis','NEGRO',(0,0,1),0)
        lathe('Tapa forro',[(RA+.004,0),(.17,0)],(s*.44,ya,R),(s,0,0),'chasis','NEGRO',28,'car')
    # habitaculo: pared con hueco de ventana en una sola pieza
    c=(.32,1.02);N_=72
    def corte(P_):   # muestrea el contorno por angulo
        o_=[]
        for t in ANG:
            d=(math.cos(t),math.sin(t));best=None
            for (x0,y0),(x1,y1) in zip(P_,P_[1:]+P_[:1]):
                ex,ey=x1-x0,y1-y0;D=d[0]*ey-d[1]*ex
                if abs(D)<1e-12: continue
                a=((x0-c[0])*ey-(y0-c[1])*ex)/D;b=((x0-c[0])*d[1]-(y0-c[1])*d[0])/D
                if a>0 and -1e-9<=b<=1+1e-9 and(best is None or a<best): best=a
            o_.append((c[0]+d[0]*best,c[1]+d[1]*best))
        return o_
    ze=lambda y:zr(y)-.043
    EX_=[(y,zb(y)+.002) for y in linsp(-.60,1.62,30)]+[(y,ze(y)) for y in linsp(1.60,-.07,36)]
    IN_=[(y,zb(y)+.022) for y in linsp(-.50,.98,24)]+[(1.03,zb(1.03)+.035),(1.045,zb(1.03)+.055)]+[(y,ze(y)-.036-.03*ss(.7,1.0,y)) for y in linsp(.985,-.045,24)]
    ANG=sorted(set([round(2*math.pi*i/N_-math.pi,3) for i in range(N_)]+[round(math.atan2(p[1]-c[1],p[0]-c[0]),3) for p in EX_ if p[0]>1.1 or p[0]<-.55 or abs(p[0]+.07)<.01]));ANG=[a for i,a in enumerate(ANG) if i==0 or a-ANG[i-1]>.004]
    A,B=corte(EX_),corte(IN_);mx=lambda t,e:[G(a[0]*(1-t)+b[0]*t,a[1]*(1-t)+b[1]*t,s)+V((s*e,0,0)) for a,b in zip(A,B)]
    vueltas('Pared cabina '+L,[mx(0,0),mx(.3,.002),mx(.65,.002),mx(.93,.001),mx(1,-.012)],.022,'chasis','PINTURA',(s,0,0),0)
    # la cintura de la ventana pertenece a la puerta: se quita de la pared y se hace aparte
    me=OBJ[-1].data;b=bmesh.new();b.from_mesh(me);qu=[q for q in b.faces if -.51<(-q.calc_center_median().y if 0 else q.calc_center_median().y)<.655 and q.calc_center_median().z<zb(q.calc_center_median().y)+.034]
    bmesh.ops.delete(b,geom=qu,context='FACES');bmesh.ops.holes_fill(b,edges=[e for e in b.edges if len(e.link_faces)==1],sides=30);b.to_mesh(me);b.free()
    grid('Cintura puerta '+L,[[G(y,zb(y)+dz,s)+V((s*dx,0,0)) for y in linsp(-.50,.65,14)] for dz,dx in((.001,0),(.014,.001),(.022,-.004),(.022,-.016))],.012,'puerta_'+L,'PINTURA',(s,0,0),0)
    for nm,y0,y1,bn in(('puerta',-.62,.640,'puerta_'+L),('custodia',.668,1.2,'chasis')):
        V_=[p for p in [(y0,0),(y1,0),(y1,2),(y0,2)]];b=bmesh.new();b.faces.new([b.verts.new((p[0],p[1],0)) for p in B])
        for cc,nn in((y0,-1),(y1,1)): bmesh.ops.bisect_plane(b,geom=b.verts[:]+b.edges[:]+b.faces[:],plane_co=(cc,0,0),plane_no=(nn,0,0),clear_outer=True)
        for yy in linsp(-.5,1.0,13): bmesh.ops.bisect_plane(b,geom=b.verts[:]+b.edges[:]+b.faces[:],plane_co=(yy,0,0),plane_no=(1,0,0))
        for zz in(.96,1.04,1.12): bmesh.ops.bisect_plane(b,geom=b.verts[:]+b.edges[:]+b.faces[:],plane_co=(0,zz,0),plane_no=(0,1,0))
        b.verts.index_update();v=[G(p.co.x,p.co.y,s)+V((-s*.012,0,0)) for p in b.verts];F_=[[p.index for p in q.verts] for q in b.faces];b.free();thick('Luna '+nm+' '+L,v,F_,.005,bn,'CRISTAL' if nm=='puerta' else 'PINTURA',0,38,(s,0,0))
    for i in range(5):
        y=.735+i*.062;z0=zb(y)+.05;z1=ze(y)-.075-.02*i*.4
        if z1-z0>.05: grid('Branquia custodia '+L,[[G(y+dy+.05*k,z0+(z1-z0)*k,s)+V((s*dx,0,0)) for k in linsp(0,1,5)] for dy,dx in((-.004,-.013),(.016,.012),(.030,.010),(.034,-.013))],.004,'chasis','PLASTICO',(s,0,0),0)
    baj=lambda p:p[1]<zb(p[0])+.03 and p[0]<.66;n0=next(i for i in range(len(B)) if baj(B[i-1]) and not baj(B[i]));BB=B[n0:]+B[:n0];alto=[p for p in BB if not baj(p)]
    tube('Junquillo '+L,[G(p[0],p[1],s)+V((s*.002,0,0)) for p in alto],.0055,'chasis','NEGRO',6,'car');tube('Junquillo puerta '+L,[G(y,zb(y)+.022,s)+V((s*.003,0,0)) for y in linsp(-.50,.65,12)],.0055,'puerta_'+L,'NEGRO',6,'car')
    grid('Montante B '+L,[[G(y,z,s)+V((-s*.008,0,0)) for y in(.636,.672)] for z in linsp(zb(.65)+.01,ze(.65)-.03,5)],.016,'chasis','PLASTICO',(s,0,0),0)
    # detalle: manilla, retrovisor, toma lateral, tapizado
    p=S(.50,hz(.50,.795),s);box('Manilla '+L,p+V((s*.008,0,0)),(.018,.10,.030),'puerta_'+L,'PLASTICO',.007,g='car')
    q=S(-.42,.97,s);tube('Pie espejo',[q+V((-s*.01,0,0)),q+V((s*.05,.0,.055))],.010,'puerta_'+L,'PLASTICO',7,'car');e=q+V((s*.088,.0,.075))
    lathe('Espejo '+L,[(0,-.085),(.022,-.080),(.040,-.055),(.050,-.010),(.050,.025),(.045,.030)],e,(0,1,0),'puerta_'+L,'PINTURA',14,'car');lathe('Luna espejo',[(.045,.028),(0,.028)],e,(0,1,0),'puerta_'+L,'CROMO',14,'car')
    piel('Panel puerta '+L,[(-.56,.12),(.62,.12),(.62,.93),(-.56,.93)],lambda y,h,s=s:S(y,h,s)-V((s*(.055+.02*h),0,0)),linsp(-.4,.5,8),[.3,.5,.7,.85],.018,'puerta_'+L,'INTERIOR',(-s,0,0),.004)
    box('Reposabrazos',(s*.735,.05,.62),(.07,.55,.05),'puerta_'+L,'PLASTICO',.018,g='car')
    g0=[S(.80+.02*i,hz(.8,.60),s) for i in range(2)]
    for i in range(4): box('Branquia '+L,S(-.80+.045*i,hz(-.8,.66),s)+V((s*.002,0,0)),(.012,.018,.13-.018*i),'chasis','PLASTICO',.005,M.Rotation(.45,4,'X'),g='car')
    # taloneras, escape lateral y tirantes
    piel('Estribo '+L,[(-.96,0),(.90,0),(.90,1),(-.96,1)],lambda y,t,s=s:V((s*(.80+(.165+.03*ss(.2,.9,y))*t),y,.150+.004*t)),linsp(-.8,.8,9),[.5],.012,'chasis','PLASTICO',(0,0,1),.003)
    grid('Aleta estribo '+L,[[V((s*(.952+.03*ss(.2,.9,y)),y,z+(.05*ss(.35,.9,y) if z>.17 else 0))) for y in linsp(-.94,.88,14)] for z in(.140,.185)],.010,'chasis','PLASTICO',(s,0,0),0)
    for k in(0,1): tube('Escape lateral '+L,[(s*.55,-.42+k*.10,.215),(s*.80,-.20+k*.10,.205),(s*.905,.02+k*.09,.212),(s*.925,.52+k*.09,.212)],.030,'chasis','CROMO',12,'car');lathe('Hueco escape',[(.025,.003),(0,.003)],(s*.925,.52+k*.09,.212),(0,1,0),'chasis','NEGRO',12,'car')
# ---- capo, techo, luneta, maletero
aa=[-1,-.985,-.95,-.88,-.78,-.66,-.55,-.50,-.45,-.40,-.36,-.28,-.20,-.16,-.12,-.08];aa=aa+[0]+[-a for a in aa[::-1]]
def zona(n,y0,y1,k,f,bone,m='PINTURA',t=.018): grid(n,[[f(a,(y0(a) if callable(y0) else y0)*(1-i/k)+(y1(a) if callable(y1) else y1)*i/k) for a in aa] for i in range(k+1)],t,bone,m,(0,0,1),0)
zona('Capo',-2.195,lambda a:yw(a)-.050,18,CAP,'capo');zona('Techo',yh,.735,12,FB,'chasis');zona('Maletero',1.668,2.198,9,FB,'porton')
grid('Rejilla torpedo',[[CAP(a*.99,yw(a)-.055+.075*i)-V((0,0,.012+.01*i)) for a in aa] for i in(0,1)],.01,'chasis','NEGRO',(0,0,1),0)
for s in(-1,1):
    for i in range(7): box('Rejilla capo',CAP(s*.64,-1.62+i*.052)+V((0,0,.004)),(.23-.012*i,.022,.014),'capo','PLASTICO',.004,M.Rotation(-.38,4,'X'),g='car')
    for y in(-2.08,-.86): lathe('Cierre capo',[(.030,-.002),(.030,.004),(.024,.007),(.010,.007),(.009,.016),(0,.017)],CAP(s*.72,y),(0,0,1),'capo','CROMO',14,'car')
# toma de aire: boca con labio, techo abombado que muere en el capo
TO=[(-1.66,.135,.225),(-1.645,.147,.235),(-1.60,.150,.240),(-1.48,.146,.240),(-1.34,.132,.232),(-1.20,.108,.218),(-1.06,.076,.198),(-.94,.042,.176),(-.86,.014,.155)]
def toma(y,h,hw,k,e=0): a=k*hw/xt(y);p=CAP(a,y);z=1-abs(k)**5;return V((k*(hw-e)+(k*.025 if abs(k)>.97 else 0),y,p.z-.004+(h-e)*z))
kk=[-1,-.985,-.96,-.92,-.86,-.76,-.6,-.4,-.2,0,.2,.4,.6,.76,.86,.92,.96,.985,1]
grid('Toma de aire',[[toma(y,h,hw,k) for k in kk] for y,h,hw in TO],.012,'capo','PINTURA',(0,0,1),0)
grid('Fondo toma aire',[[toma(-1.56,.147,.238,k,.014) for k in kk],[V((k*.235,-1.56,CAP(k*.27,-1.56).z+.002)) for k in kk]],.006,'capo','NEGRO',(0,-1,0),0)
for x_ in(-.144,-.048,.048,.144): lathe('Trompeta',[(.034,-.03),(.042,-.036),(.044,-.030),(.030,.0),(.026,.03)],(x_,-1.585,CAP(0,-1.585).z+.058-.012*abs(x_/.144)),(0,1,0),'capo','CROMO',18,'car')
def recuadro(u0,u1,v0,v1,r,k=6,n=9):
    e=[];C=((u1-r[0],v1-r[1],0),(u0+r[0],v1-r[1],1),(u0+r[0],v0+r[1],2),(u1-r[0],v0+r[1],3))
    for (cx,cy,q),(nx,ny,_) in zip(C,C[1:]+C[:1]):
        A=[(cx+r[0]*math.cos(math.pi/2*(q+i/k)),cy+r[1]*math.sin(math.pi/2*(q+i/k))) for i in range(k+1)];e+=A;z1=(nx+r[0]*math.cos(math.pi/2*(q+1)),ny+r[1]*math.sin(math.pi/2*(q+1)));e+=[(A[-1][0]+(z1[0]-A[-1][0])*i/n,A[-1][1]+(z1[1]-A[-1][1])*i/n) for i in range(1,n)]
    return e
o=recuadro(-1,1,0,1,(.02,.02));i1=recuadro(-.965,.965,.03,.965,(.06,.09));i2=recuadro(-.925,.925,.075,.935,(.09,.13))
vueltas('Marco parabrisas',[[WS(*p) for p in o],[WS(*p)+V((0,-.004,.004)) for p in i1],[WS(*p) for p in i2],[WS(*p)+V((0,.012,-.008)) for p in i2]],.016,'chasis','PINTURA',(0,-1,1))
ks=[i/8-1 for i in range(1,16)]
piel('Parabrisas',i2,lambda a,t:WS(a,t)+V((0,.008,-.006)),ks,[.25,.5,.75],.005,'chasis','CRISTAL',(0,-1,1),0);tube('Junta parabrisas',[WS(*p)+V((0,-.001,.001)) for p in i2+i2[:1]],.0055,'chasis','NEGRO',6,'car')
LU=lambda a,t:FB(a,.742+(1.660-.742)*t);o=recuadro(-1,1,0,1,(.01,.01));i1=recuadro(-.90,.90,.04,.93,(.08,.07));i2=recuadro(-.86,.86,.07,.90,(.12,.10))
vueltas('Marco luneta',[[LU(*p) for p in o],[LU(*p)+V((0,0,.003)) for p in i1],[LU(*p) for p in i2],[LU(*p)-V((0,0,.012)) for p in i2]],.016,'chasis','PINTURA',(0,.3,1))
piel('Luneta',i2,lambda a,t:LU(a,t)-V((0,0,.008)),ks,linsp(.1,.9,8),.005,'chasis','CRISTAL',(0,.3,1),0);tube('Junta luneta',[LU(*p)+V((0,0,.001)) for p in i2+i2[:1]],.0055,'chasis','NEGRO',6,'car')
for i in range(7):
    t=.12+i*.112;an=.80-.012*i;grid('Persiana',[[LU(a*an,t+dt)+V((0,0,dz-.02*abs(a)**6)) for a in linsp(-1,1,17)] for dt,dz in((-.012,.030),(.030,.034),(.078,.010))],.008,'chasis','PLASTICO',(0,.3,1),0)
for x_ in(-.70,0,.70): grid('Nervio persiana',[[LU(x_*(1-.10*t)+dx,t)+V((0,0,dz)) for t in linsp(.10,.87,12)] for dx,dz in((-.012,.004),(-.012,.024),(.012,.024),(.012,.004))],.004,'chasis','PLASTICO',(0,.3,1),0)
# ---- frontal y trasera: contornos que salen de la propia seccion
def seccion(y,z0,z1,F=None):   # antihorario visto desde delante; F: tapa superior f(a,y)
    h0,h1=hz(y,z0),(1. if F else hz(y,z1));sd=[S(y,h0+(h1-h0)*i/14) for i in range(15)];x0,x1=sd[0].x,sd[-1].x
    a=[V((x0*k,y,z0)) for k in linsp(-1,1,13)][:-1]+sd;top=[(F(k,y) if F else V((x1*k,y,z1))) for k in linsp(1,-1,19)][1:-1];return a+top+[V((-p.x,p.y,p.z)) for p in sd[::-1]]
def boca(Q,cz,hw,hh,y,n=7):   # superelipse muestreada con los angulos del contorno Q
    zs=[p.z for p in Q];zm=(max(zs)-min(zs))/2;zc=(max(zs)+min(zs))/2;xm=max(p.x for p in Q);o=[]
    for p in Q: u,v=p.x/xm,(p.z-zc)/zm;k=(abs(u)**n+abs(v)**n)**(-1/n);o.append(V((u*k*hw,y,cz+v*k*hh)))
    return o
enc=lambda Q,k,y,cz:[V((p.x*k,y,cz+(p.z-cz)*(1-(1-k)*2.2))) for p in Q]
inc=lambda Q,k=1:[p+V((0,-.055*k*ss(.50,.74,p.z),0)) for p in Q]
Q=seccion(-2.198,.475,0,CAP);cz=.628;vueltas('Frontal',[Q,inc(enc(Q,.995,-2.216,cz),.8),inc(enc(Q,.980,-2.236,cz)),inc(boca(Q,cz,.752,.082,-2.246,9)),inc(boca(Q,cz,.744,.074,-2.240,9)),boca(Q,cz,.728,.068,-2.190,9),boca(Q,cz,.722,.066,-2.10,9)],.014,'chasis','PINTURA',(0,-1,0))
Q=seccion(-2.198,.19,.468);cz=.330;vueltas('Paragolpes delantero',[Q,enc(Q,.995,-2.226,cz),enc(Q,.976,-2.250,cz),boca(Q,cz,.640,.090,-2.256,5),boca(Q,cz,.630,.082,-2.248,5),boca(Q,cz,.620,.076,-2.14,5)],.014,'chasis','PINTURA',(0,-1,0))
piel('Fondo parrilla',recuadro(-.75,.75,.545,.712,(.04,.04)),lambda x,z:V((x,-2.105,z)),linsp(-.6,.6,9),[],.01,'chasis','NEGRO',(0,-1,0),0);piel('Fondo toma',recuadro(-.63,.63,.235,.425,(.05,.05)),lambda x,z:V((x,-2.135,z)),linsp(-.5,.5,7),[],.01,'chasis','NEGRO',(0,-1,0),0)
for i in range(-9,10): box('Lama',(i*.036,-2.165,.628),(.009,.045,.128),'chasis','PLASTICO',.003,g='car')
for z in(.285,.330,.375): piel('Rejilla baja',[(-.60,z-.004),(.60,z-.004),(.60,z+.004),(-.60,z+.004)],lambda x,zz:V((x,-2.185,zz)),linsp(-.5,.5,9),[],.02,'chasis','PLASTICO',(0,-1,0),0)
for i in range(-7,8): box('Rejilla baja v',(i*.078,-2.178,.330),(.007,.016,.150),'chasis','PLASTICO',0,g='car')
for s in(-1,1):
    x0,x1=sorted((s*.385,s*.705));o1=recuadro(x0,x1,.572,.684,(.022,.022));o2=recuadro(x0+.014,x1-.014,.586,.670,(.014,.014))
    vueltas('Marco faro',[[V((x,-2.150,z)) for x,z in o1],[V((x,-2.186,z)) for x,z in o1],[V((x,-2.186,z)) for x,z in o2],[V((x,-2.140,z)) for x,z in o2]],.003,'chasis','CROMO',(0,-1,0),0)
    piel('Fondo faro',o2,lambda x,z:V((x,-2.142,z)),[],[],.004,'chasis','NEGRO',(0,-1,0),0)
    for k in(0,1,2): xx=s*(.445+k*.100);c_=recuadro(xx-.040,xx+.040,.594,.662,(.016,.016));piel('Lente',c_,lambda x,z,xx=xx:V((x,-2.158-.012*(1-((x-xx)/.04)**2)*(1-((z-.628)/.034)**2),z)),linsp(xx-.03,xx+.03,5),[.61,.628,.646],.010,'chasis','FARO' if k else 'LUZ',(0,-1,0),0)
    lathe('Gancho remolque',[(.030,-.006),(.036,.0),(.030,.006),(.022,.006),(.018,0),(.022,-.006),(.030,-.006)],(s*.50,-2.275,.215),(1,0,0),'chasis','NARANJA',18,'car')
    # deflectores laterales
    for z,l in((.50,.30),(.385,.36)): grid('Deflector',[[V((s*(S(y,max(0,hz(y,z)),1).x-.006+k*(.115 if q else 0)),y,z+.055*ss(-2.20,-2.20+l,y)+.012*q)) for y,k in zip(linsp(-2.19,-2.19+l,8),(.15,.45,.70,.88,.97,1.,.97,.85))] for q in(0,1)],.008,'chasis','PLASTICO',(0,0,1),0)
pl=[V((x,-2.375+.10*abs(x/.9)**3,.150)) for x in linsp(-.93,.93,19)];grid('Faldon',[[p+V((0,.010,.045)) for p in pl],[p+V((0,.0,.006)) for p in pl],[p for p in pl],[V((p.x,-2.05,.150)) for p in pl]],.012,'chasis','PLASTICO',(0,-.3,1),0)
grid('Faja paragolpes',[[V((x*.97,-2.235+.10*abs(x/.9)**3,z)) for x in linsp(-.86,.86,17)] for z in(.155,.205)],.02,'chasis','PLASTICO',(0,-1,0),0)
for s in(-1,1): tube('Tirante',[(s*.36,-2.335,.160),(s*.34,-2.245,.262)],.0065,'chasis','CROMO',6,'car');box('Placa faldon',(s*.925,-2.17,.185),(.010,.24,.09),'chasis','PLASTICO',.003,g='car')
Q=seccion(2.198,.50,0,FB);cz=.765;vueltas('Trasera',[Q,enc(Q,.994,2.222,cz),enc(Q,.972,2.242,cz),boca(Q,cz,.760,.078,2.250,9),boca(Q,cz,.752,.071,2.246,9),boca(Q,cz,.744,.066,2.200,9)],.014,'chasis','PINTURA',(0,1,0),0,38,True)
Q=seccion(2.198,.205,.493);cz=.375;vueltas('Paragolpes trasero',[Q,enc(Q,.994,2.234,cz),enc(Q,.970,2.262,cz),boca(Q,cz,.60,.075,2.272)],.014,'chasis','PINTURA',(0,1,0),0,38,True)
piel('Fondo pilotos',recuadro(-.745,.745,.698,.832,(.03,.03)),lambda x,z:V((x,2.206,z)),linsp(-.6,.6,9),[],.006,'chasis','NEGRO',(0,1,0),0)
for s in(-1,1):
    for i in range(7): xx=s*(.285+i*.068);piel('Piloto',recuadro(xx-.026,xx+.026,.712,.818,(.012,.012)),lambda x,z,xx=xx:V((x,2.232-.004*((x-xx)/.026)**2,z)),[xx],[.765],.014,'chasis','PILOTO',(0,1,0),.002)
lathe('Tapon',[(.052,0),(.052,.014),(.044,.022),(0,.022)],(0,2.222,.765),(0,1,0),'chasis','CROMO',20,'car')
piel('Difusor',[(-.70,0),(.70,0),(.70,1),(-.70,1)],lambda x,t:V((x,1.80+.60*t,.170+.135*t*t)),linsp(-.6,.6,7),[.3,.6],.012,'chasis','PLASTICO',(0,0,-1),0)
for x in(-.62,-.37,-.12,.12,.37,.62): add('Aleta difusor',[V((x+e,y,z)) for e in(-.005,.005) for y,z in((1.86,.150),(2.42,.150),(2.42,.285),(1.95,.176))],[(0,1,2,3),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],'chasis','PLASTICO',.002,g='car')
# aleron integrado
# aleron con perfil, soportes y derivas
pf=[(0,.004),(.02,.020),(.07,.032),(.14,.034),(.22,.026),(.30,.012),(.315,.018),(.312,.004),(.22,.010),(.12,.010),(.05,.004)]
wy=lambda y,z:(2.13+y*math.cos(.16)-0*z,1.158+z+y*math.sin(.16));na=15
v=[V((x,)+wy(y,z)) for x in linsp(-.90,.90,na) for y,z in pf];m_=len(pf);add('Aleron',v,[tuple(range(m_)),tuple(range((na-1)*m_,na*m_))]+[(i*m_+j,i*m_+(j+1)%m_,(i+1)*m_+(j+1)%m_,(i+1)*m_+j) for i in range(na-1) for j in range(m_)],'porton','PINTURA',0,40)
for s in(-1,1):
    P_=[(2.08,1.10),(2.16,1.245),(2.47,1.285),(2.475,1.17),(2.30,1.09)];add('Deriva',[V((s*.905+e,y,z)) for e in(-.005,.005) for y,z in P_],[(0,1,2,3,4),(5,6,7,8,9)]+[(i,(i+1)%5,(i+1)%5+5,i+5) for i in range(5)],'porton','PLASTICO',.002)
    P_=[(1.98,FB(.45,1.98).z-.004),(2.10,1.10),(2.17,1.176),(2.33,1.196),(2.20,1.08),(2.14,FB(.45,2.14).z-.004)];add('Soporte aleron',[V((s*.40+e,y,z)) for e in(-.006,.006) for y,z in P_],[(0,1,2,3,4,5),(6,7,8,9,10,11)]+[(i,(i+1)%6,(i+1)%6+6,i+6) for i in range(6)],'porton','PLASTICO',.002);box('Pie aleron',(s*.40,2.06,FB(.45,2.06).z+.004),(.05,.20,.010),'porton','PLASTICO',.003)
# ---- interior
piel('Suelo',[(-.70,-.62),(.70,-.62),(.70,1.05),(-.70,1.05)],lambda x,y:V((x,y,.235)),[-.3,.3],[-.2,.3,.7],.02,'chasis','INTERIOR',(0,0,1),0);box('Suelo maletero',(0,1.70,.475),(1.34,1.0,.02),'chasis','INTERIOR',.004,g='car');box('Tunel',(0,.15,.30),(.24,1.6,.16),'chasis','INTERIOR',.04,g='car')
box('Cortafuegos',(0,-.665,.53),(1.40,.02,.58),'chasis','INTERIOR',.004,g='car');box('Bandeja',(0,1.05,.72),(1.22,.62,.02),'chasis','INTERIOR',.006,g='car');box('Respaldo post',(0,.86,.50),(1.20,.04,.48),'chasis','INTERIOR',.01,M.Rotation(-.25,4,'X'),g='car')
box('Salpicadero',(0,-.50,.80),(1.36,.26,.15),'chasis','PLASTICO',.045,g='car');box('Visera',(.36,-.41,.885),(.34,.14,.05),'chasis','PLASTICO',.022,g='car');box('Pantalla',(.0,-.365,.80),(.16,.012,.07),'chasis','PANTALLA',.004,g='car')
for i in range(6): lathe('Interruptor',[(.010,0),(.010,.006),(.004,.008),(.004,.026),(0,.027)],(-.34+i*.045,-.366,.80),(0,1,0),'chasis','CROMO' if i else 'ROJO',8,'car')
grid('Repisa salpicadero',[[V((k*.735,(yw(k)+.035)*(1-t)-.40*t,.858-.004*t)) for k in linsp(-1,1,13)] for t in linsp(0,1,4)],.012,'chasis','PLASTICO',(0,0,1),0)
for x in(.30,.42): lathe('Reloj',[(.042,0),(.042,-.012),(.036,-.012),(.034,-.004),(0,-.004)],(x,-.362,.835),(0,-1,0),'chasis','CROMO',16,'car')
for s in(1,):
    box('Asiento',(s*.36,.16,.375),(.46,.50,.13),'chasis','ASIENTO',.055,M.Rotation(.14,4,'X'),g='car');box('Respaldo',(s*.36,.47,.69),(.46,.11,.72),'chasis','ASIENTO',.05,M.Rotation(-.26,4,'X'),(.74,1),g='car')
    for d in(-1,1):
        box('Petalo',(s*.36+d*.225,.14,.445),(.055,.46,.19),'chasis','ASIENTO',.026,M.Rotation(.12,4,'X'),g='car');box('Petalo alto',(s*.36+d*.215,.395,.80),(.05,.17,.22),'chasis','ASIENTO',.024,M.Rotation(-.26,4,'X'),g='car');box('Oreja',(s*.36+d*.150,.505,1.00),(.045,.15,.14),'chasis','ASIENTO',.022,M.Rotation(-.26,4,'X'),g='car')
        grid('Arnes',[[V((s*.36+d*(.075+.02*t)+e,y,z)) for t,y,z in((0,.215,.475),(.2,.335,.56),(.5,.395,.74),(.8,.452,.93),(1,.52,.99))] for e in(-.024,.024)],.006,'chasis','NARANJA',(0,-1,.3),0)
    lathe('Hebilla',[(.034,.0),(.034,.014),(.02,.02),(0,.02)],(s*.36,.205,.475),(0,-.5,1),'chasis','CROMO',14,'car')
# jaula
JC='CHASIS2';hx=lambda y,z:G(y,z,1).x-.052
def jt(n,P,r_=.0185): tube(n,P,r_,'chasis',JC,12,'car')
jt('Arco',[(-.70,.66,.25),(-.70,.66,.80),(-hx(.66,1.10),.66,1.095),(-.30,.66,1.142),(.30,.66,1.142),(hx(.66,1.10),.66,1.095),(.70,.66,.80),(.70,.66,.25)])
for s in(-1,1):
    jt('Barra pilar',[(s*hx(.66,1.10),.66,1.095),(s*hx(.2,1.13),.20,1.135),(s*hx(-.04,1.115),-.06,1.112),(s*.69,-.55,.80),(s*.69,-.60,.26)]);jt('Barra trasera',[(s*.55,.68,1.10),(s*.50,1.50,.50)])
    jt('Barra puerta',[(s*.70,-.585,.62),(s*.70,.66,.36)],.016);jt('Barra puerta',[(s*.70,-.585,.36),(s*.70,.66,.62)],.016)
jt('Diagonal',[(-.68,.67,.36),(.50,.67,1.115)],.016);jt('Travesano',[(-.70,.66,.72),(.70,.66,.72)],.016);jt('Frontal jaula',[(-.56,-.06,1.112),(.56,-.06,1.112)],.016)
lathe('Extintor',[(0,-.17),(.045,-.17),(.055,-.15),(.055,.10),(.035,.14),(.016,.15),(.016,.18),(0,.18)],(-.34,.30,.31),(1,0,0),'chasis','ROJO',16,'car');box('Soporte extintor',(-.34,.30,.262),(.16,.12,.03),'chasis','METAL',.005,g='car')
box('Caja electronica',(-.36,-.30,.30),(.30,.22,.09),'chasis','PLASTICO',.015,g='car')
tilt=M.Rotation(.36,4,'X');c=V((.36,-.23,.775));ax=tilt@V((0,1,0))
def ring(n,c,ax,R_,r,bone,m,k=28,j=8,g='car'):
    ax=V(ax).normalized();u=ax.orthogonal().normalized();w_=ax.cross(u);v=[V(c)+(u*math.cos(a)+w_*math.sin(a))*(R_+r*math.cos(b))+ax*r*math.sin(b) for a in[2*math.pi*i/k for i in range(k)] for b in[2*math.pi*i/j for i in range(j)]]
    return add(n,v,[(i*j+q_,((i+1)%k)*j+q_,((i+1)%k)*j+(q_+1)%j,i*j+(q_+1)%j) for i in range(k) for q_ in range(j)],bone,m,0,80,g=g)
ring('Volante',c,ax,.165,.014,'volante','NEGRO');lathe('Centro volante',[(.0,.012),(.035,.010),(.040,-.01)],c-ax*.03,ax,'volante','CROMO',16,'car')
for a in(0,math.pi,1.5*math.pi): u=V((1,0,0));w_=ax.cross(u);tube('Radio vol',[c-ax*.03,c+(u*math.cos(a)+w_*math.sin(a))*.16],.010,'volante','CROMO',6,'car')
tube('Columna',[c-ax*.03,c-ax*.30],.022,'chasis','PLASTICO',8,'car');tube('Palanca',[(0,-.02,.38),(0,.02,.56)],.010,'chasis','CROMO',8,'car');lathe('Pomo',[(0,-.03),(.024,-.014),(.026,.006),(0,.028)],(0,.022,.575),(0,0,1),'chasis','NEGRO',12,'car')
# ---------------- mecanica
box('Bajos',(0,.10,.175),(1.36,2.2,.02),'chasis','NEGRO',.004);
for s in(-1,1): box('Larguero',(s*.36,-1.42,.30),(.08,1.40,.10),'chasis','CHASIS',.01);box('Larguero tras',(s*.36,1.45,.36),(.08,1.10,.09),'chasis','CHASIS',.01)
for y0 in(AF,AR): box('Cuna',(0,y0,.215),(.66,.30,.05),'chasis','CHASIS',.012);tube('Barra torres',[(-.50,y0+.02,.735),(.50,y0+.02,.735)],.016,'chasis','NARANJA',10) if y0==AF else None
box('Bloque',(0,-1.30,.43),(.36,.58,.28),'chasis','METAL',.02);lathe('Filtro',[(0,.0),(.15,.0),(.155,.03),(.15,.065),(0,.072)],(0,-1.30,.70),(0,0,1),'chasis','CROMO',22);box('Carburador',(0,-1.30,.66),(.14,.18,.10),'chasis','METAL',.01)
for s in(-1,1):
    T=M.Rotation(s*.55,4,'Y');box('Culata',(s*.155,-1.30,.60),(.15,.54,.11),'chasis','METAL',.015,T);box('Tapa balancines',(s*.195,-1.30,.665),(.11,.50,.055),'chasis','NARANJA',.02,T)
    for i in range(4): y=-1.50+i*.135;tube('Colector',[(s*.24,y,.56),(s*.30,y+.01,.50),(s*.29,y*.6-.42,.34),(s*.27,-1.0,.27)],.018,'chasis','CROMO',7);box('Cable bujia',(s*.205,y+.01,.70),(.03,.03,.03),'chasis','NEGRO',.006,T)
    tube('Escape',[(s*.27,-1.0,.27),(s*.20,-.70,.215),(s*.40,-.50,.215),(s*.62,-.36,.215)],.034,'chasis','CROMO',9)
lathe('Polea',[(0,-.02),(.08,-.02),(.085,0),(.07,.01),(.085,.02),(.08,.04),(0,.04)],(0,-1.62,.38),(0,1,0),'chasis','NEGRO',18);lathe('Ventilador',[(0,0),(.21,0),(.21,.03),(0,.03)],(0,-1.72,.52),(0,1,0),'chasis','NEGRO',20);box('Radiador',(0,-1.86,.50),(.92,.06,.40),'chasis','METAL',.008)
for i in range(13): box('Aleta rad',(-.42+i*.07,-1.895,.50),(.010,.010,.36),'chasis','NEGRO',0)
tube('Manguito',[(.18,-1.84,.68),(.18,-1.74,.70),(.08,-1.60,.62)],.022,'chasis','NEGRO',8);box('Bateria',(-.52,-1.86,.62),(.20,.17,.18),'chasis','NEGRO',.012);box('Deposito agua',(.55,-1.86,.63),(.15,.15,.17),'chasis','PLASTICO',.02)
box('Cambio',(0,-.78,.36),(.24,.50,.22),'chasis','METAL',.035,M(),(.8,.95));tube('Transmision',[(0,-.52,.33),(0,1.18,.335)],.032,'chasis','CROMO',10);lathe('Diferencial',[(0,-.13),(.07,-.12),(.12,-.05),(.12,.05),(.07,.12),(0,.13)],(0,AR,.335),(0,1,0),'chasis','METAL',16);box('Deposito',(0,1.95,.36),(.62,.30,.18),'chasis','NEGRO',.03)
AN={};PADRE={}      # enlaces que siguen a la rueda: nombre -> (anclaje chasis, anclaje rueda)
for t,y0 in(('F',AF),('R',AR)):
    for s,L in((1,'L'),(-1,'R')):
        r=t+L;bu='buje_'+r;mg='mangueta_'+L if t=='F' else bu;wh='rueda_'+r;xw=TR if t=='F' else TR+.02
        AN['link_'+r+'_inf']=((s*.33,y0,.235),(s*(.625+DX),y0,.215));AN['link_'+r+'_sup']=((s*.42,y0,.475),(s*(.61+DX),y0,.465));AN['amort_'+r]=((s*.50,y0+.02,.735),(s*(.565+DX),y0+.02,.262))
        for k in('link_'+r+'_inf','link_'+r+'_sup','amort_'+r): PADRE[k]=bu
        if t=='R': AN['shaft_'+r]=((s*.13,y0,.335),(s*(.64+DX),y0,.335));PADRE['shaft_'+r]=bu
        else: AN['link_'+r+'_dir']=((s*.28,y0+.13,.30),(s*(.625+DX),y0+.13,.30));PADRE['link_'+r+'_dir']=mg;box('Brazo dir',(s*(.635+DX),y0+.075,.30),(.03,.13,.03),mg,'METAL',.006)
        add('Mangueta',[V((s*(x+DX),y0+y,z)) for x,y,z in((.60,-.035,.20),(.645,-.035,.20),(.60,.035,.20),(.645,.035,.20),(.60,-.06,.335),(.67,-.06,.335),(.60,.06,.335),(.67,.06,.335),(.595,-.03,.485),(.63,-.03,.485),(.595,.03,.485),(.63,.03,.485))],[(0,1,3,2),(8,9,11,10)]+[(a+i,a+j,a+j+4,a+i+4) for a in(0,4) for i,j in((0,1),(1,3),(3,2),(2,0))],mg,'METAL',.008)
        lathe('Buje rueda',[(0,-.02),(.055,-.02),(.055,.05),(0,.05)],(s*(.675+DX),y0,R),(s,0,0),wh,'METAL',14)
        lathe('Disco freno',[(.06,-.012),(.165,-.012),(.168,-.004),(.168,.006),(.165,.014),(.06,.014)],(s*(.700+DX),y0,R),(s,0,0),wh,'CROMO',28);yy=.128*(-1 if t=='R' else 1)
        box('Pinza',(s*(.700+DX),y0-yy,R+.02),(.075,.075,.15),mg,'NARANJA',.016)
        a_,b_=V(AN['amort_'+r][0]),V(AN['amort_'+r][1]);tube('Torreta',[(s*.40,y0-.12,.35),(s*.50,y0+.02,.745),(s*.40,y0+.15,.35)],.018,'chasis','CHASIS',8)
for k,(a,b) in AN.items():
    a,b=V(a),V(b);d=b-a;L=d.length;d.normalize()
    if k.startswith('link'):
        if k.endswith('dir'): tube('Bieleta',[a,b],.010,k,'CROMO',8)
        else:
            for e in(-.13,.13): tube('Brazo '+k,[a+V((0,e,0)),a.lerp(b,.72)+V((0,e*.35,0)),b],.016 if 'inf' in k else .012,k,'CHASIS',8);lathe('Casquillo',[(0,-.025),(.024,-.025),(.024,.025),(0,.025)],a+V((0,e,0)),(0,1,0),k,'NEGRO',9)
        lathe('Rotula',[(0,-.018),(.020,-.010),(.020,.010),(0,.018)],b,(0,0,1),k,'METAL',9)
    elif k.startswith('shaft'):
        tube('Palier A',[a,a+d*L*.62],.020,k+'_a','METAL',9);tube('Palier B',[b,b-d*L*.58],.015,k+'_b','CROMO',9)
        for p,q,e in((a,'_a',1),(b,'_b',-1)): lathe('Fuelle',[(.045,0),(.045,.02),(.036,.03),(.040,.04),(.030,.05),(.033,.06),(.022,.075)],p,d*e,k+q,'NEGRO',14)
    else:
        lathe('Amort cuerpo',[(0,0),(.020,0),(.030,.03),(.030,L*.46),(0,L*.46)],a,d,k+'_a','NEGRO',12);lathe('Vastago',[(0,0),(.020,0),(.020,.03),(.012,.04),(.012,L*.62),(0,L*.62)],b,-d,k+'_b','CROMO',9)
        for p,q,e in((a,'_a',1),(b,'_b',-1)): lathe('Plato',[(.012,.045),(.052,.045),(.052,.058),(.012,.058)],p,d*e,k+q,'METAL',14)
        u=d.orthogonal().normalized();w_=d.cross(u);T_=6;N2=int(T_*10);p0,p1=.062,L-.062;P=[a+d*(p0+(p1-p0)*i/N2)+(u*math.cos(2*math.pi*T_*i/N2)+w_*math.sin(2*math.pi*T_*i/N2))*.043 for i in range(N2+1)]
        o=tube('Muelle',P,.0072,k+'_a','NARANJA',5);o['spring']=[*a,*d,p0,p1]
# ---------------- rueda
wc=V((TR,AF,R));wb='rueda_FL';H_=TWR/2-.01;pr=[(.236,-H_+.012),(.246,-H_),(.262,-H_-.006),(.285,-H_-.004),(.305,-H_+.004),(.320,-H_+.018),(.3305,-H_+.040)]
c_=[(.3345,-H_+.055)]
for x in(-.055,.0,.055): c_+=[(R,x-.0075),(R-.007,x-.005),(R-.007,x+.005),(R,x+.0075)]
pr=pr+c_+[(.3345,H_-.055)]+[(r_,-x) for r_,x in pr[::-1]];lathe('Neumatico',pr,wc,(1,0,0),wb,'GOMA',56,'rueda',32)
for i in range(30):
    a=2*math.pi*i/30
    for s in(-1,1): T=M.Rotation(a,4,'X');v=[wc+T@V((s*x,y,z)) for x,y,z in((.093,-.0030,R+.0006),(.093,.0030,R+.0006),(H_-.040,.0075,.3318),(H_-.040,.0015,.3318))];add('Ranura',v,[(0,1,2,3)],wb,'NEGRO',0,30,g='rueda')
lathe('Llanta',[(.238,-H_+.010),(.226,-H_+.004),(.216,-H_+.02),(.208,-.06),(.200,.0),(.208,.07),(.216,H_-.03),(.224,H_-.012),(.238,H_-.004),(.243,H_+.002),(.240,H_+.007),(.230,H_+.006),(.218,H_-.006),(.208,H_-.028),(.198,.055),(.190,-.02),(0,-.03)],wc,(1,0,0),wb,'LLANTA',48,'rueda',38)
lathe('Filo llanta',[(.232,H_+.0062),(.2395,H_+.0085),(.2435,H_+.003)],wc,(1,0,0),wb,'CROMO',48,'rueda',40)
for i in range(10):
    for e in(-1,1):
        T=M.Rotation(2*math.pi*(i+.5)/10,4,'X');v=[];S_=[(.050,e*.012,.0095,.040),(.100,e*.016,.0085,.046),(.150,e*.026,.0085,.056),(.185,e*.037,.009,.068),(.211,e*.047,.011,.082)]
        for h,y,w_,d in S_:
            for x_,y_ in((d-.040,-w_),(d-.007,-w_),(d,-w_*.5),(d,w_*.5),(d-.007,w_),(d-.040,w_)): v.append(wc+T@V((x_,y+y_,h)))
        add('Radio',v,[tuple(range(6)),tuple(range(24,30))]+[(b*6+q,b*6+(q+1)%6,b*6+6+(q+1)%6,b*6+6+q) for b in range(4) for q in range(6)],wb,'LLANTA',0,36,g='rueda')
for i in range(20): a=2*math.pi*(i+.5)/20;lathe('Tornillo aro',[(.0045,.0),(.0045,.006),(0,.007)],wc+V((H_-.020,.2165*math.cos(a),.2165*math.sin(a))),(1,0,0),wb,'CROMO',5,'rueda')
lathe('Centro',[(.064,-.02),(.064,.036),(.058,.044),(.036,.046),(.032,.075),(.026,.082),(0,.082)],wc,(1,0,0),wb,'LLANTA',28,'rueda',35)
for i in range(5): a=2*math.pi*(i+.5)/5;lathe('Tuerca',[(.009,.04),(.009,.056),(.006,.061),(0,.061)],wc+V((0,.046*math.cos(a),.046*math.sin(a))),(1,0,0),wb,'CROMO',6,'rueda')
lathe('Valvula',[(.004,.0),(.004,.02),(0,.022)],wc+V((H_-.01,0,.205)),(1,0,0),wb,'NEGRO',6,'rueda')
tot={}
for o in OBJ: tot[o['g']]=tot.get(o['g'],0)+sum(len(p.vertices)-2 for p in o.data.polygons)
print('PARTES',len(OBJ),'TRIS',tot,'total',tot['car']+tot['mec']+4*tot['rueda'])

# ---------------- datos para bake.py (propios de cada vehiculo)
LIV=dict(prefijo='uro_',z0=.1,z1=1.4,tz0=.45,tz1=1.05,tw=1.8,y_tras=1.95,frente=((.007,.007,.008),.30))
SUCIO=.22;ZS=(.62,.12,.95,.30)                                 # suciedad: alturas de barro y salpicaduras
COLOR={'PINTURA':(.0075,.085,.100),'NARANJA':(.62,.17,.035),'CHASIS2':(.62,.55,.42),'INTERIOR':(.03,.03,.032),'ASIENTO':(.05,.05,.052),'LLANTA':(.24,.125,.05)}
RUEDAS=[('FR',-TR,AF,1),('RL',TR+.02,AR,0),('RR',-(TR+.02),AR,1)]
def ESQUELETO():     # (hueso, cabeza, cola|None, padre, deforma)
    B=[('CTRL',(0,0,0),(0,.8,0),None,0),('chasis',(0,0,.35),(0,.5,.35),'CTRL',1)]
    for t,y in(('F',AF),('R',AR)):
        for s,L in((1,'L'),(-1,'R')):
            x=TR if t=='F' else TR+.02;B.append(('buje_'+t+L,(s*x,y,R),None,'chasis',1))
            if t=='F': B.append(('mangueta_'+L,(s*(.62+DX),y,R),None,'buje_F'+L,1))
            B.append(('rueda_'+t+L,(s*x,y,R),None,'mangueta_'+L if t=='F' else 'buje_R'+L,1))
    B+=[('capo',(0,-.70,.89),None,'chasis',1),('porton',(0,1.668,.985),None,'chasis',1),('volante',tuple(c),tuple(c+ax*.2),'chasis',1)]
    return B+[('puerta_'+L,(s*.845,-.585,.55),None,'chasis',1) for s,L in((1,'L'),(-1,'R'))]
PROPS=[('direccion',-1,1,'-1 derecha, 1 izquierda'),('giro_ruedas',-1000,1000,'vueltas'),('capo',0,1,''),('puerta_L',0,1,''),('puerta_R',0,1,''),('porton',0,1,'maletero')]
DRIVERS=[('mangueta_L','rotation_euler',2,'direccion','v*0.6'),('mangueta_R','rotation_euler',2,'direccion','v*0.6'),('volante','rotation_euler',1,'direccion','v*4.5'),
 ('capo','rotation_euler',0,'capo','-v*0.9'),('porton','rotation_euler',0,'porton','v*0.85'),('puerta_L','rotation_euler',2,'puerta_L','-v*1.05'),('puerta_R','rotation_euler',2,'puerta_R','v*1.05')]+[('rueda_'+x,'rotation_euler',0,'giro_ruedas','v*6.28319') for x in('FL','FR','RL','RR')]
LIMITES=[('buje_'+x,-.09,.075,None) for x in('FL','FR','RL','RR')]

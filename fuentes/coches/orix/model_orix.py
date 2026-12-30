"""ORIX: explorador de desierto con ruedas gigantes, portales y cabina fastback. Diseno original a partir de una imagen de ambiente.
Blender: frente = -Y, izquierda = +X, arriba = Z, suelo z=0."""
import sys;sys.path.insert(0,__import__("os").getcwd())
from taller import *
import taller
NOMBRE='Orix'
taller.warp=lambda p:V(p);taller.cuts=lambda b,m,w:None
AF,AR,R,TR=-1.80,1.80,.76,1.18
sg=lambda x:1 if x>0 else -1
def cur(*K):      # curva suave por puntos (hermite monotona)
    X=[k[0] for k in K];Y=[k[1] for k in K];n=len(K);d=[(Y[i+1]-Y[i])/(X[i+1]-X[i]) for i in range(n-1)]
    m=[d[0]]+[0 if d[i-1]*d[i]<=0 else 2*d[i-1]*d[i]/(d[i-1]+d[i]) for i in range(1,n-1)]+[d[-1]]
    def f(x):
        if x<=X[0]: return Y[0]
        if x>=X[-1]: return Y[-1]
        i=max(j for j in range(n-1) if X[j]<=x);h=X[i+1]-X[i];t=(x-X[i])/h
        return (2*t**3-3*t*t+1)*Y[i]+(t**3-2*t*t+t)*h*m[i]+(3*t*t-2*t**3)*Y[i+1]+(t**3-t*t)*h*m[i+1]
    return f
# ---------------- superficie maestra
w=cur((-2.35,.60),(-2.0,.655),(-1.25,.688),(-.78,.845),(-.3,.875),(.6,.875),(1.2,.84),(2.0,.765),(2.7,.655))
zb=cur((-2.35,1.555),(-2.0,1.65),(-1.2,1.775),(-.78,1.835),(.5,1.865),(1.2,1.92),(1.7,1.985),(2.4,1.965),(2.7,1.93))
zre=cur((-.15,2.255),(.2,2.305),(.6,2.300),(1.2,2.225),(1.9,2.105),(2.7,1.985))
wr=cur((-.15,.655),(.3,.685),(.9,.68),(1.6,.665),(2.7,.575))
cr=lambda u:1-abs(u)**2.5
def SX(y,z): d=zb(y)-z;return w(y)+.020*ss(0,.13,d)-(.17+.12*ss(-1.0,-1.3,y))*max(0,(d-.15)/.5)**1.35
Sf=lambda s,o=0:(lambda y,z:V((s*(SX(y,z)+o),y,z)))
def G(s,o=0):     # costado de cabina: t=0 cintura, t=1 canto del techo
    def f(y,t): a=w(y)-.012;b=wr(y);return V((s*(a+(b-a)*t+.030*math.sin(math.pi*t)*min(1,(zre(y)-zb(y))/.3)+o),y,zb(y)+.012+(zre(y)-zb(y)-.012)*t))
    return f
YA=lambda t:-.74+.64*t
def WS(u,t): e=G(1)(YA(t),t);return V((u*e.x,e.y-.17*(1-abs(u)**2.2)*(1-.45*t),e.z+.050*cr(u)))
yt=lambda u:WS(u,1).y
RF=lambda u,y:V((u*wr(y),y,zre(y)+.050*cr(u)+.012*ss(.62,.50,abs(u))*ss(-.02,.15,y)))
yh0=lambda u:-2.20-.13*cr(u);yh1=lambda u:-.80-.16*(1-abs(u)**2.2)
def CAP(u,q):
    y=yh0(u)+(yh1(u)-yh0(u))*q;b=ss(.50,.40,abs(u))*ss(0,.16,q)
    return V((u*w(y),y,zb(y)+.062*cr(u)+.030*b-.018*ss(.10,.05,abs(u))*b))
UU=linsp(-.9,.9,19)+[-.96,.96,-.5,.5,-.4,.4,-.07,.07,-.04,.04];QQ=linsp(.04,.96,16)+[.02,.98]
def red(P,r,k=5):    # esquinas redondeadas en 2D y lados subdivididos
    P=[V((p[0],p[1],0)) for p in P];r=r if isinstance(r,(list,tuple)) else [r]*len(P);C=[]
    for i,p in enumerate(P):
        a,b=P[i-1]-p,P[(i+1)%len(P)]-p;q=min(r[i],a.length/2.1,b.length/2.1);A,B=p+a.normalized()*q,p+b.normalized()*q
        C.append([A*(1-t)**2+p*2*t*(1-t)+B*t*t for t in [j/k for j in range(k+1)]])
    o=[]
    for i,c in enumerate(C):
        o+=c;a,b=c[-1],C[(i+1)%len(C)][0];o+=[a.lerp(b,j/6) for j in range(1,6)]
    return [(p.x,p.y) for p in o]
def marco(n,A,B,f,out,bone,m,ra,rb,t=.03,lab=.010):  # marco entre dos contornos 2D sobre la superficie f, con labio
    a,b=red(A,ra),red(B,rb);o=V(out).normalized();L=[]
    for k,d in((0,0),(.30,lab*.5),(.62,lab),(.86,lab*.9),(1,-.004),(1,-.022)): L.append([f(p[0]+(q[0]-p[0])*k,p[1]+(q[1]-p[1])*k)+o*d for p,q in zip(a,b)])
    vueltas(n,L,t,bone,m,out,0,32)
def crece(P,k=.016):     # cristal algo mayor que el hueco: entra en el marco y no deja rendija
    x=sum(p[0] for p in P)/len(P);y=sum(p[1] for p in P)/len(P);a=max(abs(p[0]-x) for p in P);b=max(abs(p[1]-y) for p in P);return [(x+(p[0]-x)*(1+k/a),y+(p[1]-y)*(1+2*k/b)) for p in P]
def panel(n,P,f,us,vs,bone,m,out,t=.022,bev=.005): piel(n,P,f,us,vs,t,bone,m,out,bev)
YY=linsp(-2.15,2.65,58);ZZ=linsp(1.12,2.0,18)+[1.70,1.74];TT=linsp(.08,.92,8)
def ring(n,c,ax,R_,r,bone,m,k=28,j=8,g='car'):
    ax=V(ax).normalized();u=ax.orthogonal().normalized();q=ax.cross(u);v=[V(c)+(u*math.cos(a)+q*math.sin(a))*(R_+r*math.cos(b))+ax*r*math.sin(b) for a in[2*math.pi*i/k for i in range(k)] for b in[2*math.pi*i/j for i in range(j)]]
    return add(n,v,[(i*j+q_,((i+1)%k)*j+q_,((i+1)%k)*j+(q_+1)%j,i*j+(q_+1)%j) for i in range(k) for q_ in range(j)],bone,m,0,80,g=g)
def suave(P,n):      # catmull-rom por puntos
    P=[V(p) for p in P];Q=[P[0]*2-P[1]]+P+[P[-1]*2-P[-2]];o=[];k=len(P)-1
    for i in range(n+1):
        x=min(k-1e-6,i*k/n);j=int(x);t=x-j;a,b,c,d=Q[j:j+4];o.append(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    return o
def flex(n,P,r,bone,m='NEGRO',paso=.016,g='mec'):   # manguera corrugada con racores
    L=sum((V(a)-V(b)).length for a,b in zip(P,P[1:]));N=max(12,int(L/paso));Q=suave(P,N);tube(n,Q,[r*(1.0 if i%2 else .80) for i in range(N+1)],bone,m,7,g=g)
    for a,b in((Q[0],Q[2]),(Q[-1],Q[-3])): lathe(n+' racor',[(0,-.012),(r*1.25,-.010),(r*1.25,.022),(r*.95,.030)],a,b-a,bone,'CROMO',8,g)
def cano(n,P,r,bone,m='COBRE',g='mec'):             # tubo rigido con bridas
    tube(n,P,r,bone,m,8,g=g)
    for a,b in((P[0],P[1]),(P[-1],P[-2])): lathe(n+' brida',[(0,-.006),(r*1.6,-.005),(r*1.6,.012),(r,.014)],a,V(b)-V(a),bone,'METAL',8,g)
def bote(n,c,ax,L,r,bone,m,g='mec',fl='CROMO'):      # deposito con tapas y flejes
    lathe(n,[(0,-L/2),(r*.55,-L/2+.004),(r*.9,-L/2+r*.22),(r,-L/2+r*.5),(r,L/2-r*.5),(r*.9,L/2-r*.22),(r*.55,L/2-.004),(0,L/2)],c,ax,bone,m,14,g)
    for q in(-.24,.24): lathe(n+' fleje',[(r*.98,q*L-.014),(r*1.06,q*L-.012),(r*1.06,q*L+.012),(r*.98,q*L+.014)],c,ax,bone,fl,14,g)
    lathe(n+' valvula',[(r*.22,L/2-.01),(r*.22,L/2+.03),(r*.34,L/2+.032),(r*.34,L/2+.055),(0,L/2+.06)],c,ax,bone,'METAL',8,g)
def equipo(n,c,s,bone,m,g='mec',T=M(),car='z'):      # caja con tapa y tornillos
    box(n,c,s,bone,m,.012,T,g=g);k={'x':0,'y':1,'z':2}[car[-1]];sn=-1 if car[0]=='-' else 1;q=[s[0]*.78,s[1]*.78,s[2]*.78];q[k]=.016;d=V((0,0,0));d[k]=sn*s[k]/2;box(n+' tapa',V(c)+T@d,q,bone,'METAL' if m!='METAL' else 'PLASTICO',.004,T,g=g)
    o=[i for i in range(3) if i!=k]
    for a in(-1,1):
        for b in(-1,1): e=d.copy();e[o[0]]=a*q[o[0]]*.42;e[o[1]]=b*q[o[1]]*.42;x=V((0,0,0));x[k]=sn;lathe(n+' tornillo',[(.007,.006),(.007,.013),(0,.014)],V(c)+T@e,T@x,bone,'CROMO',6,g)
# ================ carroceria
for s,L in((1,'L'),(-1,'R')):
    o=(s,0,0);S=Sf(s);g_=G(s)
    panel('Aleta '+L,[(-2.195,1.17),(-1.98,1.11),(-1.56,1.11),(-1.30,1.30),(-.785,1.36)]+[(y,zb(y)-.002) for y in linsp(-.785,-2.195,16)],S,YY,ZZ,'chasis','PINTURA',o)
    # puerta: hoja, marco, luna, forro
    panel('Puerta '+L,[(-.772,1.36),(.52,1.36)]+[(y,zb(y)+.004) for y in linsp(.52,-.772,14)],S,YY,ZZ,'puerta_'+L,'PINTURA',o,.040,.007)
    A=[(-.725,.008),(.52,.008),(.52,.955),(-.100,.955)];B=[(-.560,.17),(.455,.17),(.455,.84),(-.100,.84)]
    marco('Marco puerta '+L,A,B,g_,(s,0,.25),'puerta_'+L,'PINTURA',.02,[.03,.05,.05,.10])
    panel('Luna puerta '+L,crece(red(B,[.03,.05,.05,.10])),G(s,-.014),YY,TT,'puerta_'+L,'CRISTAL',o,.006,0)
    panel('Forro puerta '+L,[(-.70,1.42),(.47,1.42),(.47,1.82),(-.70,1.80)],Sf(s,-.052),linsp(-.6,.4,8),ZZ,'puerta_'+L,'INTERIOR',o,.012,.003)
    box('Reposabrazos',(s*.775,-.05,1.62),(.07,.55,.06),'puerta_'+L,'PLASTICO',.014,g='car')
    for y,z in((-.795,1.50),(-.795,1.72)): lathe('Bisagra',[(0,-.045),(.017,-.045),(.017,.045),(0,.045)],(s*(SX(y,z)+.010),y,z),(0,0,1),'chasis','METAL',8,'car')
    # escotilla redonda de la puerta con cierre
    c=S(.10,1.60);u=lambda *P:lathe('Cierre '+L,list(P),c,(s,0,.06),'puerta_'+L,'PLASTICO',18,'car')
    u((.105,-.01),(.105,.014),(.094,.022),(.078,.022),(.074,.010),(0,.008));box('Tapa cierre',c+V((s*.024,.0,.008)),(.030,.090,.135),'puerta_'+L,'CREMA',.012,g='car');box('Maneta '+L,c+V((s*.050,.035,.0)),(.022,.030,.105),'puerta_'+L,'METAL',.007,g='car');tube('Asa escotilla',[c+V((s*.02,-.085,.05)),c+V((s*.055,-.085,.03)),c+V((s*.055,-.085,-.04)),c+V((s*.02,-.085,-.06))],.007,'puerta_'+L,'CROMO',6,'car')
    # cuarto trasero, luna fija y costado que sube hacia la cola
    panel('Cuarto '+L,[(.532,1.36),(.80,1.36),(1.37,1.63)]+[(y,zb(y)+.004) for y in linsp(1.37,.532,10)],S,YY,ZZ,'chasis','PINTURA',o)
    A=[(.532,.008),(1.33,.008),(1.33,.955),(.532,.955)];B=[(.60,.18),(1.20,.18),(1.06,.82),(.60,.82)]
    marco('Marco trasero '+L,A,B,g_,(s,0,.25),'chasis','PINTURA',.02,[.05,.06,.06,.05]);panel('Luna trasera '+L,crece(red(B,[.05,.06,.06,.05])),G(s,-.014),YY,TT,'chasis','CRISTAL',o,.006,0)
    panel('Cola '+L,[(1.382,1.635),(2.0,1.665),(2.56,1.70)]+[(y,zb(y)+.004) for y in linsp(2.56,1.382,14)],S,YY,ZZ,'chasis','PINTURA',o)
    panel('Aleta cabina '+L,[(1.342,.012),(2.56,.012),(2.56,.95),(1.342,.95)],g_,YY,[.25,.5,.75],'chasis','CREMA',o,.02,.004)
    # montante del parabrisas
    P=[g_(YA(t),t) for t in linsp(0,1,9)];tube('Montante '+L,[p+V((-s*.012,-.004,-.004)) for p in P],.026,'chasis','PLASTICO',8,'car')
    # junquillo de cintura: tapa la junta; el tramo de la puerta va con la puerta
    for y0,y1,bb in((-.735,.512,'puerta_'+L),(.540,1.335,'chasis'),(1.350,2.55,'chasis')): tube('Junquillo '+L,[V((s*(w(y)+.002),y,zb(y)+.010)) for y in linsp(y0,y1,13)],.012,bb,'PLASTICO',6,'car')
    # goteron
    tube('Goteron '+L,[RF(s*1.0,y)+V((s*.006,0,.002)) for y in linsp(-.06,2.52,20)],.013,'chasis','PLASTICO',6,'car')
    # forro interior oscuro
    panel('Forro '+L,[(-2.12,1.20),(-1.5,1.16),(-1.2,1.40),(-.80,1.42)]+[(y,zb(y)-.03) for y in linsp(-.80,-2.12,8)],Sf(s,-.04),linsp(-2,-.9,8),ZZ,'chasis','NEGRO',o,.006,0)
    panel('Forro tras '+L,[(.54,1.40),(.80,1.40),(1.36,1.66),(2.50,1.72)]+[(y,zb(y)-.02) for y in linsp(2.50,.54,12)],Sf(s,-.036),linsp(.7,2.4,12),ZZ,'chasis','INTERIOR',o,.006,0)
    # burletes: cierran por dentro las juntas de puerta, techo y cintura
    H=lambda P,n: grid(n,P,.010,'chasis','NEGRO',(-s,0,0),0)
    H([[G(s,-.034)(y,t) for t in linsp(-.02,.99,7)] for y in(.475,.50,.53,.575)],'Burlete B');H([[G(s,-.030)(y,t) for t in(.90,.96,1.0)]+[RF(s*.93,y)+V((0,0,-.034))] for y in linsp(-.06,1.33,14)],'Burlete techo')
    H([[V((s*(w(y)-.060),y,zb(y)+d)) for d in(-.06,-.02,.02,.045)] for y in linsp(.53,1.34,8)],'Burlete cintura')
    # estribo y bajos de puerta
    tube('Talonera '+L,[(s*.70,-.74,1.335),(s*.735,-.60,1.330),(s*.735,.74,1.330),(s*.70,1.38,1.625)],.030,'chasis','CHASIS',8,'car')
    tube('Estribo '+L,[(s*.72,-.42,1.31),(s*.86,-.40,1.10),(s*.86,.30,1.10),(s*.72,.32,1.31)],.018,'chasis','CHASIS',8,'car');box('Pisa',(s*.86,-.05,1.118),(.10,.60,.014),'chasis','METAL',.004,g='car')
    # salida de aire de la aleta y toma
    c=S(-1.42,1.50)
    for i in range(4): box('Branquia '+L,S(-1.02+i*.050,1.60)+V((s*.006,0,0)),(.026,.016,.15),'chasis','PLASTICO',.005,M.Rotation(.25,4,'X'),g='car')
    lathe('Toma lateral',[(.058,-.01),(.058,.012),(.048,.018),(.040,.010),(.036,-.006),(0,-.006)],S(-1.62,1.44),(s,-.1,0),'chasis','CROMO',16,'car')
    box('Intermitente '+L,S(-2.05,1.44)+V((s*.004,0,0)),(.022,.10,.035),'chasis','AMBAR',.005,g='car')
# capo
P=[(u,0) for u in linsp(-.985,.985,21)]+[(u,1) for u in linsp(.985,-.985,21)]
panel('Capo',P,CAP,UU,QQ,'capo','PINTURA',(0,0,1),.022,.006)
T=M.Rotation(-.10,4,'X')
for s in(-1,1):
    for i in range(5): p=CAP(s*.66,.62+i*.055);box('Rejilla capo',p+V((0,0,.006)),(.20,.036,.018),'capo','PLASTICO',.005,M.Rotation(.45,4,'X')@M.Rotation(s*.07,4,'Y'),g='car')
    p=CAP(s*.80,.10);tube('Asidero capo',[p+V((0,0,-.01)),p+V((0,.02,.045)),p+V((0,.16,.055)),p+V((0,.18,.0))],.009,'capo','CROMO',6,'car')
    p=CAP(s*.24,.70);lathe('Cierre rapido',[(.030,-.004),(.030,.008),(.022,.012),(.010,.012),(.010,.020),(0,.021)],CAP(s*.90,.07),(0,-.1,1),'capo','CROMO',12,'car')
# toma de aire del capo (crema, como el techo)
c=CAP(0,.55);G1=[]
for q,h in((.36,.0),(.365,.050),(.40,.068),(.52,.066),(.66,.045),(.80,.010),(.84,-.004)):
    G1.append([CAP(u*(.36-.05*q),q)+V((0,0,h*(1-abs(u)**5)+(.003 if h>0 else -.004))) for u in linsp(-1,1,15)])
grid('Toma capo',G1[1:],.014,'capo','CREMA',(0,0,1),0);box('Boca toma',CAP(0,.375)+V((0,.012,.026)),(.38,.02,.050),'capo','NEGRO',0,g='car')
for i in range(5): box('Lama toma',CAP(0,.365)+V((-.14+i*.07,.0,.028)),(.010,.03,.052),'capo','METAL',.003,g='car')
# morro: del contorno del cuerpo a la boca
ZN=1.17
def contorno(o=0):
    C=[CAP(u*.985,0) for u in linsp(-1,1,21)];C+=[V((SX(-2.20,z),-2.20,z)) for z in linsp(zb(-2.2)-.03,ZN+.03,7)]
    C+=[V((u*SX(-2.20,ZN)*.97,-2.20-.12*cr(u),ZN)) for u in linsp(1,-1,15)];return C+[V((-SX(-2.20,z),-2.20,z)) for z in linsp(ZN+.03,zb(-2.2)-.03,7)]
C0=contorno();cz=1.385
def esc(kx,kz,dy): return [V((p.x*kx,p.y+dy,cz+(p.z-cz)*kz)) for p in C0]
vueltas('Morro',[esc(1,1,.0),esc(.997,.992,-.020),esc(.975,.965,-.040),esc(.93,.90,-.050),esc(.885,.80,-.046),esc(.865,.765,-.030),esc(.855,.75,.09)],.012,'chasis','PINTURA',(0,-1,0),0,36)
box('Fondo morro',(0,-2.13,1.39),(1.12,.02,.42),'chasis','NEGRO',0,g='car')
for i in range(4): box('Lama parrilla',(0,-2.255+.004*i,1.532-i*.042),(.92-.015*i,.050,.014),'chasis','PLASTICO',.004,M.Rotation(.35,4,'X'),g='car')
for x in(-.30,-.10,.10,.30): box('Poste parrilla',(x,-2.245,1.47),(.016,.05,.17),'chasis','CROMO',.004,g='car')
# paravientos (cowl), parabrisas y limpias
grid('Cowl',[[(lambda a,b:a.lerp(b,k)+V((0,0,-.016 if 0<k<1 else -.008)))(CAP(u*.99,1.0),WS(u,0)) for u in linsp(-1,1,21)] for k in(.10,.5,1)],.016,'chasis','PLASTICO',(0,0,1),0)
P=red([(-.93,.05),(.93,.05),(.92,.955),(-.92,.955)],[.05,.05,.08,.08]);A=[(-.985,.0),(.985,.0),(.985,.995),(-.985,.995)]
marco('Marco parabrisas',A,[(-.93,.05),(.93,.05),(.92,.955),(-.92,.955)],WS,(0,-1,.6),'chasis','PLASTICO',.01,[.05,.05,.08,.08],.02,.006)
panel('Parabrisas',crece(P,.012),lambda u,t:WS(u,t)+V((0,.008,-.010)),linsp(-.9,.9,15),linsp(.1,.9,7),'chasis','CRISTAL',(0,-1,.6),.006,0)
for s in(-.50,.12): a=WS(s,.0)+V((0,-.02,.012));tube('Limpia brazo',[a,WS(s+.20,.22)+V((0,-.022,.022)),WS(s+.32,.36)+V((0,-.012,.016))],.008,'chasis','NEGRO',5,'car');tube('Limpia goma',[WS(s+.12,.16)+V((0,-.010,.012)),WS(s+.32,.36)+V((0,-.010,.012)),WS(s+.46,.60)+V((0,-.010,.012))],.006,'chasis','NEGRO',5,'car')
# techo y tapa trasera (porton)
def techo(n,y0,y1,k,bone,m='CREMA'): grid(n,[[RF(u*.992,(y0(u) if callable(y0) else y0)*(1-i/k)+y1*i/k) for u in linsp(-1,1,25)] for i in range(k+1)],.024,bone,m,(0,0,1),.005)
techo('Techo delantero',lambda u:yt(u)+.004,.525,8,'chasis');techo('Techo trasero',.533,1.335,9,'chasis');techo('Tapa trasera',1.345,2.545,12,'porton')
for s in(-1,1):
    tube('Nervio tapa',[RF(s*.42,y)+V((0,0,.010)) for y in linsp(1.45,2.45,9)],.014,'porton','PLASTICO',6,'car')
    p=RF(s*.80,2.46);box('Cierre tapa',p+V((0,0,.012)),(.05,.09,.026),'porton','METAL',.007,g='car')
tube('Asa tapa',[RF(-.16,2.44)+V((0,0,.0)),RF(-.16,2.44)+V((0,0,.05)),RF(.16,2.44)+V((0,0,.05)),RF(.16,2.44)],.011,'porton','CROMO',6,'car')
for i in range(5): box('Lama motor',RF(0,1.62+i*.10)+V((0,0,.010)),(.40,.060,.020),'porton','PLASTICO',.006,M.Rotation(-.32,4,'X'),g='car')
# cola: seccion trasera cerrada
def cola(y):
    zf=1.70;C=[RF(u*.992,y) for u in linsp(-1,1,21)]+[G(1)(y,t) for t in(.7,.3)]+[V((SX(y,z),y,z)) for z in linsp(zb(y)-.01,zf+.02,6)]
    return C+[V((u*SX(y,zf)*.97,y,zf)) for u in linsp(1,-1,13)]+[V((-SX(y,z),y,z)) for z in linsp(zf+.02,zb(y)-.01,6)]+[G(-1)(y,t) for t in(.3,.7)]
Q=cola(2.565);cz2=1.86;ec=lambda kx,kz,d:[V((p.x*kx,p.y+d*(1-.35*(p.x/.62)**2),cz2+(p.z-cz2)*kz)) for p in Q]
vueltas('Cierre cola',[ec(1,1,0),ec(.995,.985,.045),ec(.965,.93,.10),ec(.90,.84,.135),ec(.84,.76,.14),ec(.82,.73,.11),ec(.81,.72,.03)],.012,'chasis','PINTURA',(0,1,0),0,36)
box('Fondo cola',(0,2.60,1.86),(1.0,.02,.25),'chasis','NEGRO',0,g='car')
for s in(-1,1):
    lathe('Piloto cuerpo',[(.080,-.05),(.082,.030),(.072,.040),(.062,.036),(.060,.015)],(s*.36,2.66,1.86),(s*.15,1,0),'chasis','PLASTICO',18,'car');lathe('Piloto',[(.061,.012),(.056,.030),(.030,.040),(0,.043)],(s*.36,2.66,1.86),(s*.15,1,0),'chasis','PILOTO',18,'car')
    box('Ambar tras',(s*.235,2.69,1.86),(.045,.03,.10),'chasis','AMBAR',.006,g='car')
equipo('Caja matricula',(0,2.68,1.86),(.34,.06,.15),'chasis','PLASTICO','car',car='y')
# bastidor de la cola con mangueras naranjas y cofre ocre
for s in(-1,1):
    y0=1.86;equipo('Cofre lateral',(s*(SX(y0,1.865)+.040),y0,1.865),(.10,.34,.16),'chasis','OCRE' if s>0 else 'CREMA','car',car='x' if s>0 else '-x')
    for i in range(3):
        y=2.20+i*.075;P=[(s*(SX(y,1.72)-.02),y,1.735),(s*(SX(y,1.75)+.055),y,1.76),(s*(SX(y,1.9)+.065),y,1.90),(s*(wr(y)+.04),y,zre(y)+.015),(s*(wr(y)-.09),y,zre(y)+.035)];tube('Aro cola',suave(P,12),.016 if i else .022,'chasis','NARANJA' if i else 'PLASTICO',8,'car')
    tube('Defensa cola',[(s*.58,2.50,1.70),(s*.60,2.74,1.70),(s*.60,2.79,1.80),(s*.52,2.74,2.0),(s*.50,2.50,2.02)],.018,'chasis','CHASIS',8,'car')
for z in(1.70,1.99): tube('Defensa trav',[(-.59 if z<1.8 else -.52,2.745,z),(.59 if z<1.8 else .52,2.745,z)],.018,'chasis','CHASIS',8,'car')
bote('Botella cola',(-.02,2.80,1.70),(1,0,0),.62,.062,'chasis','ROJO','car')
# suelo de la cola y mamparas
box('Suelo cola',(0,1.96,1.70),(1.28,1.22,.022),'chasis','INTERIOR',.004,g='car');add('Mampara',[(p.x*.965,y,1.86+(p.z-1.86)*.93) for y in(1.350,1.372) for p in cola(1.36)],[tuple(range(len(cola(1.36)))),tuple(range(len(cola(1.36)),2*len(cola(1.36))))]+[(i,(i+1)%len(cola(1.36)),(i+1)%len(cola(1.36))+len(cola(1.36)),i+len(cola(1.36))) for i in range(len(cola(1.36)))],'chasis','INTERIOR',0,g='car');box('Cierre rampa',(0,1.08,1.51),(1.46,.62,.02),'chasis','INTERIOR',.003,M.Rotation(.42,4,'X'),g='car')
equipo('Grupo electrico',(-.24,1.78,1.83),(.42,.50,.22),'chasis','METAL','car');bote('Tanque aire',(.32,1.86,1.80),(0,1,0),.72,.085,'chasis','CREMA','car');bote('Tanque aire 2',(.32,1.86,1.96),(0,1,0),.60,.060,'chasis','ROJO','car')
flex('Manguera grupo',[(-.06,1.60,1.92),(.08,1.55,1.96),(.18,1.56,1.90),(.24,1.60,1.82)],.018,'chasis','NEGRO',g='car');equipo('Baterias',(-.18,2.28,1.80),(.56,.28,.18),'chasis','PLASTICO','car')
# interior
box('Suelo cabina',(0,.02,1.375),(1.48,1.58,.026),'chasis','INTERIOR',.004,g='car');box('Cortafuegos',(0,-.80,1.60),(1.58,.024,.46),'chasis','INTERIOR',.004,g='car')
G2=[[(x*(w(y)-.06),y,z+.018*(1-abs(x)**3)) for x in linsp(-1,1,13)] for y,z in((-.76,1.80),(-.62,1.83),(-.50,1.845),(-.44,1.83),(-.42,1.78),(-.43,1.66),(-.52,1.60))]
CI=[(WS(x*.95,.05)+V((0,.010,-.022)),V((x*(w(-.76)-.05),-.752,1.806+.018*(1-abs(x)**3)))) for x in linsp(-1,1,17)]     # cierra el hueco entre el salpicadero y la luna
grid('Cierre salpicadero',[[p+(q-p)*k for p,q in CI] for k in(0,.5,1)],.008,'chasis','PLASTICO',(0,.6,1),0)
grid('Salpicadero',G2,.014,'chasis','PLASTICO',(0,.4,1),0)
box('Cuadro',(.38,-.43,1.865),(.32,.12,.075),'chasis','PLASTICO',.016,g='car');box('Pantalla cuadro',(.38,-.366,1.866),(.27,.01,.05),'chasis','PANTALLA',.002,g='car');box('Pantalla',(-.02,-.405,1.755),(.24,.02,.12),'chasis','PANTALLA',.004,g='car')
for i in range(8): lathe('Mando',[(.010,0),(.010,.016),(0,.018)],(-.60+i%4*.07,-.424,1.77-.05*(i//4)),(0,1,0),'chasis','CROMO',8,'car')
box('Consola',(0,.02,1.47),(.22,.90,.17),'chasis','PLASTICO',.024,g='car');equipo('Radio',(0,-.24,1.59),(.18,.20,.07),'chasis','METAL','car')
for x in(-.045,.045): tube('Palanca',[(x,-.02,1.55),(x,.02,1.70)],.009,'chasis','CROMO',6,'car');lathe('Pomo',[(0,-.028),(.022,-.012),(.022,.012),(0,.028)],(x,.022,1.715),(0,0,1),'chasis','ROJO' if x>0 else 'NEGRO',8,'car')
for s in(-1,1):
    box('Base asiento',(s*.38,.20,1.43),(.34,.40,.10),'chasis','CHASIS',.01,g='car');box('Asiento',(s*.38,.16,1.53),(.46,.50,.13),'chasis','ASIENTO',.045,M.Rotation(.08,4,'X'),g='car');box('Respaldo',(s*.38,.46,1.80),(.45,.13,.52),'chasis','ASIENTO',.045,M.Rotation(-.22,4,'X'),(.82,1),g='car');box('Cabecero',(s*.38,.55,2.105),(.25,.09,.12),'chasis','ASIENTO',.035,M.Rotation(-.2,4,'X'),g='car')
    for q in(-.09,.09): box('Arnes',(s*.38+q,.385,1.80),(.045,.012,.46),'chasis','ROJO',.003,M.Rotation(-.22,4,'X'),g='car')
    box('Petate',(s*.40,1.02,1.70),(.42,.34,.34),'chasis','ASIENTO',.06,g='car')
bote('Oxigeno',(0,.98,1.66),(0,0,1),.50,.075,'chasis','OCRE','car')
for y in(.56,): tube('Arco interior',[(-.70,y,1.40),(-.76,y,1.86),(-.62,y,2.22),(.62,y,2.22),(.76,y,1.86),(.70,y,1.40)],.022,'chasis','CHASIS',8,'car')
tilt=M.Rotation(.50,4,'X');c=V((.38,-.24,1.79));ax=(tilt@V((0,1,0)))
ring('Volante',c,ax,.165,.015,'volante','NEGRO')
for a in(0,2.1,4.2): u=V((1,0,0));q=ax.cross(u);tube('Radio vol',[c,c+(u*math.cos(a)+q*math.sin(a))*.16],.011,'volante','CROMO',5,'car')
lathe('Centro volante',[(0,-.012),(.036,-.010),(.036,.012),(0,.016)],c,ax,'volante','PLASTICO',12,'car');tube('Columna',[c,c-ax*.26],.02,'chasis','PLASTICO',6,'car')
# focos-capsula sobre el montante y retrovisores
for s in(-1,1):
    p=V((s*.985,-.70,1.97));b=S=Sf(s)(-.80,1.78)
    tube('Brazo capsula',[b,V((s*.95,-.74,1.82)),p+V((0,0,-.08))],.016,'chasis','METAL',8,'car');tube('Tirante capsula',[G(s)(-.55,.12),p+V((-s*.05,.05,-.02))],.010,'chasis','CROMO',6,'car')
    lathe('Capsula',[(0,-.145),(.035,-.140),(.068,-.112),(.086,-.065),(.092,-.01),(.092,.055),(.086,.066)],p,(0,-1,0),'chasis','CREMA',20,'car',50);lathe('Capsula aro',[(.093,.040),(.099,.044),(.099,.078),(.088,.086),(.080,.080),(.078,.060)],p,(0,-1,0),'chasis','CROMO',20,'car');lathe('Capsula lente',[(.080,.066),(.060,.080),(.030,.086),(0,.088)],p,(0,-1,0),'chasis','FARO',20,'car')
    box('Visera capsula',p+V((0,-.085,.092)),(.13,.07,.010),'chasis','PLASTICO',.003,M.Rotation(.12,4,'X'),g='car')
    tube('Brazo espejo',[p+V((s*.05,.02,.06)),p+V((s*.09,.03,.15)),p+V((s*.09,.03,.19))],.009,'chasis','CROMO',6,'car');box('Espejo',p+V((s*.09,.03,.235)),(.17,.045,.10),'chasis','PLASTICO',.016,g='car');box('Luna espejo',p+V((s*.09,.054,.235)),(.145,.006,.078),'chasis','CROMO',0,g='car')
# ================ baca
zr=lambda x,y:RF(x/wr(y),y).z
for s in(-1,1):
    tube('Baca larguero '+str(s),[(s*.52,.02,zr(.52,.02)),(s*.52,.0,2.43),(s*.52,1.20,2.43),(s*.52,1.24,zr(.52,1.24))],.017,'chasis','CHASIS',8,'car');tube('Baca bajo',[(s*.52,.03,2.375),(s*.52,1.20,2.375)],.011,'chasis','COBRE',6,'car')
    for y in(.40,.80): tube('Baca pie',[(s*.52,y,zr(.52,y)-.01),(s*.52,y,2.43)],.013,'chasis','CHASIS',8,'car')
    lathe('Rotula baca',[(0,-.03),(.030,-.022),(.036,0),(.030,.022),(0,.03)],(s*.52,.0,2.43),(1,0,0),'chasis','METAL',12,'car')
for y in(.0,.22,.44,.66,.88,1.10,1.20): tube('Baca travesano',[(-.52,y,2.43),(.52,y,2.43)],.013,'chasis','CHASIS',8,'car')
tube('Tubo cobre baca',[(-.36,-.03,2.455),(-.36,.9,2.455),(-.20,1.12,2.455),(.40,1.12,2.455)],.014,'chasis','COBRE',8,'car');flex('Cable baca',[(.40,-.02,2.46),(.30,.25,2.47),(.42,.55,2.465),(.30,.85,2.47),(.36,1.05,2.46)],.017,'chasis',g='car')
for x,k in((-.40,'FARO'),(-.24,'FARO'),(.42,'FARO')):
    lathe('Foco baca',[(0,-.07),(.040,-.062),(.056,-.03),(.058,.025),(.050,.032),(.046,.020)],(x,-.06,2.462),(0,-1,.02),'chasis','CREMA' if x>0 else 'CROMO',14,'car');lathe('Foco baca lente',[(.047,.018),(.030,.028),(0,.032)],(x,-.06,2.462),(0,-1,.02),'chasis',k,14,'car')
box('Barra LED',(.09,-.045,2.462),(.42,.06,.055),'chasis','PLASTICO',.010,g='car')
for i in range(5): box('LED',(-.07+i*.080,-.078,2.462),(.066,.010,.036),'chasis','FARO',0,g='car')
equipo('Cofre baca',(-.10,.34,2.485),(.34,.30,.085),'chasis','OCRE','car');equipo('Antena plana',(.12,.78,2.475),(.36,.26,.06),'chasis','CREMA','car');bote('Rollo baca',(-.30,.80,2.49),(0,1,0),.34,.050,'chasis','ASIENTO','car','NEGRO')
lathe('Carrete baca',[(0,-.05),(.070,-.05),(.070,-.042),(.040,-.040),(.040,.040),(.070,.042),(.070,.05),(0,.05)],(.10,.56,2.51),(1,0,0),'chasis','COBRE',14,'car')
# antenas: cada una con su hueso
ANT=[('antena_1',(.46,.10,2.44),1.22),('antena_2',(-.46,.30,2.44),.62),('antena_3',(.40,1.72,None),.70),('antena_4',(-.38,2.05,None),1.35),('antena_5',(.46,2.22,None),.85)]
ANT=[(n,(x,y,z if z else zr(x,y)),h) for n,(x,y,z),h in ANT]
for n,p,h in ANT:
    b='chasis' if n<'antena_3' else 'porton'
    lathe('Base '+n,[(0,-.01),(.034,-.008),(.034,.012),(.022,.020),(.018,.050),(.024,.054),(.024,.066),(0,.068)],p,(0,0,1),b,'PLASTICO',12,'car');p=V(p)+V((0,0,.06))
    P=[p+V((.011*math.cos(i*1.5708),.011*math.sin(i*1.5708),i*.0028)) for i in range(29)];tube('Muelle '+n,P,.0035,n,'CROMO',5,'car');tube('Varilla '+n,[p,p+V((0,0,h*.35)),p+V((0,.004,h*.7)),p+V((0,.012,h))],[.006,.005,.004,.0025],n,'NEGRO',6,'car')
    lathe('Anillo '+n,[(0,-.02),(.010,-.018),(.010,.018),(0,.02)],p+V((0,0,h*.35)),(0,0,1),n,'COBRE',8,'car')
equipo('Radio cola',(-.10,2.30,zr(-.10,2.30)+.045),(.24,.18,.08),'porton','METAL','car');lathe('Domo',[(.060,-.01),(.060,.03),(.052,.060),(.030,.082),(0,.090)],(.17,2.28,zr(.17,2.28)),(0,0,1),'porton','CREMA',16,'car')
# ================ mecanica: bastidor
def viga(n,P,a,b,bone,m='CHASIS',g='mec'):
    for (x0,y0,z0),(x1,y1,z1) in zip(P,P[1:]): add(n,[(x+dx,y,z+dz) for x,y,z in((x0,y0,z0),(x1,y1,z1)) for dx in(-a,a) for dz in(-b,b)],[(0,1,3,2),(4,5,7,6),(0,1,5,4),(2,3,7,6),(0,2,6,4),(1,3,7,5)],bone,m,.008,g=g)
for s in(-1,1):
    viga('Larguero',[(s*.42,-2.26,1.13),(s*.42,-1.15,1.13),(s*.42,-.95,1.14),(s*.42,.92,1.14),(s*.42,1.36,1.58),(s*.42,2.56,1.62)],.034,.055,'chasis')
    for y in linsp(-.8,.8,5): lathe('Aligerado',[(.026,-.004),(.026,.006),(.016,.008),(.014,-.002),(0,-.002)],(s*.454,y,1.14),(s,0,0),'chasis','NEGRO',10)
    tube('Diagonal',[(s*.42,.40,1.12),(s*.42,1.10,1.02),(s*.42,1.62,1.56)],.026,'chasis','CHASIS',8)
    tube('Poste cabina',[(s*.42,-.70,1.16),(s*.62,-.70,1.35)],.026,'chasis','CHASIS',8);tube('Poste cabina',[(s*.42,.60,1.16),(s*.62,.62,1.35)],.026,'chasis','CHASIS',8)
for y,z in((-2.22,1.13),(-1.12,1.09),(-.52,1.12),(.32,1.12),(.90,1.13),(1.42,1.59),(2.50,1.62)): tube('Travesano',[(-.42,y,z),(.42,y,z)],.034,'chasis','CHASIS',8)
for y0 in(AF,AR):
    h=1.46 if y0<0 else 1.56
    for s in(-1,1):
        if y0<0: tube('Torreta',[(s*.42,y0-.22,1.15),(s*.50,y0-.03,h),(s*.42,y0+.20,1.15)],.026,'chasis','CHASIS',8)
        else: tube('Torreta',[(s*.42,y0-.10,1.58),(s*.52,y0,h)],.030,'chasis','CHASIS',8)
# motor bajo el capo
box('Bloque',(0,-1.52,1.33),(.38,.72,.28),'chasis','METAL',.024)
for s in(-1,1):
    TT_=M.Rotation(s*.55,4,'Y');box('Culata',(s*.155,-1.52,1.50),(.17,.68,.11),'chasis','METAL',.02,TT_);box('Tapa culata',(s*.190,-1.52,1.560),(.12,.64,.040),'chasis','COBRE',.014,TT_)
    for i in range(4): tube('Colector',[(s*.22,-1.78+i*.17,1.46),(s*.32,-1.77+i*.165,1.42),(s*.34,-1.68+i*.11,1.28),(s*.31,-1.40,1.16)],.019,'chasis','COBRE',7)
    for i in range(4): tube('Trompeta',[(s*.10,-1.76+i*.16,1.56),(s*.055,-1.76+i*.16,1.66)],.022,'chasis','CROMO',8)
lathe('Turbina',[(0,-.05),(.055,-.048),(.10,-.03),(.112,0),(.10,.032),(.050,.050),(.046,.090),(0,.09)],(0,-1.98,1.47),(0,1,0),'chasis','CROMO',18);box('Pleno',(0,-1.52,1.685),(.20,.66,.06),'chasis','PLASTICO',.02)
box('Radiador',(0,-2.10,1.38),(.94,.05,.36),'chasis','METAL',.006);lathe('Ventilador',[(0,0),(.16,0),(.16,.03),(0,.03)],(0,-2.06,1.36),(0,1,0),'chasis','NEGRO',16)
box('Cambio',(0,-.92,1.20),(.28,.52,.24),'chasis','METAL',.03,M(),(.8,.95));box('Transfer',(-.07,-.02,1.02),(.40,.42,.24),'chasis','METAL',.03);lathe('Union cambio',[(0,0),(.07,0),(.07,.46),(0,.46)],(0,-.68,1.13),(0,1,-.12),'chasis','METAL',12);box('Protector',(-.07,-.02,.898),(.48,.50,.020),'chasis','CROMO',.004)
# ---- morro mecanico: faros, mangueras, carrete, cabrestante
viga('Travesa morro',[(-.62,-2.36,1.06),(.62,-2.36,1.06)],.0,.0,'chasis') if 0 else box('Travesa morro',(0,-2.36,1.03),(1.18,.09,.10),'chasis','CHASIS',.016)
for s in(-1,1):
    tube('Brazo morro',[(s*.42,-2.20,1.12),(s*.42,-2.33,1.06)],.040,'chasis','CHASIS',8);box('Placa morro',(s*.54,-2.39,1.03),(.12,.05,.17),'chasis','METAL',.012);ring('Argolla',(s*.54,-2.455,.985),(1,0,0),.038,.012,'chasis','OCRE',14,7,'mec')
    p=V((s*.27,-2.50,1.225));d=V((s*.08,-1,-.02))
    lathe('Faro casco',[(0,-.150),(.045,-.142),(.085,-.105),(.104,-.050),(.108,.0),(.108,.030)],p,d,'chasis','CROMO',24,'mec',50);lathe('Faro aro',[(.109,.012),(.119,.016),(.119,.046),(.108,.056),(.098,.050),(.094,.030)],p,d,'chasis','METAL',24);lathe('Faro reflector',[(.096,.034),(.080,.012),(.045,-.002),(.036,-.002)],p,d,'chasis','CROMO',24);lathe('Faro lente',[(.040,-.006),(.040,.022),(.026,.034),(0,.038)],p,d,'chasis','FARO',18);lathe('Faro anillo',[(.093,.030),(.088,.040),(.076,.040),(.073,.028)],p,d,'chasis','LUZ',24)
    q=d.normalized();u=V((1,s*.08,0)).normalized()
    for a in(-1,1): tube('Reja faro',[p+q*.045+u*(a*.036)+V((0,0,.106)),p+q*.066+u*(a*.036),p+q*.045+u*(a*.036)-V((0,0,.106))],.005,'chasis','METAL',6)
    tube('Soporte faro',[p+V((0,.06,-.09)),p+V((0,.10,-.15))],.022,'chasis','METAL',8)
    for j,(dx,m) in enumerate(((.0,'NEGRO'),(.075,'COBRE'),(-.075,'NEGRO'))): flex('Manguera faro',[(s*(.27+dx),-2.17,1.46+.02*j),(s*(.27+dx),-2.36,1.485+.015*j),(s*(.27+dx*.9),-2.47,1.41+.01*j),(s*(.27+dx*.8),-2.44,1.29)],.024 if j else .030,'chasis',m)
    flex('Manguera baja',[(s*.42,-2.17,1.34),(s*.52,-2.36,1.36),(s*.56,-2.44,1.24),(s*.50,-2.40,1.10)],.026,'chasis','NEGRO');cano('Cano morro',[(s*.16,-2.20,1.30),(s*.12,-2.42,1.28),(s*.12,-2.44,1.12),(s*.20,-2.40,1.06)],.016,'chasis')
    tube('Defensa morro',[(s*.565,-2.35,1.08),(s*.58,-2.53,1.08),(s*.53,-2.60,1.07),(0,-2.62,1.07)],.024,'chasis','CHASIS',8);tube('Defensa morro baja',[(s*.52,-2.36,.98),(s*.46,-2.56,.965),(0,-2.60,.965)],.018,'chasis','CHASIS',8)
    for x in(.14,.40): tube('Montante defensa',[(s*x,-2.605,1.07),(s*x,-2.585,.965)],.014,'chasis','CHASIS',7)
lathe('Carrete',[(0,-.07),(.104,-.07),(.108,-.060),(.104,-.050),(.070,-.046),(.070,.046),(.104,.050),(.108,.060),(.104,.070),(.060,.072),(.054,.090),(.024,.094),(.024,.112),(0,.114)],(.500,-2.475,1.19),(.25,-1,0),'chasis','COBRE',26);lathe('Carrete cable',[(.071,-.045),(.090,-.043),(.090,.043),(.071,.045)],(.500,-2.475,1.19),(.25,-1,0),'chasis','NEGRO',26)
bote('Botella morro',(-.52,-2.45,1.19),(0,0,1),.24,.056,'chasis','OCRE')
lathe('Cabrestante',[(0,-.15),(.072,-.15),(.072,-.135),(.046,-.13),(.046,.13),(.072,.135),(.072,.15),(0,.15)],(0,-2.46,1.13),(1,0,0),'chasis','METAL',16);box('Motor cabrestante',(.0,-2.40,1.21),(.20,.10,.08),'chasis','NEGRO',.018);box('Guia cable',(0,-2.545,1.07),(.20,.03,.07),'chasis','CROMO',.010)
for i in range(5): box('Bloque valvulas',(-.10+i*.05,-2.36,1.335),(.040,.08,.070),'chasis','METAL' if i%2 else 'COBRE',.008);lathe('Valvula',[(.010,0),(.010,.03),(.016,.032),(.016,.046),(0,.048)],(-.10+i*.05,-2.36,1.37),(0,0,1),'chasis','CROMO',8)
# ---- flancos: bombas, tanques y canos entre la talonera y el bastidor
for s in(-1,1):
    X=lambda x:s*x
    bote('Tanque flanco',(X(.60),-.38,1.17),(0,1,0),.46,.098,'chasis','CROMO' if s>0 else 'OCRE');bote('Acumulador',(X(.60),.10,1.20),(0,1,0),.36,.062,'chasis','COBRE')
    equipo('Bomba',(X(.60),.50,1.17),(.20,.26,.20),'chasis','METAL',car='x' if s>0 else '-x');lathe('Polea bomba',[(0,0),(.075,0),(.078,.010),(.066,.018),(.078,.026),(.075,.036),(.024,.040),(.020,.060),(0,.062)],(X(.70),.50,1.17),(s,0,0),'chasis','COBRE',18)
    bote('Filtro',(X(.60),.80,1.22),(0,0,1),.24,.058,'chasis','CREMA' if s>0 else 'ROJO');bote('Filtro b',(X(.60),.95,1.28),(0,0,1),.22,.050,'chasis','METAL')
    for j in range(3): cano('Cano flanco',[(X(.52+.035*j),-.62,1.24+.02*j),(X(.66+.02*j),-.52,1.285),(X(.68+.02*j),.28+.05*j,1.290-.012*j),(X(.62),.44+.04*j,1.255)],.013,'chasis',('COBRE','CROMO','COBRE')[j])
    flex('Manguera flanco',[(X(.60),.62,1.14),(X(.72),.74,1.08),(X(.66),.92,1.08),(X(.60),.95,1.19)],.022,'chasis');flex('Manguera flanco 2',[(X(.58),-.62,1.14),(X(.66),-.74,1.10),(X(.62),-.84,1.22),(X(.48),-.86,1.30)],.024,'chasis','NEGRO');flex('Manguera subida',[(X(.62),1.02,1.34),(X(.66),1.14,1.42),(X(.62),1.30,1.52),(X(.50),1.46,1.58)],.024,'chasis','ROJO' if s>0 else 'NEGRO')
    cano('Escape',[(X(.31),-1.40,1.16),(X(.30),-1.10,1.06),(X(.28),-.30,1.00),(X(.28),.70,1.02),(X(.30),1.10,1.30),(X(.30),1.36,1.50)],.030,'chasis','COBRE');lathe('Silenciador',[(0,0),(.050,.004),(.074,.03),(.074,.40),(.050,.43),(0,.434)],(X(.30),.38,1.01),(0,1,0),'chasis','CROMO',16)
    # panza de la cola
    equipo('Caja panza',(X(.60),1.50,1.60),(.16,.22,.12),'chasis','PLASTICO',car='-z');bote('Botella panza',(X(.23),2.16,1.585),(0,1,0),.60,.066,'chasis','CROMO' if s<0 else 'OCRE')
    for j in range(3): cano('Cano panza',[(X(.30+.05*j),1.52,1.60),(X(.52+.03*j),1.66,1.64),(X(.52+.03*j),2.34-.06*j,1.655),(X(.36),2.46,1.64)],.012,'chasis',('CROMO','COBRE','NEGRO')[j])
    lathe('Tobera',[(.040,-.14),(.040,.0),(.052,.06),(.058,.13),(.052,.13),(.044,.05),(0,.03)],(X(.13),2.62,1.585),(0,1,-.05),'chasis','COBRE',18)
lathe('Baliza',[(0,-.05),(.026,-.045),(.032,-.01),(.032,.03),(.016,.05),(0,.052)],(.60,1.34,1.50),(0,0,1),'chasis','ROJO',12)
box('Deposito',(0,.66,1.20),(.42,.50,.22),'chasis','PLASTICO',.03);box('Placa panza',(0,1.98,1.655),(1.10,1.0,.014),'chasis','CHASIS',.003)
# ---- segunda capa de flancos: colector, intercooler, mazos y herrajes
for s in(-1,1):
    X=lambda x:s*x
    for j in range(4): tube('Colector tras',[(X(.50),1.02+.075*j,1.42+.03*j),(X(.66),1.05+.075*j,1.36+.03*j),(X(.70),1.12+.07*j,1.24+.02*j),(X(.60),1.30+.03*j,1.17+.01*j),(X(.44),1.40,1.20)],.024,'chasis','COBRE' if j%2 else 'CROMO',8)
    equipo('Intercooler',(X(.61),-.60,1.24),(.18,.16,.17),'chasis','METAL',car='x' if s>0 else '-x')
    for j in range(6): box('Aleta intercooler',(X(.615),-.665+j*.026,1.335),(.17,.008,.030),'chasis','CROMO',0)
    flex('Mazo 1',[(X(.46),-1.10,1.20),(X(.58),-.96,1.16),(X(.60),-.80,1.20),(X(.62),-.68,1.24)],.030,'chasis','NEGRO');flex('Mazo 2',[(X(.40),-1.20,1.26),(X(.54),-1.02,1.26),(X(.56),-.86,1.29),(X(.50),-.70,1.31)],.020,'chasis','COBRE')
    bote('Botella vertical',(X(.49),-.96,1.20),(0,0,1),.26,.050,'chasis','OCRE' if s<0 else 'ROJO');bote('Secador',(X(.56),1.26,1.34),(0,.6,.8),.28,.052,'chasis','CROMO')
    cano('Cano bajo',[(X(.50),-.70,1.10),(X(.56),-.40,1.045),(X(.56),.40,1.045),(X(.50),.86,1.10)],.020,'chasis','CROMO');flex('Cable bajo',[(X(.50),-.60,1.08),(X(.62),-.10,1.050),(X(.60),.45,1.055),(X(.52),.98,1.13)],.014,'chasis','ROJO',.013)
    for j,y in enumerate((-.30,.02,.34,.66)): box('Abrazadera',(X(.50),y,1.215),(.16,.035,.030),'chasis','METAL',.006);lathe('Perno',[(.013,0),(.013,.012),(0,.014)],(X(.72),y,1.330),(s,0,0),'chasis','CROMO',6)
    # costado: asidero de techo, argolla de izado, regleta de conectores, manguera sobre la cola
    a=RF(s*.985,.62);tube('Asidero cola',[G(s)(1.40,.30),G(s,.05)(1.43,.32),G(s,.05)(1.60,.32),G(s)(1.63,.30)],.010,'chasis','CROMO',6,'car')
    p=Sf(s)(1.52,1.76);box('Regleta',p+V((s*.010,0,0)),(.030,.18,.055),'chasis','PLASTICO',.006,g='car')
    for j in range(3): lathe('Conector',[(.018,0),(.018,.018),(.012,.020),(.012,.012),(0,.012)],p+V((s*.024,-.055+j*.055,0)),(s,0,0),'chasis',('COBRE','CROMO','ROJO')[j],10,'car')
    flex('Manguera cola',[p+V((s*.035,.0,0)),p+V((s*.085,.035,-.025)),p+V((s*.075,.115,.02)),p+V((s*.035,.180,.085))],.014,'chasis','NEGRO',.014,'car')
    p=Sf(s)(-1.86,1.53);lathe('Tapa carga',[(.050,-.004),(.050,.010),(.042,.016),(0,.016)],p,(s,-.05,.05),'chasis','CREMA',16,'car')
# ================ ejes de portales, brazos, amortiguadores
AN={};KP=.79
for t,y0,d in(('F',AF,1),('R',AR,-1)):
    e='eje_'+t;px=-.14;z1=R+.075
    lathe('Tubo eje',[(0,-.68),(.060,-.68),(.060,-.60),(.052,-.56),(.056,-.30),(.072,-.22),(.072,.0),(.060,.18),(.052,.30),(.052,.56),(.060,.60),(.060,.68),(0,.68)],(0,y0,z1),(1,0,0),e,'CHASIS2',14)
    lathe('Diferencial',[(0,-.15),(.08,-.145),(.140,-.07),(.148,0),(.140,.07),(.09,.13),(0,.14)],(px,y0,z1),(0,1,0),e,'METAL',20);lathe('Tapa dif',[(0,-.052),(.085,-.046),(.118,-.02),(.122,.0),(0,.0)],(px,y0-d*.128,z1),(0,d,0),e,'COBRE',18)
    for i in range(8): a=2*math.pi*i/8;lathe('Tornillo dif',[(.010,-.030),(.010,-.012),(0,-.012)],(px+.106*math.cos(a),y0-d*.128,z1+.106*math.sin(a)),(0,d,0),e,'CROMO',6)
    lathe('Pinon',[(0,0),(.075,0),(.060,.10),(.050,.11),(.050,.15),(0,.15)],(px,y0+d*.12,z1),(0,d,.04),e,'METAL',12)
    AN['shaft_'+t]=((-.14,-.02+(-.24 if t=='F' else .24),1.02),(px,y0+d*.29,z1+.007))
    for s,L in((1,'L'),(-1,'R')):
        AN[f'link_{t}{L}_inf']=((s*.42,y0+d*1.12,1.05),(s*.54,y0+d*.02,z1-.115));AN[f'link_{t}{L}_sup']=((s*.34,y0+d*.86,1.09 if t=='F' else 1.16),(s*.24 if s>0 else -.34,y0+d*.03,z1+.150))
        AN[f'amort_{t}{L}']=((s*.50,y0-(.03 if t=='F' else 0),1.445 if t=='F' else 1.545),(s*.60,y0-d*.10,z1+.045))
        box('Soporte link',(s*.54,y0+d*.02,z1-.075),(.075,.10,.10),e,'CHASIS2',.010);box('Soporte sup',(s*(.24 if s>0 else .34),y0+d*.02,z1+.10),(.06,.09,.12),e,'CHASIS2',.010);box('Soporte amort',(s*.60,y0-d*.08,z1+.03),(.075,.12,.055),e,'CHASIS2',.010)
        box('Soporte ch',(s*.42,y0+d*1.12,1.07),(.10,.12,.10),'chasis','CHASIS',.010)
        rb='rueda_'+t+L;h=('mangueta_'+L) if t=='F' else e
        if t=='F': lathe('Rotula',[(0,-.135),(.040,-.130),(.058,-.10),(.050,-.05),(.050,.05),(.058,.10),(.040,.130),(0,.135)],(s*.715,y0,z1-.03),(0,0,1),h,'METAL',14)
        box('Portal '+t+L,(s*.80,y0,R+.035),(.11,.20,.33),h,'METAL',.030);lathe('Portal tapa',[(.0,0),(.080,0),(.080,.018),(.055,.026),(0,.026)],(s*.80,y0-d*.098,R+.115),(0,-d,0),h,'COBRE',14)
        lathe('Buje fijo',[(0,0),(.090,0),(.080,.10),(.066,.17),(0,.17)],(s*.84,y0,R),(s,0,0),h,'CHASIS2',18);box('Pinza '+t+L,(s*.975,y0-d*.155,R+.04),(.085,.075,.16),h,'ROJO',.014);box('Porta pinza',(s*.90,y0-d*.13,R+.03),(.09,.07,.09),h,'METAL',.010)
        lathe('Disco freno '+rb,[(.05,-.012),(.185,-.012),(.185,.012),(.05,.012)],(s*.975,y0,R),(s,0,0),rb,'CROMO',28)
        if t=='F': viga('Brazo dir',[(s*.77,y0+.06,R-.06),(s*.74,y0+.34,R-.02)],.026,.020,h,'METAL')
        flex('Latiguillo',[(s*.60,y0+d*.06,z1+.06),(s*.68,y0+d*.14,z1+.14),(s*.78,y0+d*.12,z1+.12)],.011,e,'NEGRO',.012)
YD=.34;tube('Barra direccion',[(.74,AF+YD,R-.02),(-.74,AF+YD,R-.02)],.021,'barra_dir','CROMO',8)
for s in(-1,1): lathe('Rotula dir',[(0,-.04),(.032,-.03),(.032,.03),(0,.04)],(s*.74,AF+YD,R-.02),(0,0,1),'barra_dir','NEGRO',12);tube('Contratuerca',[(s*.62,AF+YD,R-.02),(s*.67,AF+YD,R-.02)],.029,'barra_dir','COBRE',8)
tube('Cilindro dir',[(-.28,AF+YD,R+.045),(.20,AF+YD,R+.045)],.032,'eje_F','OCRE',10);tube('Vastago dir',[(-.46,AF+YD,R+.045),(.42,AF+YD,R+.045)],.012,'barra_dir','CROMO',8)
for x in(-.44,.40): box('Horquilla dir',(x,AF+YD,R+.010),(.035,.05,.11),'barra_dir','METAL',.008)
for x in(-.24,.16): tube('Soporte cilindro',[(x,AF+YD,R+.05),(x,AF+.04,R+.10)],.018,'eje_F','CHASIS2',8)
for k,(a,b) in AN.items():
    a,b=V(a),V(b);d=(b-a);L=d.length;d.normalize()
    if k.startswith('link'):
        if 'inf' in k:   # brazo en cajon conico
            u=V((1,0,0));u=(u-d*u.dot(d)).normalized();q=d.cross(u);v=[];S_=[(.05,.030,.034),(.16,.030,.055),(.50,.034,.070),(.86,.034,.050),(.96,.030,.034)]
            for t_,hw,hh in S_: v+=[a+d*L*t_+u*x+q*z for x,z in((-hw,-hh),(hw,-hh),(hw,hh),(-hw,hh))]
            add('Brazo '+k,v,[(0,1,2,3),(16,17,18,19)]+[(i*4+j,i*4+(j+1)%4,i*4+4+(j+1)%4,i*4+4+j) for i in range(4) for j in range(4)],k,'CHASIS',.010)
            for t_ in(.30,.48,.66): lathe('Aligerado',[(.034,-.040),(.034,.040),(.022,.042),(.020,.030),(0,.030)],a+d*L*t_,u*sg(a.x),k,'METAL',12)
            tube('Tubo brazo',[a+d*L*.14+q*(-.085),a+d*L*.5+q*(-.100),a+d*L*.88+q*(-.075)],.010,k,'COBRE',6)
        else: tube('Brazo '+k,[a+d*.03,b-d*.03],.026,k,'CHASIS',8);tube('Manguito '+k,[a+d*.10,a+d*.20],.034,k,'COBRE',8)
        for p in(a,b): lathe('Silentblock',[(0,-.048),(.030,-.048),(.046,-.040),(.046,.040),(.030,.048),(0,.048)],p,(1,0,0),k,'NEGRO',12)
    elif k.startswith('shaft'):
        tube('Transmision A '+k,[a,a+d*L*.62],.040,k+'_a','METAL',10);tube('Transmision B '+k,[b,b-d*L*.58],.028,k+'_b','CROMO',10)
        for p,q in((a,'_a'),(b,'_b')): box('Cruceta',p,(.105,.06,.105),k+q,'METAL',.014)
    else:
        lathe('Amort cuerpo '+k,[(0,0),(.028,0),(.044,.035),(.044,L*.50),(.036,L*.52),(0,L*.52)],a,d,k+'_a','OCRE',14);lathe('Amort vastago '+k,[(0,0),(.028,0),(.028,.035),(.017,.045),(.017,L*.60),(0,L*.60)],b,-d,k+'_b','CROMO',10)
        lathe('Plato sup',[(.040,.055),(.082,.055),(.082,.075),(.040,.075)],a,d,k+'_a','METAL',16);lathe('Plato inf',[(.017,.055),(.082,.055),(.082,.075),(.017,.075)],b,-d,k+'_b','METAL',16)
        lathe('Ojo sup',[(0,-.03),(.034,-.03),(.034,.03),(0,.03)],a,(0,1,0),k+'_a','NEGRO',10);lathe('Ojo inf',[(0,-.03),(.034,-.03),(.034,.03),(0,.03)],b,(0,1,0),k+'_b','NEGRO',10)
        u=d.orthogonal().normalized();q=d.cross(u);T_=6.5;N_=int(T_*12);p0,p1=.085,L-.085
        P=[a+d*(p0+(p1-p0)*i/N_)+(u*math.cos(2*math.pi*T_*i/N_)+q*math.sin(2*math.pi*T_*i/N_))*.066 for i in range(N_+1)]
        o=tube('Muelle '+k,P,.0110,k+'_a','NARANJA',6);o['spring']=[*a,*d,p0,p1]
# ================ rueda (una sola)
wc=V((TR,AF,R));wb='rueda_FL';RC=R-.062
lathe('Neumatico',[(.435,-.235),(.450,-.262),(.470,-.276),(.482,-.290),(.500,-.294),(.512,-.288),(.555,-.306),(.600,-.304),(.640,-.288),(.668,-.262),(RC-.006,-.215),(RC,-.12),(RC+.003,0),(RC,.12),(RC-.006,.215),(.668,.262),(.640,.288),(.600,.304),(.555,.306),(.512,.288),(.500,.294),(.482,.290),(.470,.276),(.450,.262),(.435,.235)],wc,(1,0,0),wb,'GOMA',64,'rueda',50)
nl=22
for i in range(nl):
    for s in(-1,1):
        a0=2*math.pi*(i+(.5 if s>0 else 0))/nl;v=[];prof=[(.008,RC-.012,R-.002,.0,.040),(.070,RC-.012,R,.030,.041),(.140,RC-.014,R-.002,.070,.043),(.205,RC-.018,R-.010,.110,.046),(.252,.660,R-.036,.140,.049),(.284,.632,R-.080,.154,.049),(.298,.592,.632,.160,.044),(.300,.562,.574,.160,.036)]
        for k_,(x,r0,r1,sk,hw) in enumerate(prof):
            ou=[0,0,0,.004,.012,.022,.024,.012][k_]
            for r_,h_,o_ in((r0-.006,hw*1.18,0),(r1-.010,hw,ou*.9),(r1,hw*.82,ou)):
                for q in(-1,1): t=a0+sk+q*h_;v.append(wc+V((s*(x+o_),r_*math.cos(t),r_*math.sin(t))))
        n_=len(prof);e=(n_-1)*6;f=[(0,1,3,2),(2,3,5,4),(e,e+1,e+3,e+2),(e+2,e+3,e+5,e+4)]
        for k in range(n_-1): b=k*6;f+=[(b+4,b+5,b+11,b+10),(b+2,b+4,b+10,b+8),(b+5,b+3,b+9,b+11),(b,b+2,b+8,b+6),(b+3,b+1,b+7,b+9)]
        add('Taco',v,f,wb,'GOMA',0,38,g='rueda')
# llanta honda: corona ancha ocre, escalones y cono hacia el buje
lathe('Llanta',[(.436,-.235),(.436,-.262),(.420,-.266),(.404,-.255),(.392,-.20),(.382,-.06),(.350,-.03),(.262,-.02),(.215,.0),(0,.0)],wc,(1,0,0),wb,'LLANTA',48,'rueda',36)
lathe('Corona',[(.436,.235),(.437,.264),(.424,.276),(.410,.274),(.404,.264),(.396,.262),(.390,.268),(.340,.244),(.330,.236),(.327,.222),(.330,.214),(.322,.205),(.312,.120),(.306,.112),(.292,.110),(.284,.102),(.272,.045),(.262,.034),(.205,.026),(.198,.018),(.12,.012),(0,.012)],wc,(1,0,0),wb,'OCRE',56,'rueda',34)
for i in range(12): a=2*math.pi*i/12;lathe('Tornillo',[(.012,.232),(.012,.262),(.009,.266),(0,.266)],wc+V((0,.366*math.cos(a),.366*math.sin(a))),(1,0,0),wb,'METAL',6,'rueda')
for i in range(10):
    a=2*math.pi*i/10;T=M.Rotation(a,4,'X');v=[wc+T@V(p) for p in((.030,-.018,.200),(.030,.018,.200),(.030,-.018,.262),(.030,.018,.262),(.054,-.012,.202),(.054,.012,.202),(.108,-.012,.288),(.108,.012,.288))];add('Cartela',v,[(0,1,5,4),(2,3,7,6),(0,2,6,4),(1,3,7,5),(4,5,7,6),(0,1,3,2)],wb,'OCRE',.004,34,g='rueda')
lathe('Buje',[(.165,.010),(.165,.040),(.156,.050),(.125,.052),(.112,.060),(.104,.115),(.096,.124),(.078,.126),(.070,.134),(.066,.185),(.074,.190),(.074,.215),(.066,.222),(.040,.224),(.036,.238),(0,.240)],wc,(1,0,0),wb,'METAL',32,'rueda',34)
for i in range(10): a=2*math.pi*(i+.5)/10;lathe('Tuerca',[(.012,.048),(.012,.074),(.008,.080),(0,.080)],wc+V((0,.140*math.cos(a),.140*math.sin(a))),(1,0,0),wb,'CROMO',6,'rueda')
for i in range(6): a=2*math.pi*i/6;lathe('Tuerca buje',[(.007,.218),(.007,.230),(0,.231)],wc+V((0,.054*math.cos(a),.054*math.sin(a))),(1,0,0),wb,'CROMO',6,'rueda')
lathe('Valvula rueda',[(.007,.225),(.007,.262),(0,.263)],wc+V((0,.0,.300)),(1,0,0),wb,'CROMO',6,'rueda')
tot={}
for o in OBJ: tot[o['g']]=tot.get(o['g'],0)+sum(len(p.vertices)-2 for p in o.data.polygons)
print('PARTES',len(OBJ),'TRIS',tot,'total con 4 ruedas',tot['car']+tot['mec']+4*tot['rueda'])
json.dump(AN,open('an.json','w'))
# ================ datos para bake.py
PADRE={k:'eje_'+k.split('_')[1][0] for k in AN}
LIV=dict(prefijo='',ly=6.,z0=.95,z1=2.45,tz0=1.60,tz1=2.20,tw=1.6,y_tras=2.5,frente=None)
SUCIO=.8;ZS=(1.95,.95,2.35,1.2)
COLOR=dict(PINTURA=((.120,.165,.180),.42,0),CREMA=((.62,.57,.45),.45,0),OCRE=((.62,.27,.018),.42,0),COBRE=((.42,.17,.065),.36,.9),LLANTA=((.36,.15,.015),.5,0),METAL=((.27,.26,.25),.42,.85),CROMO=((.60,.58,.55),.25,1),NARANJA=((.62,.16,.015),.4,0),ROJO=((.48,.05,.02),.45,0),CHASIS=((.050,.055,.058),.45,.3),ASIENTO=((.16,.085,.04),.75,0),GOMA=((.032,.030,.028),.85,0))
RUEDAS=[('FR',-TR,AF,1),('RL',TR,AR,0),('RR',-TR,AR,1)]
def ESQUELETO():
    B=[('CTRL',(0,0,0),(0,.8,0),None,0),('chasis',(0,0,1.14),(0,.5,1.14),'CTRL',1)]
    for t,y in(('F',AF),('R',AR)):
        B.append(('eje_'+t,(0,y,R),None,'chasis',1))
        for s,L in((1,'L'),(-1,'R')):
            if t=='F': B.append(('mangueta_'+L,(s*KP,y,R),None,'eje_F',1))
            B.append(('rueda_'+t+L,(s*TR,y,R),None,'mangueta_'+L if t=='F' else 'eje_R',1))
    B+=[('barra_dir',(0,AF+YD,R),None,'eje_F',1),('capo',(0,-.79,1.885),None,'chasis',1),('porton',(0,1.35,2.215),None,'chasis',1),('volante',tuple(c),tuple(V(c)+V(ax)*.2),'chasis',1)]
    B+=[('puerta_'+L,(s*.855,-.785,1.6),None,'chasis',1) for s,L in((1,'L'),(-1,'R'))]
    return B+[(n,(p[0],p[1],p[2]+.06),None,'chasis' if n<'antena_3' else 'porton',1) for n,p,h in ANT]
PROPS=[('direccion',-1,1,'-1 derecha, 1 izquierda'),('giro_ruedas',-1000,1000,'vueltas'),('capo',0,1,''),('puerta_L',0,1,''),('puerta_R',0,1,''),('porton',0,1,'tapa trasera'),('antenas',-1,1,'balanceo: 1 hacia atras')]
DRIVERS=[('mangueta_L','rotation_euler',2,'direccion','v*0.36'),('mangueta_R','rotation_euler',2,'direccion','v*0.36'),('barra_dir','location',0,'direccion','-0.34*sin(v*0.36)'),('volante','rotation_euler',1,'direccion','v*4.5'),
 ('capo','rotation_euler',0,'capo','-v*0.85'),('porton','rotation_euler',0,'porton','v*0.95'),('puerta_L','rotation_euler',2,'puerta_L','-v*1.1'),('puerta_R','rotation_euler',2,'puerta_R','v*1.1')]+[('rueda_'+x,'rotation_euler',0,'giro_ruedas','v*6.28319') for x in('FL','FR','RL','RR')]+[(n,'rotation_euler',0,'antenas','-v*0.35') for n,p,h in ANT]
LIMITES=[('eje_F',-.18,.09,.07),('eje_R',-.18,.13,.09)]

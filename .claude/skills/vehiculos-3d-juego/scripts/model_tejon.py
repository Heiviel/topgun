"""EJEMPLO: Tejon 4x4. Copialo y cambia las piezas; las ayudas estan en taller.py.
Blender: frente = -Y, izquierda = +X, arriba = Z, suelo z=0. Cada pieza lleva hueso y material."""
import sys;sys.path.insert(0,__import__("os").getcwd())
from taller import *
NOMBRE='Tejon'
arch=lambda y0,a,b:[(y0-math.cos(t)*(a if t<math.pi/2 else b)/math.cos(math.radians(24)),.80+.492*math.sin(t)) for t in [math.radians(24+132*i/18) for i in range(19)]]
ht=lambda y:1.425+(y+2.10)/(1.32)*.125      # borde superior aleta/capo
for s,L in((1,'L'),(-1,'R')):
    side('Aleta '+L,[(-2.10,1.0)]+arch(AF,.60,.60)+[(-.79,1.0),(-.79,ht(-.79)),(-2.10,ht(-2.10))],'chasis','PINTURA',s)
    # puerta: hoja + marco
    side('Puerta '+L,[(-.78,1.02),(.42,1.02),(.42,1.555),(-.78,1.555)],'puerta_'+L,'PINTURA',s,.05,.010)
    q=lambda y,z,d=0:(s*(XS(z)+d),y,z)
    frame('Marco puerta '+L,[q(-.735,1.566),q(.42,1.566),q(.42,2.075),q(-.40,2.075)],[q(-.615,1.61),q(.375,1.61),q(.375,2.03),q(-.365,2.03)],.035,'puerta_'+L,'PINTURA',(s,0,0))
    glass('Luna puerta '+L,[q(-.615,1.61,-.018),q(.375,1.61,-.018),q(.375,2.03,-.018),q(-.365,2.03,-.018)],'puerta_'+L,(s,0,0))
    box('Panel puerta '+L,(s*.725,-.17,1.30),(.03,1.08,.46),'puerta_'+L,'INTERIOR',.01,g='car');box('Reposabrazos',(s*.69,-.10,1.36),(.06,.5,.05),'puerta_'+L,'PLASTICO',.012,g='car')
    box('Manilla '+L,(s*(XS(1.47)+.012),.30,1.475),(.028,.15,.03),'puerta_'+L,'PLASTICO',.007,g='car')
    for z in(1.12,1.46): lathe('Bisagra',[(0,-.035),(.014,-.035),(.014,.035),(0,.035)],(s*(XS(z)+.012),-.785,z),(0,0,1),'chasis','PLASTICO',8,'car')
    # retrovisor
    tube('Brazo espejo',[(s*.76,-.66,1.60),(s*.90,-.70,1.64)],.012,'puerta_'+L,'PLASTICO',6,'car');box('Espejo '+L,(s*.965,-.70,1.70),(.15,.06,.20),'puerta_'+L,'PLASTICO',.018,g='car');box('Luna espejo',(s*.965,-.667,1.70),(.12,.008,.165),'puerta_'+L,'CROMO',0,g='car')
    side('Pilar B '+L,[(.43,1.0),(.66,1.0),(.66,1.555),(.43,1.555)],'chasis','PINTURA',s);side('Pilar B sup '+L,[(.43,1.562),(.66,1.562),(.66,2.075),(.43,2.075)],'chasis','PINTURA',s,.03)
    side('Caja '+L,[(.675,1.0)]+arch(AR,.62,.60)+[(2.10,1.0),(2.10,1.555),(.675,1.555)],'chasis','PINTURA',s)
    box('Baranda '+L,(s*.735,1.388,1.572),(.10,1.43,.034),'chasis','PLASTICO',.01,g='car')
    box('Forro caja '+L,(s*.705,1.388,1.43),(.02,1.40,.27),'chasis','PLASTICO',.004,g='car')
    # aletines
    for y0,a,b in((AF,.60,.60),(AR,.62,.60)):
        A=arch(y0,a,b);c=(y0,.85);G=[]
        for y,z in A:
            k=lambda e:(y+(y-c[0])*e,z+(z-c[1])*e*1.1)
            G.append([(s*q_,*k(e_)) for q_,e_ in((.772,.0),(.785,.045),(.815,.078),(.87,.096),(.94,.100),(.995,.088),(1.032,.060),(1.047,.022),(1.045,-.005))])
        grid('Aletin '+L,G,.018,'chasis','PLASTICO',(s*.3,0,1),0)
    # estribo tubular
    tube('Estribo',[(s*.40,-.62,.90),(s*.84,-.60,.90),(s*.88,-.50,.90),(s*.88,.48,.90),(s*.84,.58,.90),(s*.40,.60,.90)],.032,'chasis','CHASIS',8);box('Pisa',(s*.80,-.01,.925),(.13,.92,.012),'chasis','PLASTICO',.003)
# frontal
q=lambda x,z,y=-2.115:(x,y,z)
FO=[q(-.775,1.0),q(.775,1.0),q(.79,1.30),q(.775,1.418),q(-.775,1.418),q(-.79,1.30)];FI=[q(-.60,1.09),q(.60,1.09),q(.715,1.235),q(.63,1.365),q(-.63,1.365),q(-.715,1.235)]
dy=lambda P,d:[(a,b+d,c) for a,b,c in P]
aros('Frontal',[dy(FO,.035),dy(FO,.004),[V(p)*1 for p in entre(FO,FI,.18,(0,-.014,0))],entre(FO,FI,.72,(0,-.030,0)),dy(FI,-.024),dy(FI,.03)],.02,'chasis','PINTURA',(0,-1,0),0,[.05,.05,.05,.06,.06,.06])
box('Fondo parrilla',(0,-2.045,1.225),(1.44,.03,.31),'chasis','NEGRO',0,g='car')
for i in range(7): box('Lama parrilla',(-.33+i*.11,-2.085,1.228),(.022,.05,.262),'chasis','PLASTICO',.006,M.Rotation(.0,4,'Y'),g='car')
for s in(-1,1):
    H_=lambda r_,d_:[V((s*.525+r_*math.cos(math.pi/3*i+math.pi/6)*1.0,-2.09+d_,1.228+r_*math.sin(math.pi/3*i+math.pi/6))) for i in range(6)]
    aros('Faro cuerpo',[H_(.120,.05),H_(.124,-.035),H_(.116,-.052),H_(.104,-.050),H_(.096,-.022)],.006,'chasis','PLASTICO',(0,-1,0),0,[.03]*5)
    aros('Faro aro',[H_(.095,-.022),H_(.093,-.040),H_(.080,-.040),H_(.078,-.018)],.004,'chasis','LUZ',(0,-1,0),0,[.028]*4)
    lathe('Faro reflector',[(.080,-.016),(.074,-.004),(.050,.012),(0,.016)],(s*.525,-2.09,1.228),(0,1,0),'chasis','CROMO',16,'car');lathe('Faro lente',[(.050,-.012),(.046,-.026),(.028,-.036),(0,-.040)],(s*.525,-2.09,1.228),(0,1,0),'chasis','FARO',16,'car')
    box('Intermitente',(s*.795,-2.03,1.36),(.012,.10,.035),'chasis','AMBAR',.003,g='car')
# capo (piel unica con nervio)
G=[];XH=[-.768,-.762,-.745,-.715,-.66,-.56,-.46,-.40,-.36,-.325,-.29,-.24,-.12];XH=XH+[0]+[-x for x in XH[::-1]]
for y,dz in((-2.142,-.055),(-2.140,-.034),(-2.128,-.016),(-2.10,-.004),(-2.04,0),(-1.85,0),(-1.6,0),(-1.3,0),(-1.05,0),(-.90,0),(-.80,0)):
    z=ht(max(y,-2.10))+dz;bu=.050*ss(-2.13,-1.85,y);G.append([(x,y,z+.004+.030*(1-abs(x/.768)**5)+bu*ss(.41,.27,abs(x))) for x in XH])
grid('Capo',G,.02,'capo','PINTURA',(0,0,1),0)
for s in(-1,1):
    for i in range(4): box('Rejilla capo',(s*.53,-1.05+i*.07,ht(-1.05+i*.07)+.030),(.24,.035,.016),'capo','PLASTICO',.004,M.Rotation(-.35,4,'X'),g='car')
box('Toma capo',(0,-1.32,1.605),(.36,.34,.055),'capo','PLASTICO',.014,M.Rotation(.095,4,'X'),(.86,.72),g='car');box('Boca toma',(0,-1.485,1.592),(.27,.02,.026),'capo','NEGRO',0,g='car')
# parabrisas, techo, trasera de cabina
A=[(-.752,-.775,1.562),(.752,-.775,1.562),(.643,-.425,2.08),(-.643,-.425,2.08)];B=[(-.685,-.752,1.615),(.685,-.752,1.615),(.595,-.462,2.045),(-.595,-.462,2.045)]
frame('Marco parabrisas',A,B,.035,'chasis','PINTURA',(0,-1,.4));glass('Parabrisas',[(x,y+.012,z-.004) for x,y,z in B],'chasis',(0,-1,.4))
box('Salpicadero ext',(0,-.80,1.555),(1.50,.06,.02),'chasis','PLASTICO',.004,g='car')
for s in(-.36,.22): tube('Limpia',[(s,-.80,1.59),(s+.30,-.715,1.70)],.008,'chasis','NEGRO',5,'car')
XT=[-.657,-.652,-.635,-.60,-.54,-.42,-.28,-.14];XT=XT+[0]+[-x for x in XT[::-1]];G=[[(x,y,2.078+.062*(1-abs(x/.657)**4.5)**.6+e+.010*math.cos(x*2)) for x in XT] for y,e in((-.462,-.028),(-.452,-.012),(-.425,-.002),(-.36,.004),(-.1,.008),(.2,.009),(.5,.006),(.63,.0),(.668,-.010),(.682,-.026))]
grid('Techo',G,.022,'chasis','PINTURA',(0,0,1),0)
A=[(-.765,.672,1.562),(.765,.672,1.562),(.645,.672,2.075),(-.645,.672,2.075)];B=[(-.60,.672,1.66),(.60,.672,1.66),(.54,.672,2.0),(-.54,.672,2.0)]
frame('Trasera cabina',A,B,.03,'chasis','PINTURA',(0,1,0));glass('Luneta',[(x,y-.012,z) for x,y,z in B],'chasis',(0,1,0))
box('Tabique',(0,.645,1.28),(1.50,.03,.55),'chasis','INTERIOR',.004,g='car')
rz=lambda x:2.078+.062*(1-abs(x/.657)**4.5)**.6+.010*math.cos(x*2)
for y_,d_ in((-.428,-1),(.660,1)):
    XC=[x for x in XT if abs(x)<.64];grid('Cierre techo',[[(x,y_-(.012 if d_<0 else 0),2.045) for x in XC],[(x,y_,rz(x)-.012) for x in XC]],.012,'chasis','PINTURA',(0,d_,0),0)
# caja y porton
box('Suelo caja',(0,1.385,1.305),(1.42,1.40,.025),'chasis','PLASTICO',.004,g='car')
for i in range(6): box('Nervio caja',(-.5+i*.2,1.385,1.322),(.05,1.34,.012),'chasis','PLASTICO',.004,g='car')
box('Porton',(0,2.115,1.29),(1.50,.04,.51),'porton','PINTURA',.016,g='car');box('Porton relieve',(0,2.142,1.33),(1.02,.018,.20),'porton','PINTURA',.007,g='car');box('Tirador',(0,2.158,1.50),(.22,.025,.035),'porton','PLASTICO',.007,g='car')
for s in(-1,1):
    box('Piloto base',(s*.72,2.125,1.40),(.10,.05,.22),'chasis','PLASTICO',.01,g='car');box('Piloto',(s*.72,2.152,1.43),(.066,.012,.13),'chasis','PILOTO',.004,g='car');box('Piloto amb',(s*.72,2.152,1.33),(.066,.012,.04),'chasis','AMBAR',.004,g='car')
# interior
box('Suelo cabina',(0,-.06,1.03),(1.46,1.40,.03),'chasis','INTERIOR',.004,g='car');box('Cortafuegos',(0,-.765,1.28),(1.46,.03,.52),'chasis','INTERIOR',.004,g='car')
box('Salpicadero',(0,-.64,1.47),(1.40,.24,.20),'chasis','PLASTICO',.03,M(),(1,.7),g='car');box('Cuadro',(.36,-.535,1.565),(.30,.10,.07),'chasis','PLASTICO',.012,g='car');box('Pantalla',(0,-.525,1.50),(.24,.02,.12),'chasis','PANTALLA',.004,g='car');box('Consola',(0,-.12,1.11),(.20,.80,.14),'chasis','PLASTICO',.02,g='car')
tube('Palanca',[(0,-.28,1.17),(0,-.24,1.36)],.011,'chasis','CROMO',6,'car');lathe('Pomo',[(0,-.03),(.026,-.012),(.026,.012),(0,.03)],(0,-.237,1.375),(0,0,1),'chasis','NEGRO',8,'car')
for s in(-1,1):
    box('Asiento',(s*.36,.02,1.17),(.46,.48,.15),'chasis','ASIENTO',.05,M.Rotation(.08,4,'X'),g='car');box('Respaldo',(s*.36,.315,1.49),(.45,.14,.56),'chasis','ASIENTO',.05,M.Rotation(-.20,4,'X'),(.8,1),g='car');box('Cabecero',(s*.36,.39,1.83),(.24,.10,.14),'chasis','ASIENTO',.04,M.Rotation(-.2,4,'X'),g='car')
tilt=M.Rotation(.42,4,'X');c=V((.36,-.43,1.50));ax=(tilt@V((0,1,0)))
def ring(n,c,ax,R_,r,bone,m,k=20,j=6,g='car'):
    ax=V(ax).normalized();u=ax.orthogonal().normalized();w=ax.cross(u);v=[V(c)+(u*math.cos(a)+w*math.sin(a))*(R_+r*math.cos(b))+ax*r*math.sin(b) for a in[2*math.pi*i/k for i in range(k)] for b in[2*math.pi*i/j for i in range(j)]]
    return add(n,v,[(i*j+q_,((i+1)%k)*j+q_,((i+1)%k)*j+(q_+1)%j,i*j+(q_+1)%j) for i in range(k) for q_ in range(j)],bone,m,0,80,g=g)
ring('Volante',c,ax,.175,.016,'volante','NEGRO')
for a in(0,2.1,4.2): u=V((1,0,0));w=ax.cross(u);tube('Radio vol',[c,c+(u*math.cos(a)+w*math.sin(a))*.17],.012,'volante','CROMO',5,'car')
tube('Columna',[c,c-ax*.26],.02,'chasis','PLASTICO',6,'car')
# jaula, baca, barra led, snorkel, carga
for s in(-1,1): tube('Barra jaula',[(s*.62,.80,1.32),(s*.62,.80,1.93),(s*.55,.80,2.02),(0,.80,2.02)],.028,'chasis','CHASIS',8,'car');tube('Tirante jaula',[(s*.60,.81,1.92),(s*.64,1.86,1.59)],.024,'chasis','CHASIS',8,'car')
for s in(-1,1): tube('Baca larguero',[(s*.54,-.34,2.12),(s*.54,-.36,2.20),(s*.54,.56,2.20),(s*.54,.54,2.12)],.016,'chasis','PLASTICO',6,'car')
for y in(-.30,-.02,.26,.52): tube('Baca travesano',[(-.54,y,2.20),(.54,y,2.20)],.013,'chasis','PLASTICO',6,'car')
box('Barra LED',(0,-.40,2.205),(.98,.07,.085),'chasis','PLASTICO',.012,g='car')
for i in range(8): box('LED',(-.42+i*.12,-.438,2.205),(.095,.01,.055),'chasis','FARO',.0,g='car')
tube('Snorkel',[(-.815,-1.02,1.42),(-.845,-.90,1.52),(-.845,-.80,1.60),(-.745,-.43,2.07),(-.74,-.40,2.20)],.036,'chasis','PLASTICO',8,'car');box('Boca snorkel',(-.74,-.42,2.25),(.10,.13,.11),'chasis','PLASTICO',.02,g='car')
for i,(x,c_) in enumerate(((-.50,'ROJO'),(-.29,'PLASTICO'))): box('Bidon',(x,.93,1.51),(.17,.13,.36),'chasis',c_,.02,g='car');box('Asa bidon',(x,.93,1.715),(.10,.03,.035),'chasis',c_,.008,g='car')
box('Cofre',(.30,1.02,1.46),(.62,.34,.27),'chasis','CROMO',.02,g='car');box('Cofre tapa',(.30,1.02,1.61),(.65,.37,.035),'chasis','PLASTICO',.01,g='car')
tube('Antena',[(.70,.72,1.58),(.70,.76,2.62)],[.009,.004],'chasis','NEGRO',5,'car')
# ---------------- chasis
for s in(-1,1):
    for a,b in(((-2.06,.90),(-.95,.90)),((-.95,.90),(-.62,.86)),((-.62,.86),(.62,.86)),((.62,.86),(.95,.94)),((.95,.94),(2.06,.94))):
        y0,z0=a;y1,z1=b;v=[(s*.40+dx,y,z+dz) for y,z in(a,b) for dx in(-.035,.035) for dz in(-.06,.06)];add('Larguero',v,[(0,1,3,2),(4,5,7,6),(0,1,5,4),(2,3,7,6),(0,2,6,4),(1,3,7,5)],'chasis','CHASIS',.006)
for y,z in((-2.0,.90),(-.90,.86),(-.40,.83),(.35,.83),(.90,.92),(2.0,.94)): tube('Travesano',[(-.40,y,z),(.40,y,z)],.035,'chasis','CHASIS',8)
for y0 in(AF,AR):
    for s in(-1,1): tube('Torreta',[(s*.40,y0-.17,.95),(s*.50,y0,1.262),(s*.40,y0+.17,.95)],.024,'chasis','CHASIS',8)
    tube('Union torretas',[(-.50,y0,1.262),(.50,y0,1.262)],.02,'chasis','CHASIS',8)
# motor, caja, transfer, escape, deposito
box('Bloque',(0,-1.28,1.06),(.36,.60,.30),'chasis','METAL',.02);box('Culata I',(.13,-1.28,1.26),(.17,.56,.12),'chasis','ROJO',.02,M.Rotation(.45,4,'Y'));box('Culata D',(-.13,-1.28,1.26),(.17,.56,.12),'chasis','ROJO',.02,M.Rotation(-.45,4,'Y'));lathe('Filtro aire',[(0,0),(.15,0),(.15,.07),(0,.09)],(0,-1.30,1.33),(0,0,1),'chasis','CROMO',14)
for s in(-1,1):
    for i in range(4): tube('Colector',[(s*.20,-1.50+i*.15,1.20),(s*.27,-1.49+i*.145,1.14),(s*.27,-1.40+i*.10,1.02),(s*.24,-1.20,.97)],.017,'chasis','CROMO',7)
    tube('Manguito',[(s*.20,-1.84,1.30),(s*.20,-1.72,1.33),(s*.10,-1.58,1.28),(s*.10,-1.52,1.20)],.022,'chasis','NEGRO',7)
    for i in range(4): box('Tapa bujia',(s*.165,-1.49+i*.14,1.325),(.05,.05,.02),'chasis','NEGRO',.005,M.Rotation(s*.45,4,'Y'))
for i in range(9): box('Aleta radiador',(-.40+i*.10,-1.92,1.18),(.012,.012,.32),'chasis','NEGRO',0)
lathe('Ventilador',[(0,0),(.20,0),(.20,.03),(0,.03)],(0,-1.66,1.10),(0,1,0),'chasis','NEGRO',14);box('Radiador',(0,-1.88,1.18),(.86,.07,.36),'chasis','METAL',.008)
box('Cambio',(0,-.68,.97),(.26,.62,.24),'chasis','METAL',.03,M(),(.8,.95));box('Transfer',(-.07,-.18,.90),(.38,.30,.22),'chasis','METAL',.03);box('Protector',(0,-.45,.795),(.62,1.05,.012),'chasis','CROMO',.003)
tube('Escape',[(.22,-1.15,1.0),(.27,-.80,.93),(.27,.55,.93),(.25,.85,1.02),(.25,1.60,1.06)],.026,'chasis','CROMO',8);lathe('Silenciador',[(0,0),(.075,.01),(.075,.42),(0,.43)],(.27,.0,.95),(0,1,0),'chasis','CROMO',10);tube('Cola escape',[(.25,1.60,1.06),(.44,1.90,1.06),(.56,2.14,1.02)],.028,'chasis','CROMO',8)
box('Deposito',(-.02,1.80,1.12),(.60,.40,.22),'chasis','PLASTICO',.03)
# paragolpes y cabrestante
frame_=[(-.86,-2.12),(-.55,-2.30),(.55,-2.30),(.86,-2.12),(.86,-2.06),(.5,-2.10),(-.5,-2.10),(-.86,-2.06)]
v=[(x,y,z) for z in(.84,1.0) for x,y in frame_];add('Paragolpes',v,[tuple(range(8)),tuple(range(8,16))]+[(i,(i+1)%8,(i+1)%8+8,i+8) for i in range(8)],'chasis','PLASTICO',.030,g='car')
tube('Defensa',[(-.42,-2.26,1.0),(-.36,-2.30,1.30),(-.27,-2.30,1.37),(.27,-2.30,1.37),(.36,-2.30,1.30),(.42,-2.26,1.0)],.026,'chasis','CHASIS',8,'car');tube('Defensa trav',[(-.375,-2.29,1.18),(.375,-2.29,1.18)],.018,'chasis','CHASIS',8,'car')
lathe('Cabrestante',[(0,-.13),(.075,-.13),(.075,-.115),(.05,-.11),(.05,.11),(.075,.115),(.075,.13),(0,.13)],(0,-2.20,1.07),(1,0,0),'chasis','METAL',12,'car');box('Motor cabr',(.20,-2.20,1.07),(.14,.12,.12),'chasis','NEGRO',.02,g='car');box('Guia cable',(0,-2.312,.93),(.22,.03,.08),'chasis','CROMO',.01,g='car')
for s in(-1,1):
    ring('Grillete',(s*.40,-2.335,.89),(1,0,0),.035,.011,'chasis','ROJO',10,5);lathe('Antiniebla',[(0,-.02),(.05,-.02),(.055,.02),(0,.03)],(s*.66,-2.235,.93),(s*-.45,1,0),'chasis','FARO',10,'car')
box('Paragolpes tras',(0,2.18,.94),(1.62,.10,.13),'chasis','PLASTICO',.015,g='car');box('Enganche',(0,2.27,.90),(.10,.12,.06),'chasis','METAL',.01)
for s in(-1,1): box('Faldilla',(s*.92,2.02,.92),(.26,.012,.34),'chasis','NEGRO',.003,g='car');box('Soporte faldilla',(s*.80,2.06,1.02),(.36,.05,.03),'chasis','PLASTICO',.004,g='car')
# ---------------- ejes, enlaces y amortiguadores
AN={}
for t,y0,d in(('F',AF,1),('R',AR,-1)):     # d: sentido hacia el centro
    e='eje_'+t;px=-.16;z0=R
    tube('Tubo eje',[(-.66,y0,z0),(.66,y0,z0)],.045,e,'CHASIS2',10);lathe('Diferencial',[(0,-.14),(.09,-.13),(.155,-.06),(.155,.06),(.09,.13),(0,.14)],(px,y0,z0),(0,1,0),e,'METAL',12)
    lathe('Tapa dif',[(0,.0),(.12,.0),(.125,-.02),(.09,-.045),(0,-.05)],(px,y0-d*.125,z0),(0,d,0),e,'ROJO',10);tube('Pinon',[(px,y0+d*.13,z0),(px,y0+d*.25,z0+.02)],[.06,.04],e,'METAL',8)
    AN['shaft_'+t]=((-.16,-.18+(-.17 if t=='F' else .17),.90),(px,y0+d*.25,z0+.02))
    for s,L in((1,'L'),(-1,'R')):
        AN[f'link_{t}{L}_inf']=((s*.40,y0+d*.88,.80),(s*.50,y0+d*.03,z0-.075));AN[f'link_{t}{L}_sup']=((s*.33,y0+d*.72,.885),(s*.20 if s>0 else -.22,y0+d*.05,z0+.165))
        AN[f'amort_{t}{L}']=((s*.505,y0,1.235),(s*.585,y0-d*.075,z0+.045))
        box('Soporte link',(s*.50,y0+d*.03,z0-.055),(.05,.08,.09),e,'CHASIS2',.006);box('Soporte sup',(s*.21,y0+d*.045,z0+.11),(.05,.07,.13),e,'CHASIS2',.006);box('Soporte amort',(s*.585,y0-d*.06,z0+.035),(.06,.09,.05),e,'CHASIS2',.006)
        box('Soporte ch',(s*.40,y0+d*.88,.81),(.07,.10,.08),'chasis','CHASIS',.006)
        w='rueda_'+t+L
        h=('mangueta_'+L) if t=='F' else e
        if t=='F':
            lathe('Rotula',[(0,-.085),(.035,-.08),(.045,0),(.035,.08),(0,.085)],(s*.68,y0,z0),(0,0,1),h,'METAL',8);box('Mangueta',(s*.715,y0,z0),(.06,.12,.17),h,'METAL',.014);box('Brazo dir',(s*.685,y0+.13,z0+.0),(.045,.20,.03),h,'METAL',.006)
        else: box('Buje tras',(s*.70,y0,z0),(.08,.13,.13),h,'METAL',.014)
        lathe('Disco freno '+w,[(.05,-.008),(.155,-.008),(.155,.010),(.05,.010)],(s*.765,y0,z0),(s,0,0),w,'CROMO',18);box('Pinza',(s*.765,y0+.125 if t=='R' else y0-.125,z0+.05),(.07,.07,.12),h,'ROJO',.012)
TIE=(( .685,AF+.225,R),(-.685,AF+.225,R));tube('Barra direccion',TIE,.017,'barra_dir','CROMO',8);
for s in(-1,1): lathe('Rotula dir',[(0,-.03),(.026,-.02),(.026,.02),(0,.03)],(s*.685,AF+.225,R),(0,0,1),'barra_dir','NEGRO',8)
tube('Amort dir',[(-.30,AF+.225,R+.045),(.10,AF+.225,R+.045)],.022,'barra_dir','ROJO',8)
for k,(a,b) in AN.items():
    a,b=V(a),V(b);d=(b-a);L=d.length;d.normalize()
    if k.startswith('link'):
        tube('Brazo '+k,[a+d*.03,b-d*.03],.024 if 'inf' in k else .019,k,'CHASIS',8)
        for p in(a,b): lathe('Silentblock',[(0,-.032),(.033,-.032),(.033,.032),(0,.032)],p,(1,0,0),k,'NEGRO',8)
    elif k.startswith('shaft'):
        tube('Transmision A '+k,[a,a+d*L*.62],.032,k+'_a','METAL',8);tube('Transmision B '+k,[b,b-d*L*.58],.022,k+'_b','CROMO',8)
        for p,q in((a,'_a'),(b,'_b')): box('Cruceta',p,(.085,.05,.085),k+q,'METAL',.012)
    else:
        lathe('Amort cuerpo '+k,[(0,0),(.022,0),(.036,.03),(.036,L*.46),(0,L*.46)],a,d,k+'_a','NEGRO',10);lathe('Amort vastago '+k,[(0,0),(.022,0),(.022,.03),(.014,.04),(.014,L*.62),(0,L*.62)],b,-d,k+'_b','CROMO',8)
        lathe('Plato sup',[(.036,.05),(.062,.05),(.062,.065),(.036,.065)],a,d,k+'_a','METAL',12);lathe('Plato inf',[(.014,.05),(.062,.05),(.062,.065),(.014,.065)],b,-d,k+'_b','METAL',12)
        u=d.orthogonal().normalized();w=d.cross(u);T=6.5;N_=int(T*9);p0,p1=.07,L-.07
        P=[a+d*(p0+(p1-p0)*i/N_)+(u*math.cos(2*math.pi*T*i/N_)+w*math.sin(2*math.pi*T*i/N_))*.052 for i in range(N_+1)]
        o=tube('Muelle '+k,P,.0085,k+'_a','NARANJA',5);o['spring']=[*a,*d,p0,p1]
# ---------------- rueda (una sola, se reutiliza)
wc=V((TR,AF,R));wb='rueda_FL';ro=OBJ
lathe('Neumatico',[(.285,-.150),(.300,-.164),(.325,-.172),(.330,-.180),(.345,-.181),(.350,-.176),(.40,-.186),(.435,-.185),(.465,-.176),(.484,-.158),(R-.028,-.125),(R-.024,-.06),(R-.022,0),(R-.024,.06),(R-.028,.125),(.484,.158),(.465,.176),(.435,.185),(.40,.186),(.350,.176),(.345,.181),(.330,.180),(.325,.172),(.300,.164),(.285,.150)],wc,(1,0,0),wb,'GOMA',52,'rueda',50)
nl=24
for i in range(nl):
    for s in(-1,1):
        a0=2*math.pi*(i+(.5 if s>0 else 0))/nl;v=[]
        prof=[(.006,R-.034,R,.0,.036),(.050,R-.034,R+.001,.030,.040),(.095,R-.035,R-.001,.066,.044),(.135,R-.042,R-.007,.094,.047),(.166,.468,.492,.108,.048),(.183,.440,.462,.112,.046),(.190,.402,.414,.112,.038)]
        for k_,(x,r0,r1,sk,hw) in enumerate(prof):
            ou=[0,0,0,.004,.012,.016,.012][k_]
            for r_,h_,o_ in((r0-.004,hw*1.12,0),(r1-.006,hw,ou),(r1,hw*.80,ou)):
                for q in((-1,1)): t=a0+sk+q*h_;v.append(wc+V((s*(x+o_),r_*math.cos(t),r_*math.sin(t))))
        f=[(0,1,3,2),(2,3,5,4),(36,37,39,38),(38,39,41,40)]
        for k in range(6): b=k*6;f+=[(b+4,b+5,b+11,b+10),(b+2,b+4,b+10,b+8),(b+5,b+3,b+9,b+11),(b,b+2,b+8,b+6),(b+3,b+1,b+7,b+9)]
        add('Taco',v,f,wb,'GOMA',0,38,g='rueda')
lathe('Llanta',[(.285,-.150),(.262,-.152),(.250,-.145),(.243,-.12),(.232,-.02),(.236,.03),(.250,.09),(.258,.13),(.266,.146),(.285,.150),(.286,.160),(.262,.166),(.248,.160),(.240,.145),(.232,.10),(.218,.045),(.205,.032),(.0,.028)],wc,(1,0,0),wb,'LLANTA',40,'rueda',38)
lathe('Aro beadlock',[(.288,.156),(.290,.168),(.286,.175),(.250,.179),(.245,.174),(.245,.160)],wc,(1,0,0),wb,'NARANJA',40,'rueda',42)
for i in range(16): a=2*math.pi*i/16;lathe('Tornillo',[(.0095,.174),(.0095,.184),(.007,.187),(0,.187)],wc+V((0,.268*math.cos(a),.268*math.sin(a))),(1,0,0),wb,'CROMO',6,'rueda')
for i in range(6):
    a=2*math.pi*i/6;T=M.Rotation(a,4,'X');v=[];S_=[(.045,.040,.108),(.090,.030,.100),(.150,.029,.084),(.200,.036,.074),(.238,.050,.070)]
    for h,w_,d in S_:
        for x_,y_ in((d-.05,-w_),(d-.012,-w_),(d,-w_*.62),(d-.012,-w_*.20),(d-.012,w_*.20),(d,w_*.62),(d-.012,w_),(d-.05,w_)): v.append(wc+T@V((x_,y_,h)))
    add('Radio',v,[tuple(range(8)),tuple(range(32,40))]+[(b*8+q_,b*8+(q_+1)%8,b*8+8+(q_+1)%8,b*8+8+q_) for b in range(4) for q_ in range(8)],wb,'LLANTA',0,36,g='rueda')
lathe('Buje',[(.092,.03),(.092,.088),(.086,.096),(.066,.100),(.054,.106),(.052,.148),(.046,.160),(.030,.166),(0,.166)],wc,(1,0,0),wb,'METAL',26,'rueda',35)
for i in range(8): a=2*math.pi*(i+.5)/8;lathe('Tuerca',[(.010,.09),(.010,.112),(.007,.118),(0,.118)],wc+V((0,.077*math.cos(a),.077*math.sin(a))),(1,0,0),wb,'CROMO',6,'rueda')
tot={}
for o in OBJ: tot[o['g']]=tot.get(o['g'],0)+sum(len(p.vertices)-2 for p in o.data.polygons)
print('PARTES',len(OBJ),'TRIS',tot,'total con 5 ruedas',tot['car']+tot['mec']+5*tot['rueda'])
json.dump(AN,open('an.json','w'))

# ---------------- datos para bake.py (propios de cada vehiculo)
PADRE={k:'eje_'+k.split('_')[1][0] for k in AN}
LIV=dict(prefijo='',z0=.7,z1=2.3,tz0=.97,tz1=1.67,tw=1.6,y_tras=1.95,frente=((.006,.069,.076),1.17))
SUCIO=1;ZS=(1.42,.55,1.75,.90);COLOR={}
RUEDAS=[('FR',-TR,AF,1),('RL',TR,AR,0),('RR',-TR,AR,1)]
def ESQUELETO():
    B=[('CTRL',(0,0,0),(0,.8,0),None,0),('chasis',(0,0,.9),(0,.5,.9),'CTRL',1)]
    for t,y in(('F',AF),('R',AR)):
        B.append(('eje_'+t,(0,y,R),None,'chasis',1))
        for s,L in((1,'L'),(-1,'R')):
            if t=='F': B.append(('mangueta_'+L,(s*.68,y,R),None,'eje_F',1))
            B.append(('rueda_'+t+L,(s*TR,y,R),None,'mangueta_'+L if t=='F' else 'eje_R',1))
    B+=[('barra_dir',(0,AF+.225,R),None,'eje_F',1),('capo',(0,-.81,1.55),None,'chasis',1),('porton',(0,2.10,1.04),None,'chasis',1),('volante',tuple(c),tuple(V(c)+V(ax)*.2),'chasis',1)]
    return B+[('puerta_'+L,(s*.785,-.785,1.3),None,'chasis',1) for s,L in((1,'L'),(-1,'R'))]
PROPS=[('direccion',-1,1,'-1 derecha, 1 izquierda'),('giro_ruedas',-1000,1000,'vueltas'),('capo',0,1,''),('puerta_L',0,1,''),('puerta_R',0,1,''),('porton',0,1,'')]
DRIVERS=[('mangueta_L','rotation_euler',2,'direccion','v*0.56'),('mangueta_R','rotation_euler',2,'direccion','v*0.56'),('barra_dir','location',0,'direccion','-0.225*sin(v*0.56)'),('volante','rotation_euler',1,'direccion','v*4.5'),
 ('capo','rotation_euler',0,'capo','-v*0.95'),('porton','rotation_euler',0,'porton','-v*1.5'),('puerta_L','rotation_euler',2,'puerta_L','-v*1.1'),('puerta_R','rotation_euler',2,'puerta_R','v*1.1')]+[('rueda_'+x,'rotation_euler',0,'giro_ruedas','v*6.28319') for x in('FL','FR','RL','RR')]
LIMITES=[('eje_F',-.20,.15,.30),('eje_R',-.20,.15,.30)]

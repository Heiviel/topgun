import os,random;RUTA=os.getcwd()+'/'
from PIL import Image,ImageDraw,ImageFont
S=230;A=12.6;random.seed(7);BA=(198,193,177);GR=(56,59,66);MO=(222,146,26);LI=(112,109,101);RO=(196,52,34);CL=(222,218,205)
FT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'letras','DejaVuSansCondensed-BoldOblique.ttf')
lerp=lambda a,b,t:a+(b-a)*t
def tono(k=9): d=random.randint(-k,k);return tuple(max(0,min(255,c+d+random.randint(-2,2))) for c in BA)
def lienzo(h,P,espejo=0):
    im=Image.new('RGB',(int(A*S),int(h*S)),BA);d=ImageDraw.Draw(im)
    def pl(q,c): d.polygon([P(*p) for p in q],fill=c)
    def ln(q,c=LI,g=2): d.line([P(*p) for p in q],fill=c,width=g,joint='curve')
    def rem(a,b,paso=.07,off=.03):   # fila de remaches junto a una junta
        L=((b[0]-a[0])**2+(b[1]-a[1])**2)**.5;n=int(L/paso)
        if L<.1: return
        nx,ny=-(b[1]-a[1])/L*off,(b[0]-a[0])/L*off
        for i in range(n):
            t=(i+.5)/n;x,y=P(lerp(a[0],b[0],t)+nx,lerp(a[1],b[1],t)+ny);d.ellipse([x-1.2,y-1.2,x+1.2,y+1.2],fill=LI)
    def panel(q,k=9,re=1):
        pl(q,tono(k));ln(q+q[:1])
        if re:
            for i in range(len(q)): rem(q[i],q[(i+1)%len(q)])
    def tx(t,x,y,h,c,rot=0):
        f=ImageFont.truetype(FT,max(8,int(h*S*1.38)));b=d.textbbox((0,0),t,font=f);L=Image.new('L',(b[2]-b[0]+8,b[3]-b[1]+8),0);ImageDraw.Draw(L).text((4-b[0],4-b[1]),t,font=f,fill=255);L=(L.transpose(Image.FLIP_LEFT_RIGHT) if espejo else L).rotate(rot,expand=True,resample=Image.BICUBIC);X,Y=P(x,y);im.paste(c,(int(X-L.width/2),int(Y-L.height/2)),L)
    return im,d,pl,ln,rem,panel,tx
def avispa(pl,x0,x1,y0,y1,n):   # franjas de aviso
    pl([(x0,y0),(x1,y0),(x1,y1),(x0,y1)],MO);q=(x1-x0)/n;h=(y1-y0)
    for i in range(n): a=x0+i*q;pl([(a,y0),(a+q*.5,y0),(min(x1,a+q*.5+h*.6),y1),(min(x1,a+h*.6),y1)],GR)
# ---------------- vista superior
P=lambda x,y:((x+A/2)*S,(y+A/2)*S);im,d,pl,ln,rem,panel,tx=lienzo(A,P,1)
from numpy import interp
LE=lambda x:float(interp(x,[1.9,2.7,3.5,4.5,5.55],[-.30,-.76,-1.25,-1.88,-2.55]));TE=lambda x:float(interp(x,[1.9,2.7,3.5,4.5,5.55],[2.35,1.78,1.05,.0,-1.25]))
Y=lambda x,c:LE(x)+(TE(x)-LE(x))*c
for s in(1,-1):
    xs=[1.9,2.55,3.1,3.7,4.3,4.9,5.55];cs=[.10,.30,.52,.74,1.0]
    for a,b in zip(xs,xs[1:]):
        for i,(c0,c1) in enumerate(zip(cs,cs[1:])):
            if random.random()<.25 and i<2: continue
            panel([(s*a,Y(a,c0)),(s*b,Y(b,c0)),(s*b,Y(b,c1)),(s*a,Y(a,c1))],8)
    for a,b,c in((4.42,4.66,MO),(4.72,4.79,MO)): pl([(s*a,Y(a,.105)),(s*b,Y(b,.105)),(s*b,Y(b,1.05)),(s*a,Y(a,1.05))],c)
    pl([(s*2.0,Y(2.0,.12)),(s*2.42,Y(2.42,.12)),(s*2.42,Y(2.42,1.02)),(s*2.0,Y(2.0,1.02))],GR)
    for k in range(3): x=5.0+k*.13;pl([(s*x,Y(x,.30)),(s*(x+.05),Y(x+.05,.30)),(s*(x+.05),Y(x+.05,.62)),(s*x,Y(x,.62))],GR)
    # gondola
    for a,b in((-2.4,-1.0),(-1.0,-.3),(-.3,.285),(.285,1.0),(1.0,1.6),(1.6,2.165),(2.165,3.06)):
        for u,v in((.94,1.42),(1.42,1.92),(1.92,2.40)): panel([(s*u,a),(s*v,a),(s*v,b),(s*u,b)],7)
    pl([(s*1.52,-1.45),(s*1.80,-1.45),(s*1.80,2.10),(s*1.52,2.10)],GR);pl([(s*1.83,-1.45),(s*1.87,-1.45),(s*1.87,2.10),(s*1.83,2.10)],MO)
    for y in(-1.2,-.4,.4,1.2): tx('NO PISAR',s*1.30,y,.055,GR,90)
    avispa(pl,1.0 if s>0 else -2.35,2.35 if s>0 else -1.0,2.86,3.04,14)
tx('07',3.42,.02,.92,GR);tx('VENCEJO',-3.42,-.05,.24,GR,0);pl([(-3.95,.22),(-2.9,.22),(-2.9,.27),(-3.95,.27)],MO)
for a,b in((-4.85,-4.2),(-4.2,-3.35),(-3.35,-1.34),(-1.34,-.5),(-.5,.305),(.305,1.1),(1.1,2.055),(2.055,2.9),(2.9,4.1)):
    for u,v in((-.9,-.30),(-.30,.30),(.30,.9)): panel([(u,a),(v,a),(v,b),(u,b)],7)
pl([(-.9,-4.72),(.9,-4.72),(.9,-4.52),(-.9,-4.52)],MO);pl([(-.9,-4.46),(.9,-4.46),(.9,-4.41),(-.9,-4.41)],MO)
pl([(-.17,-4.41),(.17,-4.41),(.26,-3.36),(-.26,-3.36)],GR);tx('07',0,-3.85,.24,CL)
for x in(-.55,.55): tx('RESCATE',x,-.62,.075,RO);pl([(x-.10,-.72),(x+.10,-.72),(x,-.86)],RO)
pl([(-.9,2.75),(.9,2.75),(.9,2.95),(-.9,2.95)],MO);im.save(RUTA+'vencejo_sup.png')
# ---------------- laterales
for right in(0,1):
    sg=-1 if right else 1;P=lambda y,z:((sg*y+A/2)*S,(3.9-z)*S);im,d,pl,ln,rem,panel,tx=lienzo(3.3,P)
    for a,b in((-5.5,-4.855),(-4.855,-4.1),(-4.1,-3.355),(-3.355,-2.7),(-2.7,-2.0),(-2.0,-1.345),(-1.345,-.8),(-.8,-.3),(-.3,.3),(.3,1.0),(1.0,1.55),(1.55,2.16),(2.16,2.6),(2.6,3.06),(3.06,4.1)):
        for u,v in((.9,1.42),(1.42,1.80),(1.80,2.6)): panel([(a,u),(b,u),(b,v),(a,v)],8)
    pl([(-4.72,.9),(-4.52,.9),(-4.52,2.5),(-4.72,2.5)],MO);pl([(-4.46,.9),(-4.41,.9),(-4.41,2.5),(-4.46,2.5)],MO)
    tx('07',-3.95,1.62,.30,GR);tx('VENCEJO',-2.95,1.52,.13,GR);pl([(-3.35,1.405),(-1.36,1.405),(-1.36,1.43),(-3.35,1.43)],MO)
    tx('RESCATE',-1.72,1.78,.065,RO);pl([(-1.86,1.70),(-1.58,1.70),(-1.72,1.60)],RO)
    # gondola: toma y tobera
    pl([(-1.5,1.60),(3.06,1.60),(3.06,1.66),(-1.5,1.66)],MO);pl([(-.9,1.70),(-.55,1.70),(-.55,2.02),(-.9,2.02)],RO);tx('PELIGRO',-.725,1.90,.052,CL);tx('TOMA',-.725,1.80,.052,CL)
    pl([(2.86,1.1),(3.05,1.1),(3.05,2.4),(2.86,2.4)],MO)
    for k in range(9): z=1.12+k*.14;pl([(2.86,z),(3.05,z+.08),(3.05,z+.15),(2.86,z+.07)],GR)
    # derivas
    T=lambda h,c:((1.35+h/1.65*1.37)+c*((3.10+h/1.65*.62)-(1.35+h/1.65*1.37)),2.24+h*.914)
    q=lambda h0,h1,c0,c1:[T(h0,c0),T(h0,c1),T(h1,c1),T(h1,c0)]
    for h0,h1 in((-.1,.26),(.26,.7),(.7,1.15),(1.15,1.75)):
        for c0,c1 in((-.02,.4),(.4,.71),(.71,1.03)): panel(q(h0,h1,c0,c1),8)
    pl(q(1.22,1.75,-.05,1.1),GR);pl(q(1.13,1.18,-.05,1.1),MO);pl(q(.255,.31,-.05,1.1),MO);tx('07',2.60,2.92,.40,GR);tx('VX',2.42,2.62,.10,GR)
    im.save(RUTA+'vencejo_lat_%s.png'%('R' if right else 'L'))
Image.new('RGB',(16,16),BA).save(RUTA+'vencejo_tras.png')

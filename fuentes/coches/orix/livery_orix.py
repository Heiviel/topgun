"""Pintura de ORIX: juntas, remaches, desgaste suave y rotulos propios. metros -> px."""
import os,random
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageChops
random.seed(7);S=600;LY=6.0;Z0,Z1=.95,2.45;W,H=int(LY*S),int((Z1-Z0)*S)
G=(97,113,118);GO=(84,100,106);GC=(112,127,130);CR=(226,220,203);OC=(222,152,40);BK=(30,34,37);RO=(178,62,34)
F=os.path.join(os.path.dirname(os.path.abspath(__file__)),'letras','DejaVuSansCondensed-BoldOblique.ttf');F2=os.path.join(os.path.dirname(F),'LiberationSansNarrow-BoldItalic.ttf')
def base(w,h):
    im=Image.new('RGB',(w,h),G)
    for esc_,c,a in((60,GC,70),(160,GO,90)):
        n=Image.effect_noise((max(2,w//esc_),max(2,h//esc_)),90).resize((w,h),Image.BICUBIC).point(lambda v:int(max(0,min(255,(v-110)*3))*a/255));im.paste(c,(0,0),n)
    return im
def texto(im,t,x,y,h,c,f=F2,anc=.5):
    ft=ImageFont.truetype(f,int(h*S*1.38));d=ImageDraw.Draw(im);b=d.textbbox((0,0),t,font=ft);d.text((x-(b[2]-b[0])*anc-b[0],y-(b[3]+b[1])/2),t,font=ft,fill=c)
def emblema(im,x,y,h,c):    # cabeza de orix: dos cuernos y mascara en un escudo
    k=8;n=int(h*S)*k//4;L=Image.new('L',(n,n),0);d=ImageDraw.Draw(L);p=lambda P:[(a*n,b*n) for a,b in P]
    d.polygon(p([(.14,.06),(.86,.06),(.86,.60),(.50,.98),(.14,.60)]),fill=255);d.polygon(p([(.19,.11),(.81,.11),(.81,.575),(.50,.905),(.19,.575)]),fill=0)
    for s in(-1,1):
        q=lambda P:p([(.5+s*a,b) for a,b in P]);d.polygon(q([(.045,.46),(.095,.44),(.245,.155),(.215,.150)]),fill=255);d.polygon(q([(.10,.47),(.21,.44),(.23,.48),(.11,.53)]),fill=255)
        d.polygon(q([(.0,.45),(.085,.48),(.095,.56),(.050,.76),(.0,.80)]),fill=255);d.polygon(q([(.030,.56),(.075,.545),(.045,.66)]),fill=0)
    m=int(h*S);L=L.resize((m,m),Image.LANCZOS);im.paste(c,(int(x-m/2),int(y-m/2)),L)
def junta(d,P,w=5):
    d.line(P,fill=(46,54,58),width=w,joint='curve');d.line([(x+3,y+4) for x,y in P],fill=(130,145,148),width=2)
def rem(d,x,y): d.ellipse([x-5,y-5,x+5,y+5],fill=(58,67,71));d.ellipse([x-3,y-4,x+3,y+2],fill=(128,140,142))
def lateral(der):
    im=base(W,H);d=ImageDraw.Draw(im);s=-1 if der else 1;P=lambda y,z:((s*y+LY/2)*S,(Z1-z)*S);pl=lambda q,c:d.polygon([P(*p) for p in q],fill=c)
    pl([(-.78,1.30),(.53,1.30),(.80,1.30),(1.38,1.60),(1.38,1.665),(.79,1.415),(-.78,1.415)],BK)                      # bajo oscuro
    pl([(-.78,1.415),(.79,1.415),(1.38,1.665),(1.38,1.683),(.785,1.432),(-.78,1.432)],OC)
    for q in([(-2.02,1.10),(-1.93,1.40),(-1.93,1.70)],[(-1.93,1.52),(-1.50,1.56),(-1.16,1.52)],[(-1.16,1.10),(-1.16,1.80)],[(-.66,1.47),(-.66,1.78),(-.14,1.79),(-.14,1.47),(-.66,1.47)],[(.62,1.47),(.62,1.80),(1.16,1.84),(1.28,1.80),(1.28,1.66),(.80,1.47),(.62,1.47)],[(1.62,1.62),(1.62,1.99)],[(2.10,1.62),(2.10,1.99)],[(1.62,1.78),(1.38,1.78)]): junta(d,[P(*p) for p in q])
    for a,b,n in(((-1.90,1.55),(-1.52,1.585),6),((-1.13,1.40),(-1.13,1.74),7),((-.63,1.75),(-.18,1.76),7),((-.63,1.50),(-.18,1.50),7),((.66,1.50),(.80,1.50),3),((.86,1.53),(1.25,1.69),6),((1.42,1.74),(1.58,1.74),3),((2.14,1.70),(2.14,1.93),4),((2.48,1.74),(2.48,1.93),4),((-.74,1.46),(-.74,1.78),6),((.49,1.46),(.49,1.80),6)):
        for i in range(n): t=i/(n-1);rem(d,*P(a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t))
    emblema(im,*P(-.40,1.625),.235,CR);texto(im,'ORIX',*P(-1.36,1.655),.085,CR,F);texto(im,'EXPLORACION',*P(-1.36,1.590),.022,CR)
    texto(im,'07',*P(.93,1.675),.175,CR,F);texto(im,'UNIDAD SUR',*P(.33,1.735),.026,CR);texto(im,'TIRAR Y GIRAR',*P(.34,1.545),.018,OC)
    texto(im,'NO PISAR',*P(-.98,1.475),.020,CR);texto(im,'24V',*P(1.52,1.835),.030,CR);0
    pl([(.24,1.700),(.43,1.700),(.43,1.692),(.24,1.692)],OC)
    im.save('lat_%s.png'%('R' if der else 'L'))
lateral(0);lateral(1)
w,h=int(2.4*S),int(LY*S);im=base(w,h);d=ImageDraw.Draw(im);Q=lambda x,y:((x+1.2)*S,(y+LY/2)*S)
for x in(-.33,.33): junta(d,[Q(x,-2.25),Q(x*1.1,-1.0)])
junta(d,[Q(-.62,-1.98),Q(.62,-1.98)]);junta(d,[Q(-.70,-1.30),Q(-.36,-1.30)]);junta(d,[Q(.36,-1.30),Q(.70,-1.30)])
for s in(-1,1):
    for i in range(9): rem(d,*Q(s*(.375+.03*i/8),-1.92+i*.075))
    for i in range(5): rem(d,*Q(s*(.42+i*.05),-1.335))
d.rectangle([*Q(-.30,-2.16),*Q(-.255,-1.52)],fill=CR);d.rectangle([*Q(-.235,-2.16),*Q(-.22,-1.52)],fill=OC)
t=Image.new('RGB',(400,200),G);emblema(im,*Q(.06,-1.80),.24,CR);im.save('sup.png')
im=base(int(1.6*S),int(.6*S));im.save('tras.png')

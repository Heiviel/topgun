import os;RUTA=os.getcwd()+'/'
from PIL import Image,ImageDraw,ImageFont
import glob
S=600;W,H=5*S,int(1.3*S);AM=(226,155,22);NE=(20,20,22);BL=(238,232,215)
F=os.path.join(os.path.dirname(os.path.abspath(__file__)),'letras','LiberationSansNarrow-BoldItalic.ttf')
def side(right):
    im=Image.new('RGB',(W,H),AM);d=ImageDraw.Draw(im);s=-1 if right else 1;P=lambda y,z:((s*y+2.5)*S,(1.4-z)*S);pl=lambda q,c:d.polygon([P(*p) for p in q],fill=c)
    pl([(-2.5,.1),(2.5,.1),(2.5,.30),(-2.5,.30)],NE);pl([(-2.5,.315),(2.5,.315),(2.5,.33),(-2.5,.33)],NE)
    pl([(1.62,.33),(1.80,.33),(1.99,1.4),(1.81,1.4)],NE);pl([(1.84,.33),(1.88,.33),(2.07,1.4),(2.03,1.4)],NE)
    x,q=P(.03,.60);R=.185*S;d.ellipse([x-R,q-R,x+R,q+R],fill=BL)
    def t(tx,y,z,h,c):
        ft=ImageFont.truetype(F,int(h*S*1.38));b=d.textbbox((0,0),tx,font=ft);x,q=P(y,z);d.text((x-(b[0]+b[2])/2,q-(b[1]+b[3])/2),tx,font=ft,fill=c)
    t('07',.03,.60,.215,NE);t('LINCE',-.80,.405,.05,NE);im.save(RUTA+'lince_lat_%s.png'%('R' if right else 'L'))
side(0);side(1)
w,h=int(2.4*S),5*S;im=Image.new('RGB',(w,h),AM);d=ImageDraw.Draw(im)
for a,b in((.055,.255),(.275,.290)):
    for s in(-1,1): d.rectangle([(min(s*a,s*b)+1.2)*S,0,(max(s*a,s*b)+1.2)*S,h],fill=NE)
im.save(RUTA+'lince_sup.png')
im=Image.new('RGB',(int(1.8*S),int(.6*S)),AM);d=ImageDraw.Draw(im);d.rectangle([0,int(.52*S),1.8*S,.6*S],fill=NE);im.save(RUTA+'lince_tras.png')

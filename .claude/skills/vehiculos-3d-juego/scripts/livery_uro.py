import os;RUTA=os.getcwd()+'/'
from PIL import Image,ImageDraw,ImageFont
import glob
S=600;W,H=5*S,int(1.3*S);AM=(20,82,89);NE=(18,20,22);CR=(233,224,200);BR=(196,128,62)
F=os.path.join(os.path.dirname(os.path.abspath(__file__)),'letras','DejaVuSansCondensed-BoldOblique.ttf')
def side(right):
    im=Image.new('RGB',(W,H),AM);d=ImageDraw.Draw(im);s=-1 if right else 1;P=lambda y,z:((s*y+2.5)*S,(1.4-z)*S);pl=lambda q,c:d.polygon([P(*p) for p in q],fill=c)
    pl([(-2.5,.1),(2.5,.1),(2.5,.265),(-2.5,.265)],NE);pl([(-2.5,.278),(2.5,.278),(2.5,.290),(-2.5,.290)],BR)
    # cuna crema que nace en la aleta y se abre hacia atras
    pl([(-1.0,.735),(2.5,.60),(2.5,.80),(-1.0,.765)],CR);pl([(-1.0,.712),(2.5,.555),(2.5,.578),(-1.0,.721)],BR)
    def t(tx,y,z,h,c,b_=0,k=1):
        ft=ImageFont.truetype(F,int(h*S*1.38));b=d.textbbox((0,0),tx,font=ft,stroke_width=b_);x,q=P(y,z);d.text((x-(b[0]+b[2])/2,q-(b[1]+b[3])/2),tx,font=ft,fill=c,stroke_width=b_,stroke_fill=AM)
    t('61',.06,.545,.36,CR,16);t('URO R',-.765,.36,.040,CR);im.save(RUTA+'uro_lat_%s.png'%('R' if right else 'L'))
side(0);side(1)
w,h=int(2.4*S),5*S;im=Image.new('RGB',(w,h),AM);d=ImageDraw.Draw(im)
for a,b,c in((-.30,.30,NE),(-.335,-.312,BR),(.312,.335,BR),(.38,.50,CR)): d.rectangle([(a+1.2)*S,0,(b+1.2)*S,h],fill=c)
im.save(RUTA+'uro_sup.png')
im=Image.new('RGB',(int(1.8*S),int(.6*S)),AM);d=ImageDraw.Draw(im);d.rectangle([0,int(.50*S),1.8*S,.6*S],fill=NE);im.save(RUTA+'uro_tras.png')

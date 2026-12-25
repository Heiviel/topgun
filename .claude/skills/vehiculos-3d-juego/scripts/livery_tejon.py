import os;RUTA=os.getcwd()+'/';os.makedirs(RUTA+'out',exist_ok=True)
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import glob,subprocess
# metros -> px. lateral: u de -2.5..2.5 (y), z 0.7..2.3 ; superior: x -1.2..1.2, y -2.5..2.5
S=500;W,H=5*S,int(1.6*S);OR=(222,84,16);CR=(236,224,196);TE=(18,74,78);BK=(22,23,25)
F=os.path.join(os.path.dirname(os.path.abspath(__file__)),'letras','LiberationSansNarrow-BoldItalic.ttf')
def side(right):
    im=Image.new('RGB',(W,H),OR);d=ImageDraw.Draw(im);s=-1 if right else 1
    P=lambda y,z:((s*y+2.5)*S,(2.3-z)*S)
    pl=lambda pts,c:d.polygon([P(*p) for p in pts],fill=c)
    pl([(-2.5,.7),(2.5,.7),(2.5,1.13),(.55,1.13),(-.35,1.20),(-2.5,1.20)],TE)                # bajo oscuro
    pl([(-2.5,1.20),(-.35,1.20),(.55,1.13),(2.5,1.13),(2.5,1.165),(.56,1.165),(-.34,1.235),(-2.5,1.235)],CR)
    for a in(.70,.86,1.02): pl([(a,1.165),(a+.09,1.165),(a+.40,1.60),(a+.31,1.60)],CR if a<1 else TE)   # galones de la caja
    pl([(-.5,1.75),(.7,1.75),(.7,2.3),(-.5,2.3)],CR)
    def txt(t,y,z,h,c,sk=0):
        ft=ImageFont.truetype(F,int(h*S*1.38));b=d.textbbox((0,0),t,font=ft);L=Image.new('L',(b[2]-b[0]+40,b[3]-b[1]+10),0);ImageDraw.Draw(L).text((20-b[0],5-b[1]),t,font=ft,fill=255)
        if sk: L=L.transform(L.size,Image.AFFINE,(1,sk,-sk*L.size[1]/2,0,1,0),Image.BICUBIC)
        x,q=P(y,z);im.paste(c,(int(x-L.size[0]/2),int(q-L.size[1]/2)),L)
    txt('23',-.17,1.375,.235,CR,.2);txt('TEJON',-1.12,1.375,.075,CR,.2);txt('4x4',1.86,1.36,.09,CR,.2)
    im.save('lat_%s.png'%('R' if right else 'L'))
side(False);side(True)
w,h=int(2.4*S),5*S;im=Image.new('RGB',(w,h),OR);d=ImageDraw.Draw(im);R=lambda x0,y0,x1,y1,c:d.rectangle([(x0+1.2)*S,(y0+2.5)*S,(x1+1.2)*S,(y1+2.5)*S],fill=c)
R(-1.2,-.62,1.2,.75,CR);R(-.27,-2.5,.27,-.62,TE);R(-.31,-2.5,-.285,-.62,CR);R(.285,-2.5,.31,-.62,CR);R(-.27,-.62,.27,.75,OR)
im.save('sup.png')
im=Image.new('RGB',(int(1.6*S),int(.7*S)),OR);d=ImageDraw.Draw(im);ft=ImageFont.truetype(F,int(.17*S*1.38));b=d.textbbox((0,0),'TEJON',font=ft)
d.rectangle([0,int(.52*S),1.6*S,.7*S],fill=TE);d.rectangle([0,int(.495*S),1.6*S,.52*S],fill=CR);d.text((.8*S-(b[2]+b[0])/2,.28*S-(b[3]+b[1])/2),'TEJON',font=ft,fill=CR);im.save('tras.png')

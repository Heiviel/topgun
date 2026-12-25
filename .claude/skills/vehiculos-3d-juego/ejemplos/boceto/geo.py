import numpy as np,json,math
from scipy.spatial.transform import Rotation as R
J=json.load(open('/home/claude/nave2/fitf.json'));Rm=R.from_rotvec(J['rv']).as_matrix();T=np.array(J['t']);F=J['f'];CAM=-Rm.T@T;YC,H,RO=J['yc'],J['h'],J['ro']
def ray(px,py): d=Rm.T@np.array([(px-321.5)/F,(py-325)/F,1]);return CAM,d/np.linalg.norm(d)
def pix(X): c=Rm@np.asarray(X,float)+T;return F*c[0]/c[2]+321.5,F*c[1]/c[2]+325
def loc2w(x,u,w,s=-1): return np.array([x,s*(YC+u*math.cos(RO)+w*math.sin(RO)),-u*math.sin(RO)+w*math.cos(RO)])
def topz(u,n=2.7): return H*max(0,1-min(1,abs(u))**n)**(1/n)
def un(px,py):   # pixel casco B -> (x,u) sobre la piel superior
    o,d=ray(px,py);yh=np.array([0,-math.cos(RO),-math.sin(RO)]);zh=np.array([0,-math.sin(RO),math.cos(RO)]);c=np.array([0,-YC,0])
    f=lambda t:(lambda p:((p-c)@zh)-topz((p-c)@yh))(o+d*t)
    t=((c-o)@zh+H*1.3)/(d@zh);t0=t;
    for i in range(400):
        if f(t)<=0: break
        t+=.004
    p=o+d*t;return round(float(p[0]),2),round(float((p-c)@yh),2)
def onplane(px,py,p0,n): o,d=ray(px,py);t=((np.array(p0)-o)@n)/(d@n);return o+d*t

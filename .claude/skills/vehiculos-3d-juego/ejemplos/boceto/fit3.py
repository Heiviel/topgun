import numpy as np,json,math
from scipy.optimize import least_squares
from scipy.spatial.transform import Rotation as R
J=json.load(open('fit.json'))
exec(open('fit.py').read().split("names=list(P)")[0]); 
for k in('boom_r','hinge_cab','eng_r_in','eng_f_in','eng_f_out','eng_r_out','hatch'): P.pop(k)
P.update(flO=((568,123),(377,57)),cab_r=((364,225),(302,202)),cabtop=((351,211),(323,200)),spineR=((386,172),(358,163)),nlow=((303,290),(281,277)),ball=((267,349),(222,325)))
K=dict(t1i=((428,200),(320,169)),t1o=((451,214),(301,170)),t1f=((420,238),(291,194)),sqif=((436,260),(255,210)),sqof=((466,287),(232,212)),sqor=((488,256),(264,182)),t2i=((425,276),(236,222)),t2o=((452,300),(218,224)),t2f=((413,324),(202,250)),pfo=((440,353),(176,262)),trk=((331,355),(182,296)),circF=((330,455),(101,354)),circR=((335,357),(167,287)),bandi=((243,418),(138,366)),bando=((335,492),(68,370)),sqh=((351,304),(236,258)),warn=((241,452),(97,394)))
nP,nK=list(P),list(K)
def skin(u,h,n=2.7): return h*np.maximum(0,1-np.minimum(1,np.abs(u))**n)**(1/n)
def L(x,u,w,s,g): 
    yc,h,ro,k,ky=g;return np.array([x,s*(yc+ky*x+u*np.cos(ro)+w*np.sin(ro)),k*x-u*np.sin(ro)+w*np.cos(ro)])
def model(p):
    g=p[7:12];xs=[0,p[12],p[13]];X=[];Y=[];o=14
    for i,n in enumerate(nP):
        a=p[o+3*i:o+3*i+3];X+=[[a[0],-a[1],a[2]],a];Y+=P[n]
    o+=3*len(nP)
    for i,n in enumerate(nK):
        x,u=p[o+2*i:o+2*i+2]
        for s,q in zip((-1,1),K[n]): X.append(L(x,u,skin(u,g[1]),s,g));Y.append(q)
    for i,u,w,b,a in Q:
        for s,q in((-1,b),(1,a)): X.append(L(xs[i],u,w*g[1] if abs(w)==1 and u==0 else skin(u,g[1]),s,g));Y.append(q)
    c=R.from_rotvec(p[:3]).apply(np.array(X))+p[3:6];f=np.exp(p[6])
    return np.stack([f*c[:,0]/c[:,2]+321.5,f*c[:,1]/c[:,2]+325],1)-np.array(Y,float)
f=lambda p:np.concatenate([model(p).ravel(),[(p[6]-np.log(FF))*200,(p[8]-HH)*HW,p[11]*KY,(p[10]-KK)*400]])
g0=[J['yc'],J['h'],J['ro'],.05,0]
p0=J['rv']+J['t']+[np.log(J['f'])]+g0+[1,4.1]
for n in nP: p0+=J['pts'].get(n,[5,1,1])
for n in nK: p0+=[4,0]
r=least_squares(f,p0,loss='soft_l1',f_scale=4,max_nfev=3000);p=r.x;e=model(p);d=np.hypot(*e.T);print('rms',np.sqrt((d**2).mean()),'mediana',np.median(d),'F',np.exp(p[6]),'yc h roll k ky',p[7:12].round(3),np.degrees(p[9]),'xs',p[12:14])
o=14;pts={}
for i,n in enumerate(nP): pts[n]=p[o+3*i:o+3*i+3].tolist();print(n,np.round(pts[n],2),d[2*i:2*i+2].round(1))
o+=3*len(nP);b=2*len(nP)
for i,n in enumerate(nK): print(n,p[o+2*i:o+2*i+2].round(2),d[b+2*i:b+2*i+2].round(1))
print(d[-14:].round(1))
json.dump(dict(rv=p[:3].tolist(),t=p[3:6].tolist(),f=float(np.exp(p[6])),yc=p[7],h=p[8],ro=p[9],k=p[10],ky=p[11],pts=pts),open('fit2_%s.json'%TAG+'','w'))

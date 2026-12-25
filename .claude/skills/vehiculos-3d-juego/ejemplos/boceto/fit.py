import numpy as np,json
from scipy.optimize import least_squares
from scipy.spatial.transform import Rotation as R
# pares (B lado -Y, A lado +Y) puntos simetricos libres
P={'alaT_tip1':((578,198),(229,78)),'alaT_tip2':((598,170),(250,57)),'ala_tip1':((595,323),(192,178)),'ala_tip2':((611,297),(212,157)),'ala_root':((472,341),(205,225)),
'eng_f_out':((507,237),(252,156)),'eng_f_in':((456,236),(290,180)),'eng_r_out':((558,175),(308,96)),'eng_r_in':((455,182),(398,160)),'gun':((147,513),(63,476)),'gun_mid':((163,498),(74,460)),
'nose':((307,278),(281,270)),'hatch':((325,406),(140,328)),'boom_r':((428,177),(357,145)),'hinge_cab':((365,240),(302,202))}
# seccion: (x idx,u,w) -> pix B,A
Q=[(0,-1,0,(184,462),(121,430)),(0,1,0,(315,556),(10,428)),(0,0,1,(256,485),(67,404)),(0,0,-1,(243,531),(62,447)),
(1,-1,0,(223,408),(165,380)),(1,1,0,(344,513),(57,374)),(2,.15,1,(405,330),(215,253))]
names=list(P);n0=7+4+2
def unpack(p):
    rv,t,f=p[:3],p[3:6],np.exp(p[6]);yc,h,ro=p[7:10];return rv,t,f,yc,h,ro,[0,p[11],p[12]],p[13:].reshape(-1,3)
def proj(X,rv,t,f):
    c=R.from_rotvec(rv).apply(np.atleast_2d(X))+t;return np.stack([f*c[:,0]/c[:,2]+321.5,f*c[:,1]/c[:,2]+325],1)
def sec(x,u,w,s,yc,h,ro):
    o=u*np.cos(ro)+w*h*np.sin(ro);z=-u*np.sin(ro)+w*h*np.cos(ro);return [x,s*(yc+o),z]
def res(p,full=False):
    rv,t,f,yc,h,ro,xs,F=unpack(p);r=[]
    X=[];Y=[]
    for i,n in enumerate(names):
        for s,q in zip((-1,1),P[n]): X.append([F[i,0],s*F[i,1],F[i,2]]);Y.append(q)
    for i,u,w,b,a in Q:
        for s,q in((-1,b),(1,a)): X.append(sec(xs[i],u,w,s,yc,h,ro));Y.append(q)
    e=proj(X,rv,t,f)-np.array(Y)
    if full:return e,X
    return np.concatenate([e.ravel(),[(p[6]-np.log(900))*4,(h-.3)*10]])
best=None
for az in(20,35,50,65):
  for el in(35,50,65):
    # camara delante-arriba: mira hacia +X, lado -Y a la derecha
    a,e=np.radians(az),np.radians(el);d=np.array([np.cos(e)*np.cos(a),np.cos(e)*np.sin(a),-np.sin(e)])
    for sg in(1,-1):
        dd=d*np.array([1,sg,1]);rt=np.cross(dd,[0,0,1]);rt/=np.linalg.norm(rt);dn=np.cross(dd,rt);M=np.stack([rt,dn,dd])
        C=np.array([3.,0,0])-dd*16;p0=np.concatenate([R.from_matrix(M).as_rotvec(),-M@C,[np.log(900)],[2,.3,.2],[0],[1.5,4],np.tile([4,2,.3],len(names))])
        r=least_squares(res,p0,loss='soft_l1',f_scale=4,max_nfev=400)
        if best is None or r.cost<best.cost: best=r;print(az,el,sg,r.cost)
p=best.x;rv,t,f,yc,h,ro,xs,F=unpack(p);e,X=res(p,True)
print('rms',np.sqrt((e**2).sum(1).mean()),'f',f,'yc',yc,'h',h,'roll',np.degrees(ro),'xs',xs);Rm=R.from_rotvec(rv).as_matrix();print('cam',-Rm.T@t)
for i,n in enumerate(names): print(n,F[i].round(2),e[2*i].round(1),e[2*i+1].round(1))
print(e[2*len(names):].round(1))
json.dump(dict(rv=rv.tolist(),t=t.tolist(),f=float(f),yc=yc,h=h,ro=ro,xs=[float(x) for x in xs],pts={n:F[i].tolist() for i,n in enumerate(names)}),open('fit.json','w'))

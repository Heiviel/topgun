"""Caja de herramientas de modelado: import * desde el modelo.
PROPIO DE CADA VEHICULO (cambialo): warp() curva global, XS(z) perfil del costado, cuts() cortes, AF/AR/R/TR ejes y rueda."""
import bpy,bmesh,math,random,sys,json
from mathutils import Vector as V,Matrix as M
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene;random.seed(5)
AF,AR,R,TW,TR=-1.42,1.42,.52,.36,.90      # ejes, radio, ancho, semivia
OBJ=[];MAT={}
def mt(n):
    if n not in MAT: MAT[n]=bpy.data.materials.new(n)
    return MAT[n]
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(max(0,min(1,(x-a)/(b-a))))
def warp(p):
    x,y,z=p;ax=min(1.15,abs(x)/.78)
    y2=y+.085*ax**2.2*ss(-1.75,-2.08,y)                                  # morro curvo en planta
    y2+=.055*(abs(x)/.70)**2*ss(1.52,1.62,z)*ss(-.30,-.50,y)*(1 if y>-.90 else 0)   # parabrisas curvo
    y2-=.030*ax**2.2*ss(1.90,2.10,y)
    x2=x*(1-.040*ss(-1.35,-2.15,y)-.022*ss(1.45,2.15,y));return V((x2,y2,z))
def cuts(b,m,wide):
    xs=[q.co.x for q in b.verts];ys=[q.co.y for q in b.verts];zs=[q.co.z for q in b.verts];P=[]
    if max(xs)-min(xs)>.45 and (min(ys)<-1.95 or max(ys)>2.05 or (max(zs)>1.7 and min(ys)<-.35)): P+=[((x_,0,0),(1,0,0)) for x_ in [i*.13 for i in range(-6,7)] if min(xs)+.03<x_<max(xs)-.03]
    if wide and max(ys)-min(ys)>.5: P+=[((0,y_,0),(0,1,0)) for y_ in (-2.04,-1.96,-1.86,-1.72,-1.55,1.6,1.8,1.95,2.04) if min(ys)+.02<y_<max(ys)-.02]
    for c,nn in P: bmesh.ops.bisect_plane(b,geom=b.verts[:]+b.edges[:]+b.faces[:],plane_co=c,plane_no=nn,dist=1e-4)
def add(n,v,f,bone,m,bev=0,sm=40,seg=None,g='mec'):
    seg=seg or (3 if bev>=.02 else 2 if (g!='mec' and bev>=.006) or bev>=.012 else 1)
    me=bpy.data.meshes.new(n);me.from_pydata([tuple(map(float,p)) for p in v],[],[tuple(q) for q in f]);me.materials.append(mt(m))
    b=bmesh.new();b.from_mesh(me);bmesh.ops.remove_doubles(b,verts=b.verts,dist=1e-5);bmesh.ops.recalc_face_normals(b,faces=b.faces)
    if g=='car': cuts(b,m,m in('PINTURA','PLASTICO','CRISTAL'))
    b.to_mesh(me);b.free()
    o=bpy.data.objects.new(n,me);sc.collection.objects.link(o)
    if bev:
        q=o.modifiers.new('b','BEVEL');q.width=bev;q.segments=seg;q.limit_method='ANGLE';q.angle_limit=.5
        with bpy.context.temp_override(object=o,active_object=o): bpy.ops.object.modifier_apply(modifier='b')
    me=o.data
    if g=='car':
        for q in me.vertices: q.co=warp(q.co)
    me.shade_smooth();me.set_sharp_from_angle(angle=math.radians(sm))
    if bev:
        q=o.modifiers.new('w','WEIGHTED_NORMAL');q.keep_sharp=True;q.weight=80
        with bpy.context.temp_override(object=o,active_object=o): bpy.ops.object.modifier_apply(modifier='w')
    o['bone']=bone;o['g']=g;OBJ.append(o);return o
CUBE=[(0,1,3,2),(4,5,7,6),(0,1,5,4),(2,3,7,6),(0,2,6,4),(1,3,7,5)]
def box(n,c,s,bone,m,bev=.008,T=M(),tap=None,g='mec'):
    v=[]
    for a in(-1,1):
        for b in(-1,1):
            for d in(-1,1):
                k=tap if (tap and d>0) else (1,1);v.append(M.Translation(c)@T@V((a*s[0]/2*k[0],b*s[1]/2*k[1],d*s[2]/2)))
    return add(n,v,CUBE,bone,m,bev,g=g)
def rnd3(P,rad,k=4,closed=False):
    P=[V(p) for p in P];o=[];n=len(P)
    for i,p in enumerate(P):
        if not closed and i in(0,n-1): o.append(p);continue
        a,b=P[i-1]-p,P[(i+1)%n]-p;q=min(rad,a.length/2.05,b.length/2.05);A,B=p+a.normalized()*q,p+b.normalized()*q
        for j in range(k+1): t=j/k;o.append(A*(1-t)**2+p*2*t*(1-t)+B*t*t)
    return o
def tube(n,P,r,bone,m,k=8,g='mec'):
    P=[V(p) for p in P];k=k if k<8 else 12
    if 2<len(P)<12 and not isinstance(r,(list,tuple)): P=rnd3(P,.07 if r>.02 else .04,3)
    P=list(P);v=[];f=[];d0=(P[1]-P[0]).normalized();u=d0.orthogonal().normalized();L=len(P)
    for i,p in enumerate(P):
        a=(P[i]-P[i-1]).normalized() if i else d0;b=(P[i+1]-P[i]).normalized() if i<L-1 else a;t=(a+b).normalized()
        u=(u-t*u.dot(t)).normalized();w=t.cross(u);c=1/max(.5,a.dot(t))
        rr=r[i] if isinstance(r,(list,tuple)) else r
        v+=[p+(u*math.cos(2*math.pi*(j+.5)/k)+w*math.sin(2*math.pi*(j+.5)/k))*rr*(c if 0<i<L-1 else 1) for j in range(k)]
    f=[tuple(range(k)),tuple(range((L-1)*k,L*k))]+[(i*k+j,i*k+(j+1)%k,(i+1)*k+(j+1)%k,(i+1)*k+j) for i in range(L-1) for j in range(k)]
    return add(n,v,f,bone,m,0,50,g=g)
def lathe(n,pr,c,ax,bone,m,seg=16,g='mec',sm=40):
    seg=seg if seg in(5,6) or g=='rueda' else int(seg*1.6)   # pr (r,a) a lo largo de ax
    ax=V(ax).normalized();u=ax.orthogonal().normalized();w=ax.cross(u);k=len(pr);c=V(c)
    v=[c+ax*a+(u*math.cos(2*math.pi*i/seg)+w*math.sin(2*math.pi*i/seg))*r for i in range(seg) for r,a in pr]
    return add(n,v,[(i*k+j,((i+1)%seg)*k+j,((i+1)%seg)*k+j+1,i*k+j+1) for i in range(seg) for j in range(k-1)],bone,m,0,sm,g=g)
def thick(n,v,f,t,bone,m,bev=.006,sm=40,out=None):   # superficie -> chapa con grosor real (hacia dentro)
    me=bpy.data.meshes.new('t');me.from_pydata([tuple(p) for p in v],[],f);b=bmesh.new();b.from_mesh(me);bmesh.ops.remove_doubles(b,verts=b.verts,dist=1e-5);bmesh.ops.recalc_face_normals(b,faces=b.faces)
    if out is not None:
        s=sum((q.normal.dot(V(out))*q.calc_area() for q in b.faces))
        if s<0: bmesh.ops.reverse_faces(b,faces=b.faces)
    b.normal_update();b.verts.index_update();nv=len(b.verts);vs=[p.co.copy() for p in b.verts];ns=[]
    for p in b.verts:
        q=V();fs=[x.normal for x in p.link_faces]
        q=sum(fs,V()).normalized();ns.append(q/max(.55,min(q.dot(x) for x in fs)))
    F=[[p.index for p in q.verts] for q in b.faces];E=[(e.verts[0].index,e.verts[1].index) for e in b.edges if len(e.link_faces)==1];b.free()
    return add(n,vs+[a-c*t for a,c in zip(vs,ns)],F+[[i+nv for i in q[::-1]] for q in F]+[(a,c,c+nv,a+nv) for a,c in E],bone,m,bev,sm,g='car')
# ---------------- superficies de carroceria
ZC=1.40
def XS(z):
    if z<=1.36: return .802-.040*((1.36-z)/.36)**2
    if z<=1.56: return .802-.037*((z-1.36)/.20)**2.2
    return .765-(z-1.56)*.235+.010*math.sin(math.pi*min(1,(z-1.56)/.52))
def side(n,P,bone,m,s,t=.022,bev=.006,dx=0):
    b=bmesh.new();b.faces.new([b.verts.new((0,y,z)) for y,z in P])
    for z in(1.05,1.12,1.20,1.28,1.36,1.42,1.47,1.51,1.54,1.60,1.68,1.78,1.90,2.0): bmesh.ops.bisect_plane(b,geom=b.verts[:]+b.edges[:]+b.faces[:],plane_co=(0,0,z),plane_no=(0,0,1),dist=1e-4)
    b.verts.index_update();v=[(s*(XS(p.co.z)+dx),p.co.y,p.co.z) for p in b.verts];f=[[p.index for p in q.verts] for q in b.faces];b.free()
    return thick(n,v,f,t,bone,m,bev,30,(s,0,0))
def frame(n,A,B,t,bone,m,out,bev=.006):
    o=V(out).normalized()*.007;return aros(n,[A,entre(A,B,.30,o),entre(A,B,.78,o),B],t,bone,m,out,bev,[.018,.03,.05,.055])
def aros(n,L,t,bone,m,out,bev=.006,rad=None):   # L: contornos con igual numero de puntos; rad: radio de cada uno
    L=[rnd3(q,rad[i] if rad else .02,4,True) for i,q in enumerate(L)];k=len(L[0]);return thick(n,[p for q in L for p in q],[(a*k+i,a*k+(i+1)%k,(a+1)*k+(i+1)%k,(a+1)*k+i) for a in range(len(L)-1) for i in range(k)],t,bone,m,bev,34,out)
def entre(A,B,t,d=(0,0,0)): return [V(a).lerp(V(b),t)+V(d) for a,b in zip(A,B)]
def grid(n,G,t,bone,m,out,bev=.006): c=len(G[0]);return thick(n,[p for r in G for p in r],[(i*c+j,i*c+j+1,(i+1)*c+j+1,(i+1)*c+j) for i in range(len(G)-1) for j in range(c-1)],t,bone,m,bev,30,out)
def glass(n,P,bone,out,t=.006):
    P=rnd3(P,.055,4,True);return thick(n,P,[tuple(range(len(P)))],t,bone,'CRISTAL',0,30,out)
# ---- herramientas para carrocerias curvas: superficie maestra f(u,v) y paneles recortados sobre ella
def piel(n,P,f,us,vs,t,bone,m,out,bev=.005,sm=38):
    """P: contorno 2D (u,v). Se corta en us/vs, se proyecta con f y se le da grosor: las juntas entre paneles casan siempre."""
    b=bmesh.new();b.faces.new([b.verts.new((p[0],p[1],0)) for p in P])
    for ax,L in((0,us),(1,vs)):
        for c in L:
            co=[0,0,0];co[ax]=c;nn=[0,0,0];nn[ax]=1;bmesh.ops.bisect_plane(b,geom=b.verts[:]+b.edges[:]+b.faces[:],plane_co=co,plane_no=nn,dist=1e-5)
    b.verts.index_update();v=[f(p.co.x,p.co.y) for p in b.verts];F=[[p.index for p in q.verts] for q in b.faces];b.free()
    return thick(n,v,F,t,bone,m,bev,sm,out)
def vueltas(n,L,t,bone,m,out,bev=0,sm=38,tapa=False):   # contornos 3D con el mismo numero de puntos
    k=len(L[0]);F=[(a*k+i,a*k+(i+1)%k,(a+1)*k+(i+1)%k,(a+1)*k+i) for a in range(len(L)-1) for i in range(k)]
    if tapa: F.append(tuple((len(L)-1)*k+i for i in range(k)))
    return thick(n,[p for q in L for p in q],F,t,bone,m,bev,sm,out)
def linsp(a,b,n): return [a+(b-a)*i/(n-1) for i in range(n)]

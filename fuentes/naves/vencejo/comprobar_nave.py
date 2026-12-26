import bpy,sys,os
from mathutils import Vector as V
N=sys.argv[1];bpy.ops.wm.open_mainfile(filepath=os.getcwd()+'/'+N+'_base.blend');r=bpy.data.objects['Rig_'+N];P=r.pose.bones;c=P['CTRL'];mal=0
def pon(**k):
    for p in('tren','cabina','freno','alabeo','cabeceo','guinada','torreta_giro','torreta_alza','giro_ruedas'): c[p]=float(k.get(p,0))
    r.update_tag();bpy.context.view_layer.update()
def mv(b,p): return P[b].matrix@P[b].bone.matrix_local.inverted()@V(p)
VT={}
for o in bpy.data.objects:
    if o.type=='MESH': VT.setdefault(o.vertex_groups[0].name,[]).extend(v.co.copy() for v in o.data.vertices)
def ext(b): L=[mv(b,v) for v in VT[b]];return [min(q[i] for q in L) for i in range(3)],[max(q[i] for q in L) for i in range(3)]
def di(t,ok,x=''):
    global mal;mal+=not ok;print('BIEN' if ok else 'MAL ',t,x)
f=lambda *v:tuple(round(q,2) for q in v)
pon(tren=1);z=[ext('eje_'+x)[0][2] for x in 'FLR'];di('tren fuera: las tres ruedas tocan el suelo',max(abs(q) for q in z)<.01,f(*z))
for b,s in(('comp_FL',1),('comp_FR',-1),('comp_Le',1),('comp_Li',-1),('comp_Re',-1),('comp_Ri',1)):
    a=ext(b);h=P[b].bone.head_local;di(b+' cuelga hacia abajo y hacia fuera del hueco',a[0][2]<h.z-.12 and (a[1][0]-h.x>-.02 if s>0 else a[0][0]-h.x<.02),f(h.z,a[0][2]))
pon(tren=0)
for x,y0,y1,x0,x1,z0,z1 in(('F',-3.22,-1.72,-.21,.21,1.06,1.555),('L',.36,2.12,1.35,1.97,1.13,1.90),('R',.36,2.12,-1.97,-1.35,1.13,1.90)):
    A=[ext('tren_'+x),ext('eje_'+x)];lo=[min(a[0][i] for a in A) for i in range(3)];hi=[max(a[1][i] for a in A) for i in range(3)];di('tren '+x+' recogido cabe en su pozo',lo[0]>=x0 and hi[0]<=x1 and lo[1]>=y0-.0 and hi[1]<=y1 and lo[2]>=z0 and hi[2]<=z1,(f(*lo),f(*hi)))
def lejos(b): h=P[b].bone.head_local;return max(VT[b],key=lambda v:(v-h).length)
p=min(VT['cabina'],key=lambda v:v.y);pon(cabina=1);di('la cabina abre hacia arriba',mv('cabina',p).z>p.z+.8,f(p.z,mv('cabina',p).z))
p=max(VT['freno'],key=lambda v:v.y);pon(freno=1);di('el aerofreno levanta por detras',mv('freno',p).z>p.z+.5)
pl,pr=[max(VT['aleron_'+x],key=lambda v:v.y) for x in 'LR'];pon(alabeo=1);di('alabeo: sube el aleron izquierdo y baja el derecho',mv('aleron_L',pl).z>pl.z+.1 and mv('aleron_R',pr).z<pr.z-.1,f(mv('aleron_L',pl).z-pl.z,mv('aleron_R',pr).z-pr.z))
for x in 'LR':
    p=max(VT['timon_'+x],key=lambda v:v.y);pon(guinada=1);di('timon '+x+' gira',abs(mv('timon_'+x,p).x-p.x)>.07,f(mv('timon_'+x,p).x-p.x))
q=[max(VT['timon_'+x],key=lambda v:v.y) for x in 'LR'];d=[mv('timon_'+x,p).x-p.x for x,p in zip('LR',q)];di('los dos timones van al mismo lado',d[0]*d[1]>0)
for x in 'LR':
    p=max(VT['tobera_'+x],key=lambda v:v.y);pon(cabeceo=1);di('tobera '+x+' sube con cabeceo +1',mv('tobera_'+x,p).z>p.z+.15)
p=min(VT['canon'],key=lambda v:v.y);pon(torreta_giro=1);q=mv('canon',p);di('torreta gira y arrastra el canon',abs(q.x-p.x)>.5,f(q.x));pon(torreta_alza=1);di('el canon baja',mv('canon',p).z<p.z-.3)
sin=[o.name for o in bpy.data.objects if o.type=='MESH' and any(not v.groups for v in o.data.vertices)];di('ningun vertice sin hueso',not sin,sin);print('FALLOS',mal)

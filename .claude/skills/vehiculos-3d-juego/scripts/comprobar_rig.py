"""python3 comprobar_rig.py Nombre -> comprueba con numeros que todo gira hacia donde debe."""
import bpy,sys,os
from mathutils import Vector as V
N=sys.argv[1];bpy.ops.wm.open_mainfile(filepath=os.getcwd()+'/out/'+N+'.blend');r=bpy.data.objects['Rig_'+N];r.animation_data.action=None;P=r.pose.bones;c=P['CTRL']
def mv(b,p): q=P[b];return (q.matrix@q.bone.matrix_local.inverted())@V(p)
def pon(**k):
    for p in('direccion','giro_ruedas','capo','puerta_L','puerta_R','porton'): c[p]=float(k.get(p,0))
    for b in P:
        if b.name.startswith(('eje_','buje_')): b.location=(0,0,k.get('sus',0))
    r.update_tag();bpy.context.view_layer.update()
def lejos(b):   # vertice de la pieza mas alejado de su eje
    h=P[b].bone.head_local;m=None
    for o in bpy.data.objects:
        if o.type=='MESH' and len(o.vertex_groups)==1 and o.vertex_groups[0].name==b:
            for v in o.data.vertices:
                if m is None or (v.co-h).length>(m-h).length: m=v.co.copy()
    return m
mal=0
def di(t,ok,x=''):
    global mal;mal+=not ok;print('BIEN' if ok else 'MAL ',t,x)
f=lambda v:tuple(round(q,2) for q in v)
L={b:lejos(b) for b in('puerta_L','puerta_R','capo','porton')};pon(puerta_L=1,puerta_R=1,capo=1,porton=1)
for b in('puerta_L','puerta_R'): q=mv(b,L[b]);di(b+' abre hacia fuera',abs(q.x)>abs(L[b].x)+.3,f(L[b])+f(q))
q=mv('capo',L['capo']);di('capo sube',q.z>L['capo'].z+.3,f(q));q=mv('porton',L['porton']);di('porton/maletero sube o cae hacia atras',q.z>L['porton'].z+.2 or q.y>L['porton'].y+.2,f(q))
pon(direccion=.2);h=P['volante'].bone.head_local;a=(P['volante'].bone.tail_local-h).normalized();u=(V((0,0,1))-a*a.z).normalized()
di('volante hacia la izquierda',mv('volante',h+u*.15).x>h.x+.02)
for w in('FL','FR'): h=P['rueda_'+w].bone.head_local;di('rueda '+w+' gira a la izquierda',mv('rueda_'+w,h+V((0,-.3,0))).x>h.x+.01)
pon(giro_ruedas=.1);h=P['rueda_FL'].bone.head_local;di('rueda avanza (arriba va hacia delante)',mv('rueda_FL',h+V((0,0,.3))).y<h.y-.05)
pon(sus=.07)
for b in P:
    if b.name.startswith('link') : 
        e=b.bone.tail_local-b.bone.head_local;t=P['pt_'+b.name].head;d=(t-b.head).normalized();di(b.name+' sigue a la rueda',d.dot((b.tail-b.head).normalized())>.999,'estira %.0f mm'%(((t-b.head).length-e.length)*1000))
print('FALLOS',mal)

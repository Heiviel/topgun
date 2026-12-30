"""Igual que choque2.py, con el recorrido del juego (rec/baj de COCHES), rueda a rueda; dice en que punto roza."""
import bpy,os,math;from mathutils.bvhtree import BVHTree
bpy.ops.wm.open_mainfile(filepath=os.getcwd()+'/Orix_base.blend');r=bpy.data.objects['Rig_Orix'];P=r.pose.bones;c=P['CTRL']
def arbol(o,dg): e=o.evaluated_get(dg);m=e.to_mesh();v=[o.matrix_world@q.co for q in m.vertices];p=[tuple(q.vertices) for q in m.polygons];t=BVHTree.FromPolygons(v,p);e.to_mesh_clear();return t,v,p
M=[o for o in bpy.data.objects if o.type=='MESH'];Ru=[o for o in M if o.name.startswith('Rueda')];mal=0
for d in(1,0,-1):
  for z,sg in((-.18,-.18),(.10,.10),(.10,-.18),(-.18,.10),(.10,0),(0,.10)):
    if 1:
        c['direccion']=float(d)
        for e in('eje_F','eje_R'):
            for k in P[e].constraints: k.mute=True
            P[e].location[2]=(z+sg)/2;P[e].rotation_euler[1]=math.atan((sg-z)/2.36)
        r.update_tag();bpy.context.view_layer.update();dg=bpy.context.evaluated_depsgraph_get();R={o.name:arbol(o,dg)[0] for o in Ru}
        for o in M:
            if o in Ru or o.name.startswith('Disco'): continue
            t,v,p=arbol(o,dg)
            for n,q in R.items():
                k=q.overlap(t)
                if k: mal+=1;print('ROCE dir',d,'alt',z,'bal',sg,n,o.name,len(k),[round(x,2) for x in v[p[k[0][1]][0]]])
print('ROCES',mal)

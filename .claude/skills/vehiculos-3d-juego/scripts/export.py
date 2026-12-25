import os;RUTA=os.getcwd()+'/';os.makedirs(RUTA+'out',exist_ok=True)
import bpy,math,sys;NOMBRE=sys.argv[1]
bpy.ops.wm.open_mainfile(filepath=RUTA+NOMBRE+'_base.blend');sc=bpy.context.scene;rig=bpy.data.objects['Rig_'+NOMBRE];P=rig.pose.bones
# ---- GLB: dos mallas unidas (copias)
G={'Carroceria':[],'Mecanica':[]}
for o in list(bpy.data.objects):
    if o.type!='MESH': continue
    k='Carroceria' if o.users_collection[0].name=='Carroceria' else 'Mecanica';q=o.copy();q.data=o.data.copy();sc.collection.objects.link(q);G[k].append(q)
bpy.ops.object.select_all(action='DESELECT');sel=[]
for k,L in G.items():
    with bpy.context.temp_override(active_object=L[0],object=L[0],selected_objects=L,selected_editable_objects=L): bpy.ops.object.join()
    L[0].name='Malla_'+k;sel.append(L[0]);print(k,'tris',sum(len(p.vertices)-2 for p in L[0].data.polygons),[m.name for m in L[0].data.materials])
im=bpy.data.images[NOMBRE+'_orm'];im.scale(1024,1024)
for o in sel+[rig]: o.select_set(True)
bpy.context.view_layer.objects.active=rig
bpy.ops.export_scene.gltf(filepath=RUTA+'out/'+NOMBRE+'.glb',use_selection=True,export_format='GLB',export_animations=False,export_def_bones=False,export_image_format='JPEG',export_jpeg_quality=84,export_skins=True,export_rest_position_armature=True,export_apply=False)
# ---- .blend con animacion de prueba
bpy.ops.wm.open_mainfile(filepath=RUTA+NOMBRE+'_base.blend');sc=bpy.context.scene;rig=bpy.data.objects['Rig_'+NOMBRE];P=rig.pose.bones;c=P['CTRL']
sc.frame_start,sc.frame_end=1,200;K=lambda b,p,f:b.keyframe_insert(p,frame=f)
for f in range(1,202,10):
    t=(f-1)/200*2*math.pi
    for e,s in(('eje_F',1),('eje_R',-1)):
        if e in P: P[e].location=(0,0,.07*math.sin(3*t+s));P[e].rotation_euler=(0,.2*s*math.sin(2*t),0);K(P[e],'location',f);K(P[e],'rotation_euler',f)
    for i,e in enumerate(('buje_FL','buje_FR','buje_RL','buje_RR')):
        if e in P: P[e].location=(0,0,.06*math.sin(4*t+i*1.6));K(P[e],'location',f)
    c['direccion']=math.sin(t)*.9;c['giro_ruedas']=(f-1)/40;K(c,'["direccion"]',f);K(c,'["giro_ruedas"]',f)
if rig.animation_data.action: rig.animation_data.action.name='Prueba_suspension'
bpy.ops.wm.save_as_mainfile(filepath=RUTA+'out/'+NOMBRE+'.blend',compress=True)

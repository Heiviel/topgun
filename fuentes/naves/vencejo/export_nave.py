import os;RUTA=os.getcwd()+'/';os.makedirs(RUTA+'out',exist_ok=True)
import bpy,math,sys;NOMBRE=sys.argv[1]
bpy.ops.wm.open_mainfile(filepath=RUTA+NOMBRE+'_base.blend');sc=bpy.context.scene;rig=bpy.data.objects['Rig_'+NOMBRE]
c=rig.pose.bones['CTRL'];sc.render.fps=30
AC={'Tren':[(1,'tren',0),(90,'tren',1)],'Cabina':[(1,'cabina',0),(60,'cabina',1)],'Aerofreno':[(1,'freno',0),(25,'freno',1)],'Mandos':[(f,p,v) for p,k in(('alabeo',0),('cabeceo',1),('guinada',2)) for f,v in[(1+20*i,math.sin(i*math.pi/2+k*1.57)) for i in range(5)]],'Torreta':[(1,'torreta_giro',0),(30,'torreta_giro',1),(90,'torreta_giro',-1),(120,'torreta_giro',0),(1,'torreta_alza',0),(60,'torreta_alza',1),(120,'torreta_alza',0)]}
def pon(**k):
    for p in('tren','cabina','freno','alabeo','cabeceo','guinada','torreta_giro','torreta_alza','giro_ruedas'): c[p]=float(k.get(p,0))
    rig.update_tag();bpy.context.view_layer.update()
# ---- GLB: carroceria y mecanica unidas, con las animaciones horneadas en los huesos (los drivers no viajan en glTF)
G={'Carroceria':[],'Mecanica':[]}
for o in list(bpy.data.objects):
    if o.type!='MESH': continue
    k='Carroceria' if o.users_collection[0].name=='Carroceria' else 'Mecanica';q=o.copy();q.data=o.data.copy();sc.collection.objects.link(q);G[k].append(q)
bpy.ops.object.select_all(action='DESELECT');sel=[]
for k,L in G.items():
    with bpy.context.temp_override(active_object=L[0],object=L[0],selected_objects=L,selected_editable_objects=L): bpy.ops.object.join()
    L[0].name='Malla_'+k;sel.append(L[0]);print(k,'tris',sum(len(p.vertices)-2 for p in L[0].data.polygons),[m.name for m in L[0].data.materials])
im=bpy.data.images[NOMBRE+'_orm'];im.scale(2048,2048)
rest={b.name:b.rotation_euler.copy() for b in rig.pose.bones};mov={}
for n,K in AC.items():
    fin=max(k[0] for k in K);mov[n]=[]
    for f in range(1,fin+1,3 if fin>30 else 2):
        d={}
        for p in {k[1] for k in K}:
            q=sorted((a,v) for a,p_,v in K if p_==p)
            for(a,x),(b,y) in zip(q,q[1:]):
                if a<=f<=b: t=(f-a)/(b-a);d[p]=x+(y-x)*t*t*(3-2*t)
            d.setdefault(p,q[-1][1])
        pon(**d);mov[n].append((f,{b.name:tuple(b.rotation_euler) for b in rig.pose.bones}))
pon()
for d in list(rig.animation_data.drivers): rig.driver_remove(d.data_path,d.array_index)
for n,L in mov.items():
    a=bpy.data.actions.new(n);rig.animation_data.action=a
    us=[b for b in L[0][1] if any(max(abs(x-y) for x,y in zip(L[0][1][b],m[b]))>1e-4 for _,m in L)]
    for f,m in L:
        for b in us: rig.pose.bones[b].rotation_euler=m[b];rig.pose.bones[b].keyframe_insert('rotation_euler',frame=f)
    t=rig.animation_data.nla_tracks.new();t.name=n;t.strips.new(n,1,a);t.mute=False;rig.animation_data.action=None
for b in rig.pose.bones: b.rotation_euler=(0,0,0)
print('ANIM',{n:len(L) for n,L in mov.items()})
for o in sel+[rig]: o.select_set(True)
bpy.context.view_layer.objects.active=rig
bpy.ops.export_scene.gltf(filepath=RUTA+'out/'+NOMBRE+'.glb',use_selection=True,export_format='GLB',export_animations=True,export_animation_mode='NLA_TRACKS',export_optimize_animation_size=True,export_optimize_animation_keep_anim_armature=False,export_def_bones=False,export_image_format='JPEG',export_jpeg_quality=84,export_skins=True,export_rest_position_armature=True,export_apply=False)
# ---- .blend con drivers y una demostracion animada
bpy.ops.wm.open_mainfile(filepath=RUTA+NOMBRE+'_base.blend');sc=bpy.context.scene;rig=bpy.data.objects['Rig_'+NOMBRE];c=rig.pose.bones['CTRL'];sc.frame_start,sc.frame_end=1,240;sc.render.fps=30
for p,K in dict(tren=[(1,1),(20,1),(100,0),(240,0)],cabina=[(1,1),(40,0)],alabeo=[(100,0),(120,1),(140,-1),(160,0)],guinada=[(130,0),(150,1),(170,-1),(190,0)],cabeceo=[(150,0),(170,1),(190,-1),(210,0)],freno=[(180,0),(200,1),(225,1),(240,0)],torreta_giro=[(110,0),(140,1),(200,-1),(230,0)],torreta_alza=[(110,0),(150,1),(230,0)]).items():
    for f,v in K: c[p]=float(v);c.keyframe_insert('["%s"]'%p,frame=f)
if rig.animation_data.action: rig.animation_data.action.name='Demostracion'
sc.frame_set(1);bpy.ops.wm.save_as_mainfile(filepath=RUTA+'out/'+NOMBRE+'.blend',compress=True)

"""Version para el juego: reduce la malla sin tocar pesos ni UV. Uso: ligero.py N ratio_carroceria ratio_mecanica -> out/N_juego.glb"""
import os,sys,bpy;R=os.getcwd()+'/';N=sys.argv[1];RT={'Carroceria':float(sys.argv[2]),'Mecanica':float(sys.argv[3])}
bpy.ops.wm.open_mainfile(filepath=R+N+'_base.blend');sc=bpy.context.scene;rig=bpy.data.objects['Rig_'+N];G={'Carroceria':[],'Mecanica':[]};hechas={}
tri=lambda m:sum(len(p.vertices)-2 for p in m.polygons)
for o in list(bpy.data.objects):
    if o.type!='MESH': continue
    k='Carroceria' if o.users_collection[0].name=='Carroceria' else 'Mecanica';q=o.copy();q.data=o.data.copy();sc.collection.objects.link(q);G[k].append(q)
    a=tri(q.data)
    if a>300:
        d=q.modifiers.new('Menos','DECIMATE');d.ratio=RT[k];d.use_collapse_triangulate=True
        with bpy.context.temp_override(active_object=q,object=q,selected_objects=[q]): bpy.ops.object.modifier_move_to_index(modifier='Menos',index=0);bpy.ops.object.modifier_apply(modifier='Menos')
sel=[]
for k,L in G.items():
    with bpy.context.temp_override(active_object=L[0],object=L[0],selected_objects=L,selected_editable_objects=L): bpy.ops.object.join()
    L[0].name='Malla_'+k;sel.append(L[0]);print(k,'tris',tri(L[0].data))
bpy.ops.object.select_all(action='DESELECT');bpy.data.images[N+'_orm'].scale(1024,1024)
for o in sel+[rig]: o.select_set(True)
bpy.context.view_layer.objects.active=rig
bpy.ops.export_scene.gltf(filepath=R+'out/'+N+'_juego.glb',use_selection=True,export_format='GLB',export_animations=False,export_def_bones=False,export_image_format='JPEG',export_jpeg_quality=90,export_skins=True,export_rest_position_armature=True,export_apply=False)

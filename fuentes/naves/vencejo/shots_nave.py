import os,sys,bpy;RUTA=os.getcwd()+'/';NOMBRE=sys.argv[1]
from mathutils import Vector as V
bpy.ops.wm.open_mainfile(filepath=RUTA+NOMBRE+'_base.blend');sc=bpy.context.scene;rig=bpy.data.objects['Rig_'+NOMBRE];c=rig.pose.bones['CTRL']
me=bpy.data.meshes.new('s');me.from_pydata([(-80,-80,0),(80,-80,0),(80,80,0),(-80,80,0)],[],[(0,1,2,3)]);su=bpy.data.objects.new('s',me);sc.collection.objects.link(su);m=bpy.data.materials.new('s');m.use_nodes=True;m.node_tree.nodes['Principled BSDF'].inputs[0].default_value=(.17,.165,.16,1);me.materials.append(m)
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.58,.68,.84,1);w.node_tree.nodes['Background'].inputs[1].default_value=.75
l=bpy.data.lights.new('l','SUN');l.energy=3.6;l.angle=.03;o=bpy.data.objects.new('l',l);o.rotation_euler=(.75,.35,.45);sc.collection.objects.link(o)
def pon(**k):
    for p in('tren','cabina','freno','alabeo','cabeceo','guinada','torreta_giro','torreta_alza'): c[p]=float(k.get(p,0))
    rig.update_tag()
def shot(k,p,t,f,s=28):
    d=bpy.data.cameras.new(k);d.lens=f;o=bpy.data.objects.new(k,d);o.location=p;o.rotation_euler=(V(t)-V(p)).to_track_quat('-Z','Y').to_euler();sc.collection.objects.link(o);sc.camera=o;sc.render.filepath=RUTA+k;sc.cycles.samples=s;bpy.ops.render.render(write_still=True)
sc.render.engine='CYCLES';sc.cycles.use_denoising=True;sc.cycles.max_bounces=4;sc.render.resolution_x,sc.render.resolution_y=1200,760;sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast'
pon(tren=1);shot('q1.png',(8.4,-12.2,5.0),(.1,-.75,1.75),50);shot('q2.png',(4.6,-8.3,2.9),(-.1,-3.1,1.75),58)
pon(tren=1,cabina=1,freno=1,cabeceo=.8,guinada=.8,alabeo=1,torreta_giro=.5,torreta_alza=.5);shot('q3.png',(-7.8,10.4,5.6),(0,.4,1.8),50);shot('q4.png',(3.3,-5.6,4.3),(0,-2.2,1.95),50)
su.hide_render=True;pon(alabeo=.5,cabeceo=.4);shot('q5.png',(6.5,-10.5,-2.6),(0,-.4,1.8),50);pon();shot('q6.png',(-6.0,-9.5,8.2),(.2,-.4,1.7),50)

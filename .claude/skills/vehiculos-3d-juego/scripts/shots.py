import os;RUTA=os.getcwd()+'/';os.makedirs(RUTA+'out',exist_ok=True)
import bpy,sys,math;NOMBRE=sys.argv[1]
from mathutils import Vector as V
bpy.ops.wm.open_mainfile(filepath=RUTA+NOMBRE+'_base.blend');sc=bpy.context.scene;P=bpy.data.objects['Rig_'+NOMBRE].pose.bones;c=P['CTRL']
me=bpy.data.meshes.new('s');me.from_pydata([(-30,-30,0),(30,-30,0),(30,30,0),(-30,30,0)],[],[(0,1,2,3)]);o=bpy.data.objects.new('s',me);sc.collection.objects.link(o);m=bpy.data.materials.new('s');m.use_nodes=True;m.node_tree.nodes['Principled BSDF'].inputs[0].default_value=(.22,.17,.12,1);me.materials.append(m)
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.6,.7,.85,1);w.node_tree.nodes['Background'].inputs[1].default_value=.75
l=bpy.data.lights.new('l','SUN');l.energy=3.5;l.angle=.03;o=bpy.data.objects.new('l',l);o.rotation_euler=(.7,.35,.5);sc.collection.objects.link(o)
def shot(k,p,t,f,s=20):
    d=bpy.data.cameras.new(k);d.lens=f;o=bpy.data.objects.new(k,d);o.location=p;o.rotation_euler=(V(t)-V(p)).to_track_quat('-Z','Y').to_euler();sc.collection.objects.link(o);sc.camera=o;sc.render.filepath=RUTA+k;sc.cycles.samples=s;bpy.ops.render.render(write_still=True)
sc.render.engine='CYCLES';sc.cycles.use_denoising=True;sc.cycles.max_bounces=3;sc.render.resolution_x,sc.render.resolution_y=960,600;sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast'
sc.render.resolution_x,sc.render.resolution_y=1100,700
k=.62 if NOMBRE!='Tejon' else 1   # altura de la escena
shot('q1.png',(4.3,-5.4,2.3*k+.3),(0,-.15,1.05*k),58,28);shot('q2.png',(-2.7,-4.3,1.75*k),(-.1,-1.35,.95*k),58,28)
for p_ in('capo','puerta_L','puerta_R','porton'): c[p_]=1.
c['direccion']=-.8;rig_=P['CTRL'].id_data
for e,z in(('buje_FL',.07),('buje_FR',-.08),('buje_RL',-.08),('buje_RR',.07)):
    if e in P: P[e].location=(0,0,z)
for e,r_ in(('eje_F',.24),('eje_R',-.24)):
    if e in P: P[e].rotation_euler[1]=r_
rig_.update_tag();shot('q3.png',(4.8,4.0,2.9*k+.3),(0,.1,1.0*k),52,28);shot('q4.png',(4.6,-4.6,2.7*k+.3),(0,-.1,1.0*k),52,28)

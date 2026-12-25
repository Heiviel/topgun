import runpy,sys
g=runpy.run_path(sys.argv[1]);import bpy;from mathutils import Vector as V;sc=bpy.context.scene
C=dict(PINTURA=(.80,.36,.02),PLASTICO=(.02,.021,.023),CHASIS=(.05,.055,.06),CHASIS2=(.10,.10,.11),METAL=(.25,.25,.26),CROMO=(.6,.6,.6),NEGRO=(.008,.008,.009),GOMA=(.018,.017,.016),LLANTA=(.09,.09,.10),NARANJA=(.75,.12,.01),ROJO=(.5,.02,.015),INTERIOR=(.06,.055,.05),ASIENTO=(.09,.045,.02),CRISTAL=(.02,.03,.035),FARO=(.9,.9,.85),LUZ=(1,.95,.8),PILOTO=(.6,.01,.01),AMBAR=(.8,.25,.01),PANTALLA=(.05,.3,.35))
C.update(g.get('COLOR',{}))
for n,m in g['MAT'].items(): m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF'].inputs;b['Base Color'].default_value=(*C[n],1);b['Roughness'].default_value=.45;b['Metallic'].default_value=1 if n in('CROMO','METAL') else 0
import copy
for o in [o for o in g['OBJ'] if o['g']=='rueda' or 'Disco freno rueda_FL' in o.name and 0]:
    for x,y,fl in((-1,g['AF'],1),(1,g['AR'],0),(-1,g['AR'],1)):
        q=o.copy();q.data=o.data.copy();sc.collection.objects.link(q)
        for v in q.data.vertices:
            c=v.co-g['wc'];c=V((-c.x,-c.y,c.z)) if fl else c;v.co=V((x*g['TR'],y,g['R']))+c
me=bpy.data.meshes.new('s');me.from_pydata([(-30,-30,0),(30,-30,0),(30,30,0),(-30,30,0)],[],[(0,1,2,3)]);o=bpy.data.objects.new('s',me);sc.collection.objects.link(o);m=bpy.data.materials.new('s');m.use_nodes=True;m.node_tree.nodes['Principled BSDF'].inputs[0].default_value=(.2,.17,.14,1);me.materials.append(m)
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.6,.7,.85,1);w.node_tree.nodes['Background'].inputs[1].default_value=.7
l=bpy.data.lights.new('l','SUN');l.energy=3.5;l.angle=.05;o=bpy.data.objects.new('l',l);o.rotation_euler=(.7,.35,.5);sc.collection.objects.link(o)
def cam(n,p,t,f): d=bpy.data.cameras.new(n);d.lens=f;o=bpy.data.objects.new(n,d);o.location=p;o.rotation_euler=(V(t)-V(p)).to_track_quat('-Z','Y').to_euler();sc.collection.objects.link(o);return o
sc.render.engine='CYCLES';sc.cycles.samples=20;sc.cycles.use_denoising=True;sc.cycles.max_bounces=3;sc.render.resolution_x,sc.render.resolution_y=960,620;sc.view_settings.view_transform='AgX'
def shot(k,c): sc.camera=c;sc.render.filepath=k;bpy.ops.render.render(write_still=True)
import os
sc.render.filepath=''
def shot(k,c): sc.camera=c;sc.render.filepath=os.getcwd()+'/'+k;bpy.ops.render.render(write_still=True)
shot('p1.png',cam('a',(4.3,-5.4,1.9),(.05,-.15,.60),58));shot('p2.png',cam('b',(-4.4,5.2,2.3),(0,.1,.60),58));shot('p3.png',cam('d',(9,0.0,.9),(0,0,.62),66))
for o in g['OBJ']:
    if o['g']=='car': o.hide_render=True
shot('p4.png',cam('c',(3.2,-4.2,2.0),(0,-.1,.40),52))

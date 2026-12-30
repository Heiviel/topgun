import cygpu,os
me=bpy.data.meshes.new('s');me.from_pydata([(-60,-60,0),(60,-60,0),(60,60,0),(-60,60,0)],[],[(0,1,2,3)]);o=bpy.data.objects.new('s',me);sc.collection.objects.link(o);m=bpy.data.materials.new('s');m.use_nodes=True;m.node_tree.nodes['Principled BSDF'].inputs[0].default_value=(.36,.25,.16,1);m.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value=1;me.materials.append(m)
wo=bpy.data.worlds.new('w');sc.world=wo;wo.use_nodes=True;wo.node_tree.nodes['Background'].inputs[0].default_value=(.42,.55,.68,1);wo.node_tree.nodes['Background'].inputs[1].default_value=.6
l=bpy.data.lights.new('l','SUN');l.energy=4;l.angle=.02;l.color=(1,.93,.82);o=bpy.data.objects.new('l',l);o.rotation_euler=(.75,.25,.55);sc.collection.objects.link(o)
sc.render.engine='CYCLES';print(cygpu.gpu());sc.cycles.samples=48;sc.cycles.use_denoising=True;sc.cycles.max_bounces=4;sc.render.resolution_x,sc.render.resolution_y=1200,720;sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast'
def shot(k,p,t,f):
    d=bpy.data.cameras.new(k);d.lens=f;o=bpy.data.objects.new(k,d);o.location=p;o.rotation_euler=(V(t)-V(p)).to_track_quat('-Z','Y').to_euler();sc.collection.objects.link(o);sc.camera=o;sc.render.filepath=os.getcwd()+'/'+k;bpy.ops.render.render(write_still=True)

import os;RUTA=os.getcwd()+'/';os.makedirs(RUTA+'out',exist_ok=True)
import runpy,bpy,math,json,sys,time
from mathutils import Vector as V,Matrix as M
MOD=sys.argv[1];sys.argv=sys.argv[1:]
g=runpy.run_path(MOD);NOMBRE,LIV,SU,ZS=g['NOMBRE'],g['LIV'],g['SUCIO'],g['ZS'];OBJ,MAT,AN,wc,R=g['OBJ'],g['MAT'],g['AN'],g['wc'],g['R'];sc=bpy.context.scene;SZ=int(sys.argv[1]);AF,AR,TR=g['AF'],g['AR'],g['TR']
LUC={'FARO':'LUZ_DEL','LUZ':'LUZ_DEL','PILOTO':'LUZ_TRAS'}
C=dict(PINTURA=((.72,.10,.012),.38,0),PLASTICO=((.028,.029,.032),.62,0),CHASIS=((.045,.05,.055),.45,.2),CHASIS2=((.085,.085,.09),.5,.3),METAL=((.24,.24,.25),.45,.8),CROMO=((.62,.62,.63),.28,1),NEGRO=((.012,.012,.013),.7,0),GOMA=((.030,.028,.027),.88,0),LLANTA=((.13,.13,.14),.4,.7),NARANJA=((.75,.12,.01),.4,0),ROJO=((.5,.02,.015),.45,0),INTERIOR=((.07,.065,.06),.85,0),ASIENTO=((.13,.065,.03),.75,0),FARO=((.9,.9,.86),.15,0),LUZ=((1,.95,.82),.3,0),PILOTO=((.6,.012,.012),.25,0),AMBAR=((.85,.26,.01),.25,0),PANTALLA=((.05,.3,.35),.2,0),CRISTAL=((.03,.045,.05),.06,0))
for k_,c_ in g['COLOR'].items(): C[k_]=c_ if isinstance(c_[0],tuple) else (c_,)+C[k_][1:]
DIRT=dict(PINTURA=1,PLASTICO=.8,CHASIS=1,CHASIS2=1.1,METAL=1,CROMO=.6,GOMA=1.1,LLANTA=.9,NARANJA=.8,ROJO=.8,NEGRO=.5,CREMA=1,OCRE=.9,COBRE=.8)
# ---- agrupar por hueso
bpy.context.view_layer.update();grp={}
for o in OBJ:
    n=o['bone'];vg=o.vertex_groups.new(name=n);ix=list(range(len(o.data.vertices)))
    if 'spring' in o:
        s=list(o['spring']);a,d=V(s[:3]),V(s[3:6]);vb=o.vertex_groups.new(name=n[:-1]+'b')
        for v in o.data.vertices: t=max(0,min(1,((v.co-a).dot(d)-s[6])/(s[7]-s[6])));vg.add([v.index],1-t,'REPLACE');vb.add([v.index],t,'REPLACE')
    else: vg.add(ix,1,'REPLACE')
    k=('GL' if o.data.materials[0].name=='CRISTAL' else o['g'],n)
    if o['g']=='rueda' or (n=='rueda_FL'): k=('rueda' if o['g']=='rueda' else 'mec',n)
    grp.setdefault(k,[]).append(o)
NM={'chasis':'Chasis','capo':'Capo','porton':'Porton','volante':'Volante','eje_F':'Eje_delantero','eje_R':'Eje_trasero','barra_dir':'Barra_direccion'}
F=[]
for (gg,n),L in grp.items():
    with bpy.context.temp_override(active_object=L[0],object=L[0],selected_objects=L,selected_editable_objects=L):
        if len(L)>1: bpy.ops.object.join()
    o=L[0];nm=NM.get(n,n[0].upper()+n[1:]);
    if n=='chasis' and gg=='car': nm='Carroceria'
    if gg=='GL': nm='Cristal_'+nm.replace('Carroceria','cabina').replace('Chasis','cabina')
    if n.startswith('rueda') and gg=='mec': nm='Disco_'+n[-2:]
    o.name=o.data.name=nm;o['g']=gg;o['bone']=n;F.append(o)
A=[o for o in F if o['g']!='GL'];print('OBJETOS',len(F))
# ---- UV
bpy.ops.object.select_all(action='DESELECT')
for o in A: o.select_set(True);o.data.uv_layers.new(name='UV')
bpy.context.view_layer.objects.active=A[0];t=time.time();bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.uv.smart_project(angle_limit=math.radians(55),island_margin=0,correct_aspect=False,scale_to_bounds=False);bpy.ops.uv.select_all(action='SELECT');bpy.ops.uv.average_islands_scale();bpy.ops.object.mode_set(mode='OBJECT')
W=dict(PINTURA=2.1,PLASTICO=.8,CHASIS=.7,CHASIS2=.75,METAL=.7,GOMA=1.0,LLANTA=1.0,NEGRO=.45,INTERIOR=.4,ASIENTO=.6,CROMO=.7,CREMA=1.7,OCRE=1.1,COBRE=.7)
for o in A:
    uv=o.data.uv_layers[0].data
    for p in o.data.polygons:
        k=W.get(o.data.materials[p.material_index].name,.8)
        for l in p.loop_indices: uv[l].uv*=k
bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.uv.select_all(action='SELECT');bpy.ops.uv.pack_islands(rotate=True,scale=True,margin=.0014,margin_method='ADD',shape_method='AABB');bpy.ops.object.mode_set(mode='OBJECT')
import numpy as np
print('UV',round(time.time()-t),'s, ocupacion',sum(abs(sum(u[i].uv.x*u[p.loop_indices[(j+1)%p.loop_total]].uv.y-u[p.loop_indices[(j+1)%p.loop_total]].uv.x*u[i].uv.y for j,i in enumerate(p.loop_indices)))/2 for o in A for u in[o.data.uv_layers[0].data] for p in o.data.polygons))
# ---- materiales de horneado
IM={k:bpy.data.images.new(k,SZ,SZ,alpha=True) for k in(NOMBRE+'_color',NOMBRE+'_orm')};IM[NOMBRE+'_orm'].colorspace_settings.name='Non-Color';BN={}
for n,m in MAT.items():
    if n=='CRISTAL': continue
    m.use_nodes=True;nt=m.node_tree;N=nt.nodes;N.clear();lk=nt.links.new;c,ro,me=C[n]
    def nd(t,**k):
        q=N.new('ShaderNode'+t)
        for a,b in k.items():
            if a.startswith('i_'): q.inputs[int(a[2:])].default_value=b
            else: setattr(q,a,b)
        return q
    def ma(op,a,b=None,cl=False):
        q=nd('Math',operation=op,use_clamp=cl)
        for i,x in enumerate((a,b)):
            if x is None: continue
            if isinstance(x,(int,float)): q.inputs[i].default_value=x
            else: lk(x,q.inputs[i])
        return q.outputs[0]
    def mix(f,a,b):
        q=nd('Mix',data_type='RGBA');
        for i,x in((0,f),(6,a),(7,b)):
            if isinstance(x,(int,float)): q.inputs[i].default_value=x
            elif isinstance(x,tuple): q.inputs[i].default_value=(*x,1)
            else: lk(x,q.inputs[i])
        return q.outputs[2]
    def ramp(x,a,b): q=nd('MapRange',interpolation_type='SMOOTHSTEP',i_1=a,i_2=b);lk(x,q.inputs[0]);return q.outputs[0]
    ge=nd('NewGeometry');sp=nd('SeparateXYZ');lk(ge.outputs['Position'],sp.inputs[0]);sn=nd('SeparateXYZ');lk(ge.outputs['True Normal'],sn.inputs[0]);x,y,z=sp.outputs;nx,ny,nz=sn.outputs
    def noise(s,d=5,r=.6): q=nd('TexNoise');q.inputs['Scale'].default_value=s;q.inputs['Detail'].default_value=d;q.inputs['Roughness'].default_value=r;lk(ge.outputs['Position'],q.inputs['Vector']);return q.outputs[0]
    base=c
    if n=='PINTURA':
        def img(p,u,v): q=nd('TexImage',image=bpy.data.images.load(RUTA+LIV['prefijo']+p,check_existing=True),extension='EXTEND');cb=nd('CombineXYZ');lk(u,cb.inputs[0]);lk(v,cb.inputs[1]);lk(cb.outputs[0],q.inputs[0]);return q.outputs[0]
        vz=ma('DIVIDE',ma('SUBTRACT',z,LIV['z0']),LIV['z1']-LIV['z0']);L=img('lat_L.png',ma('ADD',ma('DIVIDE',y,LIV.get('ly',5.)),.5),vz);Rr=img('lat_R.png',ma('ADD',ma('DIVIDE',y,-LIV.get('ly',5.)),.5),vz)
        S_=mix(ma('GREATER_THAN',x,0),Rr,L);T=img('sup.png',ma('ADD',ma('DIVIDE',x,2.4),.5),ma('SUBTRACT',.5,ma('DIVIDE',y,LIV.get('ly',5.))));Tb=img('tras.png',ma('ADD',ma('DIVIDE',x,-LIV['tw']),.5),ma('DIVIDE',ma('SUBTRACT',z,LIV['tz0']),LIV['tz1']-LIV['tz0']))
        base=mix(ma('GREATER_THAN',ma('MULTIPLY',nx,ma('SIGN',x)),.55),c,S_);base=mix(ma('GREATER_THAN',nz,.6),base,T);base=mix(ma('MULTIPLY',ma('GREATER_THAN',ny,.6),ma('GREATER_THAN',y,LIV['y_tras'])),base,Tb)
        if LIV['frente']: lowf=ma('MULTIPLY',ma('LESS_THAN',ny,-.6),ma('LESS_THAN',z,LIV['frente'][1]));base=mix(ma('MULTIPLY',lowf,ma('LESS_THAN',y,-2.0)),base,LIV['frente'][0])
    ao=nd('AmbientOcclusion',samples=10);ao.inputs['Distance'].default_value=.28;a_=ramp(ao.outputs['AO'],.05,.95)
    # desgaste de cantos
    col=base
    if n in('PINTURA','CREMA','OCRE','CHASIS','NARANJA','ROJO','PLASTICO','LLANTA'):
        bv=nd('Bevel',samples=4);bv.inputs['Radius'].default_value=.012;dt=nd('VectorMath',operation='DOT_PRODUCT');lk(bv.outputs[0],dt.inputs[0]);lk(ge.outputs['True Normal'],dt.inputs[1])
        e=ma('MULTIPLY',ma('MULTIPLY',ramp(ma('SUBTRACT',1,dt.outputs['Value']),.03,.16),min(1,.25+SU)),ramp(noise(14),.46,.60));wc_={'PINTURA':(.36,.33,.29),'CREMA':(.20,.16,.12),'OCRE':(.20,.13,.08),'PLASTICO':(.09,.09,.09)}.get(n,(.30,.29,.28));col=mix(ma('MULTIPLY',e,.75),base,wc_)
    dk=DIRT.get(n,0)*SU;dm=0.0
    if dk:
        lo=ramp(z,ZS[0],ZS[1]) if n not in('GOMA','LLANTA') and MOD else 0.55;d1=ma('MULTIPLY',ma('ADD',lo,.02),ramp(noise(3.2,8,.7),.36,.66));sp_=ma('MULTIPLY',ramp(noise(26,3,.55),.60,.66),ramp(z,ZS[2],ZS[3]) if n not in('GOMA','LLANTA') else .4)
        dm=ma('MULTIPLY',ma('MAXIMUM',ma('ADD',d1,ma('MULTIPLY',ma('SUBTRACT',1,a_),.45)),ma('MULTIPLY',sp_,.8)),dk*.85,True)
        dc=mix(noise(9),(.17,.095,.045),(.30,.19,.105));col=mix(dm,col,dc)
    col=mix(ma('ADD',ma('MULTIPLY',a_,.62),.38),(0,0,0),col)
    cb=nd('CombineXYZ');
    lk(a_,cb.inputs[0])
    if dk: lk(ma('ADD',ro,ma('MULTIPLY',dm,.92-ro)),cb.inputs[1]);lk(ma('MULTIPLY',ma('SUBTRACT',1,dm),me),cb.inputs[2])
    else: cb.inputs[1].default_value=ro;cb.inputs[2].default_value=me
    e1,e2=nd('Emission'),nd('Emission');lk(col,e1.inputs[0]) if not isinstance(col,tuple) else None;lk(cb.outputs[0],e2.inputs[0]);out=nd('OutputMaterial');ti=nd('TexImage');BN[n]=(nt,e1,e2,out,ti);N.active=ti
sc.render.engine='CYCLES';sc.cycles.samples=12;import cygpu;print(cygpu.gpu());sc.cycles.use_denoising=False
bpy.ops.object.select_all(action='DESELECT')
for o in F:
    if o['g']=='GL': o.hide_render=True
for o in A: o.select_set(True)
bpy.context.view_layer.objects.active=A[0]
for i,k in enumerate((NOMBRE+'_color',NOMBRE+'_orm')):
    t=time.time()
    if len(sys.argv)>2: IM[k].source='FILE';IM[k].filepath=RUTA+k+'.png';IM[k].reload();continue
    for nt,e1,e2,out,ti in BN.values(): ti.image=IM[k];nt.links.new((e1,e2)[i].outputs[0],out.inputs[0])
    bpy.ops.object.bake(type='EMIT',margin=0,use_clear=True)
    px=np.empty(SZ*SZ*4,np.float32);IM[k].pixels.foreach_get(px);px=px.reshape(SZ,SZ,4);vac=px[...,3]<.5;print('cubierto',round(1-vac.mean(),3))
    med=px[~vac][:,:3].mean(0)
    for paso in range(12):      # rellenar bordes por vecino, sin scipy
        for ey,ex in((0,1),(0,-1),(1,0),(-1,0)):
            sv=np.roll(vac,(ey,ex),(0,1));q=vac&~sv
            if q.any(): sp2=np.roll(px,(ey,ex),(0,1));px[q]=sp2[q];vac=vac&~q
    px[vac,:3]=med;px[...,3]=1;IM[k].pixels.foreach_set(px.ravel());IM[k].update();IM[k].filepath_raw=RUTA+k+'.png';IM[k].file_format='PNG';IM[k].save();print(k,round(time.time()-t),'s')
# ---- materiales finales
def fin(n,em=0,glass=False):
    m=bpy.data.materials.new(n);m.use_nodes=True;nt=m.node_tree;b=nt.nodes['Principled BSDF']
    if glass: b.inputs['Base Color'].default_value=(.03,.045,.05,1);b.inputs['Roughness'].default_value=.06;b.inputs['Alpha'].default_value=.45;m.surface_render_method='BLENDED';return m
    a=nt.nodes.new('ShaderNodeTexImage');a.image=IM[NOMBRE+'_color'];nt.links.new(a.outputs[0],b.inputs['Base Color'])
    o=nt.nodes.new('ShaderNodeTexImage');o.image=IM[NOMBRE+'_orm'];s=nt.nodes.new('ShaderNodeSeparateColor');nt.links.new(o.outputs[0],s.inputs[0]);nt.links.new(s.outputs[1],b.inputs['Roughness']);nt.links.new(s.outputs[2],b.inputs['Metallic'])
    if em: nt.links.new(a.outputs[0],b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=em
    return m
FM={k:fin(k,e,gl) for k,e,gl in((NOMBRE.upper(),0,0),('LUZ_DEL',1.2,0),('LUZ_TRAS',.5,0),('CRISTAL_T',0,1))}
for o in F:
    old=[m.name for m in o.data.materials];tgt=['CRISTAL_T' if x=='CRISTAL' else LUC.get(x,NOMBRE.upper()) for x in old];u=sorted(set(tgt));ix=[u.index(tgt[p.material_index]) for p in o.data.polygons];o.data.materials.clear()
    for x in u:o.data.materials.append(FM[x])
    o.data.polygons.foreach_set('material_index',ix)
# ---- ruedas restantes
by={o.name:o for o in F}
def dup(src,name,bone,c,flip):
    q=src.copy();q.data=src.data.copy();q.name=q.data.name=name;sc.collection.objects.link(q);q['bone']=bone
    for v in q.data.vertices: d=v.co-wc;v.co=V(c)+(V((-d.x,-d.y,d.z)) if flip else d)
    me=q.data
    if flip: me.transform(M());
    q.vertex_groups[0].name=bone;F.append(q)
w=by['Rueda_FL'];sn=[tuple(x) for x in ()]
for nm,x,y,fl in g['RUEDAS']: dup(w,'Rueda_'+nm,'rueda_'+nm,(x,y,R),fl)
# ---- esqueleto
ad=bpy.data.armatures.new('Rig_'+NOMBRE);rig=bpy.data.objects.new('Rig_'+NOMBRE,ad);sc.collection.objects.link(rig);bpy.ops.object.select_all(action='DESELECT');rig.select_set(True);bpy.context.view_layer.objects.active=rig;bpy.ops.object.mode_set(mode='EDIT')
def bone(n,h,t=None,p=None,de=True): b=ad.edit_bones.new(n);b.head=h;b.tail=t if t else V(h)+V((0,.22,0));b.roll=0;b.parent=ad.edit_bones.get(p) if p else None;b.use_deform=de;return b
for n_,h_,t_,p_,d_ in g['ESQUELETO'](): bone(n_,h_,t_,p_,bool(d_))
TRK=[]
for k,(a,b) in AN.items():
    e=g['PADRE'][k]
    if k.startswith('link'): bone(k,a,b,'chasis');bone('pt_'+k,b,V(b)+V((0,.06,0)),e,False);TRK.append((k,'pt_'+k))
    else: a_,b_=V(a),V(b);bone(k+'_a',a_,a_+(b_-a_)*.45,'chasis');bone(k+'_b',b_,b_+(a_-b_)*.45,e);bone('pt_'+k+'_a',a_,a_+V((0,.06,0)),'chasis',False);bone('pt_'+k+'_b',b_,b_+V((0,.06,0)),e,False);TRK+=[(k+'_a','pt_'+k+'_b'),(k+'_b','pt_'+k+'_a')]
bpy.ops.object.mode_set(mode='POSE');P=rig.pose.bones
for b in P: b.rotation_mode='XYZ'
for a,b in TRK: q=P[a].constraints.new('DAMPED_TRACK');q.target=rig;q.subtarget=b;q.track_axis='TRACK_Y'
for e,z0_,z1_,rl in g['LIMITES']:
    q=P[e].constraints.new('LIMIT_LOCATION');q.owner_space='LOCAL';q.use_min_z=q.use_max_z=True;q.min_z,q.max_z=z0_,z1_
    if rl: q=P[e].constraints.new('LIMIT_ROTATION');q.owner_space='LOCAL';q.use_limit_y=True;q.min_y,q.max_y=-rl,rl
c=P['CTRL']
for n,a,b,ds in g['PROPS']: c[n]=0.0;c.id_properties_ui(n).update(min=a,max=b,description=ds)
def drv(bn,path,i,prop,ex):
    d=P[bn].driver_add(path,i).driver;d.type='SCRIPTED';v=d.variables.new();v.name='v';v.targets[0].id=rig;v.targets[0].data_path=f'pose.bones["CTRL"]["{prop}"]';d.expression=ex
for a_ in g['DRIVERS']: drv(*a_)
bpy.ops.object.mode_set(mode='OBJECT');ad.display_type='STICK';rig.show_in_front=True
for o in F: o.hide_render=False;o.parent=rig;q=o.modifiers.new('Rig','ARMATURE');q.object=rig
cl={k:bpy.data.collections.new(k) for k in('Carroceria','Mecanica','Ruedas','Rig')}
for k in cl.values(): sc.collection.children.link(k)
for o in F+[rig]:
    k='Rig' if o is rig else 'Ruedas' if o.name.startswith('Rueda') else 'Mecanica' if o['g']=='mec' else 'Carroceria'
    for q in list(o.users_collection): q.objects.unlink(o)
    cl[k].objects.link(o)
for m in list(bpy.data.materials):
    if m.users==0: bpy.data.materials.remove(m)
for i in list(bpy.data.images):
    if i.name not in IM and i.users==0: bpy.data.images.remove(i)
for i in IM.values(): i.pack()
bpy.ops.wm.save_as_mainfile(filepath=RUTA+NOMBRE+'_base.blend',compress=True);print('OK',len(F),'objetos',len(ad.bones),'huesos')

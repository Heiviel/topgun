import bpy,sys,os,math;from mathutils import Vector as V
bpy.ops.wm.open_mainfile(filepath=os.getcwd()+'/Orix_base.blend');sc=bpy.context.scene;r=bpy.data.objects['Rig_Orix'];P=r.pose.bones;c=P['CTRL']
exec(open('escena.py').read())
C0=dict(q1=((6.6,-6.9,1.05),(.25,-.05,1.22),58),q2=((2.2,-5.4,1.9),(.05,-1.9,1.25),50),q3=((-6.0,6.6,3.0),(0,.2,1.2),58),q4=((3.9,-.1,1.6),(.6,.1,1.5),34))
C1=dict(r1=((5.6,5.4,4.0),(0,.1,1.3),46),r2=((5.4,-5.6,4.0),(0,-.1,1.3),46),r3=((3.2,-1.0,2.3),(0,.0,1.7),36))
K=sys.argv[1:] or list(C0)+list(C1)
for k in K:
    if k in C0: shot(k+'.png',*C0[k])
for p in('capo','puerta_L','puerta_R','porton'): c[p]=1.
c['direccion']=-.9
for e,a in(('eje_F',.09),('eje_R',-.11)): P[e].rotation_euler[1]=a
r.update_tag()
for k in K:
    if k in C1: shot(k+'.png',*C1[k])

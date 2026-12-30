import bpy
def gpu():
    p=bpy.context.preferences.addons['cycles'].preferences;p.compute_device_type='OPTIX';p.get_devices()
    for d in p.devices: d.use=d.type!='CPU'
    bpy.context.scene.cycles.device='GPU'
    return [d.name for d in p.devices if d.use]

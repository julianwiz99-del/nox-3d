import json,bpy,debt; from mathutils import Vector; from bpy_extras.object_utils import world_to_camera_view as w
o={}
for n,N,mm in(("dkS",104,"lscr"),("bthP",84,"scr")):
    B,P=debt.DEBT[n]; S=B(); sc=bpy.context.scene; sc.render.resolution_x=1080; sc.render.resolution_y=1920; ob=[x for x in bpy.data.objects if x.type=='MESH' and x.data.materials and x.data.materials[0].name==mm][-1]; V=[v.co for v in ob.data.vertices]; y=min(v.y for v in V); X=max(v.x for v in V); Z=max(v.z for v in V); R=[]
    for f in range(N):
        P(S,f/30); bpy.context.view_layer.update(); R.append([(lambda p:[round(p.x*1080,2),round((1-p.y)*1920,2)])(w(sc,S['cam'],ob.matrix_world@Vector((x,y,z)))) for x,z in((-X,Z),(X,Z),(X,-Z),(-X,-Z))])
    o[n]=R
json.dump(o,open("/home/claude/retro-video-engine/blender/jan2/corners.json","w"))

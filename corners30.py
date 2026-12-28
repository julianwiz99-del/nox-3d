import json,bpy,planner; from mathutils import Vector; from bpy_extras.object_utils import world_to_camera_view as w
o={}
for n,N in(("dscr",125),("tray",110)):
    B,P=planner.PLAN[n]; S=B(); sc=bpy.context.scene; sc.render.resolution_x=1080; sc.render.resolution_y=1920; ob=[x for x in bpy.data.objects if x.type=='MESH' and x.data.materials and x.data.materials[0].name==('lscr' if n=='dscr' else 'scr')][0]; V=[v.co for v in ob.data.vertices]; y=min(v.y for v in V); X=max(v.x for v in V); Z=max(v.z for v in V); R=[]
    for f in range(N):
        P(S,f/30); bpy.context.view_layer.update(); q=[]
        for x,z in((-X,Z),(X,Z),(X,-Z),(-X,-Z)): p=w(sc,S['cam'],ob.matrix_world@Vector((x,y,z))); q.append([round(p.x*1080,2),round((1-p.y)*1920,2)])
        R.append(q)
    o[n]=R
json.dump(o,open("/home/claude/retro-video-engine/blender/planner/corners.json","w"))

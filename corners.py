import sys,json,bpy,scenes; from mathutils import Vector; from bpy_extras.object_utils import world_to_camera_view as w
S=scenes.screen(); sc=bpy.context.scene; sc.render.resolution_x=1080; sc.render.resolution_y=1920; o=[x for x in bpy.data.objects if x.type=='MESH' and x.data.materials and x.data.materials[0].name=='lscr'][0]; out=[]
for f in range(int(sys.argv[1])):
    scenes.p_screen(S,f/30); bpy.context.view_layer.update(); y=min(v.co.y for v in o.data.vertices); q=[]
    for x,z in((-.1875,.1225),(.1875,.1225),(.1875,-.1225),(-.1875,-.1225)): p=w(sc,S['cam'],o.matrix_world@Vector((x,y,z))); q.append([p.x*1080,(1-p.y)*1920])
    out.append(q)
json.dump(out,open(sys.argv[2],'w'))

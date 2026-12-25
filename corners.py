import sys,json,bpy,scenes,shots; from mathutils import Vector; from bpy_extras.object_utils import world_to_camera_view as w
def go(name,mn,n,out):
    B,P=shots.SHOTS[name]; S=B(); sc=bpy.context.scene; sc.render.resolution_x=1080; sc.render.resolution_y=1920; o=[x for x in bpy.data.objects if x.type=='MESH' and x.data.materials and x.data.materials[0].name==mn][0]; V=[v.co for v in o.data.vertices]; y=min(v.y for v in V); X=max(v.x for v in V); Z=max(v.z for v in V); R=[]
    for f in range(n):
        P(S,f/30); bpy.context.view_layer.update(); q=[]
        for x,z in((-X,Z),(X,Z),(X,-Z),(-X,-Z)): p=w(sc,S['cam'],o.matrix_world@Vector((x,y,z))); q.append([p.x*1080,(1-p.y)*1920])
        R.append(q)
    out[name]=R
o={}; go('screenL','lscr',101,o); go('nightA','scr',103,o); json.dump(o,open(sys.argv[1],'w')); print({k:v[0] for k,v in o.items()})

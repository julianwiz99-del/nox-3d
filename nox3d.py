"""Muñeco 3D de Nox y utilería para Blender (bpy). Todo se actualiza por cuadro con pose()."""
import bpy, math, random
from mathutils import Vector, Matrix, Euler
R=math.radians
def lerp(a,b,t): return a+(b-a)*t
def ease(t): t=max(0,min(1,t)); return t*t*(3-2*t)
def seg(t,a,b): return ease((t-a)/(b-a))
def back(t):
    t=max(0,min(1,t)); c=1.7; return 1+(c+1)*(t-1)**3+c*(t-1)**2
def hexc(h):
    h=h.lstrip('#'); return tuple(((int(h[i:i+2],16)/255)**2.2) for i in (0,2,4))+(1,)
_m={}
def mat(name,color='#888888',rough=.55,metal=0,emit=0,coat=0,alpha=1,trans=0,sheen=0):
    if name in _m: return _m[name]
    m=bpy.data.materials.new(name); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; I=b.inputs; c=hexc(color)
    I['Base Color'].default_value=c; I['Roughness'].default_value=rough; I['Metallic'].default_value=metal
    I['Coat Weight'].default_value=coat; I['Alpha'].default_value=alpha; I['Transmission Weight'].default_value=trans; I['Sheen Weight'].default_value=sheen
    if emit>=.6: I['Base Color'].default_value=(0,0,0,1)
    if emit: I['Emission Color'].default_value=c; I['Emission Strength'].default_value=emit
    _m[name]=m; return m
def link(o,m=None,parent=None,smooth=True):
    if o.name not in bpy.context.scene.collection.objects: bpy.context.scene.collection.objects.link(o)
    if m: o.data.materials.append(m)
    if parent: o.parent=parent
    if smooth and o.type=='MESH':
        for p in o.data.polygons: p.use_smooth=True
    return o
def empty(loc=(0,0,0),parent=None,name='E'):
    o=bpy.data.objects.new(name,None); bpy.context.scene.collection.objects.link(o); o.location=loc; o.parent=parent; return o
import bmesh
def _bm(fn,name):
    bm=bmesh.new(); fn(bm); me=bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); return bpy.data.objects.new(name,me)
def ball(loc,s,m,parent=None,rot=(0,0,0),seg_=40):
    if not hasattr(s,'__len__'): s=(s,)*3
    o=_bm(lambda b:bmesh.ops.create_uvsphere(b,u_segments=seg_,v_segments=seg_//2,radius=1),'ball'); o.location=loc;o.scale=s;o.rotation_euler=rot; return link(o,m,parent)
def box(loc,s,m,parent=None,r=.02,rot=(0,0,0),segs=4):
    def f(b):
        bmesh.ops.create_cube(b,size=1)
        for v in b.verts: v.co=Vector((v.co.x*s[0],v.co.y*s[1],v.co.z*s[2]))
    o=_bm(f,'box'); o.location=loc;o.rotation_euler=rot; link(o,m,parent)
    if r:
        d=o.modifiers.new('b','BEVEL'); d.width=min(r,min(s)*.49); d.segments=segs; d.limit_method='NONE'
    return o
def cyl(loc,r1,r2,h,m,parent=None,rot=(0,0,0),bev=.01,n=40):
    o=_bm(lambda b:bmesh.ops.create_cone(b,cap_ends=True,segments=n,radius1=r1,radius2=r2,depth=h),'cyl'); o.location=loc;o.rotation_euler=rot; link(o,m,parent)
    if bev:
        d=o.modifiers.new('b','BEVEL'); d.width=bev; d.segments=3; d.angle_limit=R(40)
    return o
def tube(pts,r,m,parent=None,radii=None,name='tube'):
    c=bpy.data.curves.new(name,'CURVE'); c.dimensions='3D'; c.bevel_depth=r; c.bevel_resolution=6; c.resolution_u=10; c.use_fill_caps=True
    s=c.splines.new('NURBS'); s.points.add(len(pts)-1); s.use_endpoint_u=True; s.order_u=min(4,len(pts))
    o=bpy.data.objects.new(name,c); bpy.context.scene.collection.objects.link(o); c.materials.append(m); o.parent=parent
    settube(o,pts,radii); return o
def settube(o,pts,radii=None):
    s=o.data.splines[0]
    for i,p in enumerate(pts):
        s.points[i].co=(*p,1)
        if radii: s.points[i].radius=radii[i]
def text(s,size,m,loc,rot=(R(90),0,0),parent=None,font=None,ext=.004):
    c=bpy.data.curves.new('t','FONT'); c.body=s; c.size=size; c.align_x='CENTER'; c.align_y='CENTER'; c.extrude=ext; c.materials.append(m)
    if font: c.font=bpy.data.fonts.load(font,check_existing=True)
    o=bpy.data.objects.new('t',c); bpy.context.scene.collection.objects.link(o); o.location=loc;o.rotation_euler=rot;o.parent=parent; return o

# ---- expresiones: cada ojo es una curva de 9 puntos en (azimut, elevación) sobre el casco
N=9
def _line(side): return [(side*lerp(-1,54,i/(N-1)), -1.5-2.5*(i/(N-1))**2) for i in range(N)]
def _happy(side): return [(side*lerp(11,41,i/(N-1)), -9+15*math.sin(math.pi*i/(N-1))) for i in range(N)]
def _closed(side): return [(side*lerp(11,41,i/(N-1)), -2-8*math.sin(math.pi*i/(N-1))) for i in range(N)]
def _flat(side): return [(side*lerp(12,40,i/(N-1)), 0) for i in range(N)]
EXP={'line':_line,'happy':_happy,'closed':_closed,'flat':_flat}

class Doll:
    """Muñeco chibi. Frente = -Y. Brazos = tubos entre hombro, codo y mano."""
    def __init__(s,loc=(0,0,0),rot=0,nox=True,skin='#E8B48E',top='#1C1D22',hair='#3A2A20',font=None,tag='',bun=False,cap=None,shades=False,mouth='smile'):
        s.nox=nox; s.root=empty(loc); s.root.rotation_euler[2]=rot; s.id=tag or str(id(s))
        T=mat('top'+s.id,top,.85,sheen=.35); s.T=T
        K=mat('skin'+s.id,skin,.5) if not nox else mat('glove','#15161A',.38,coat=.35)
        s.K=K
        s.body=empty((0,0,0),s.root)
        s.torso=ball((0,0,.99),(.235,.175,.315),T,s.body)
        ball((0,0,.80),(.25,.185,.17),T,s.body)
        s.neck=empty((0,0,1.27),s.body); s.headp=empty((0,0,0),s.neck)
        if nox:
            H=mat('helmet','#0B0C0F',.24,metal=.25,coat=.8); O=mat('glow','#FF7600',.6,emit=1.25); s.O=O
            s.hr=(.262,.272,.30); s.hc=(0,-.01,.275)
            ball(s.hc,s.hr,H,s.headp,seg_=64)
            for sd in(-1,1):
                cyl((sd*.255,.01,.27),.075,.062,.05,mat('ear','#1A1B20',.35,metal=.5),s.headp,rot=(0,R(90),0))
                cyl((sd*.283,.01,.27),.040,.040,.012,mat('ear2','#2B2D34',.3,metal=.6),s.headp,rot=(0,R(90),0))
            for sd in(-1,1): tube([s.surf(sd*(20+10*k),34+k*9,1.004) for k in range(5)],.0035,mat('thin','#FF7600',.6,emit=.8),s.headp)
            s.eyes={sd:tube([s.surf(*p) for p in _line(sd)],.0135,O,s.headp) for sd in(-1,1)}
            # capucha y cordones
            hood=_bm(lambda b:None,'x'); 
            tube([(.20*math.cos(a),.03+.17*math.sin(a),1.262+.035*math.sin(a)) for a in [R(-75+x*330/11-90+75+90) for x in range(12)]],.062,T,s.body)
            for sd in(-1,1):
                tube([(sd*.055,-.165,1.225),(sd*.06,-.20,1.15),(sd*.058,-.197,1.08)],.0075,mat('cord','#D9D9DE',.7),s.body)
                ball((sd*.058,-.197,1.075),(.011,.011,.018),mat('cord','#D9D9DE'),s.body)
            text('N',.13,mat('logo','#FF8A1F',.6,emit=.8),(0,-.186,.98),(R(84),0,0),s.body,font)
        else:
            s.hr=(.235,.235,.26); s.hc=(0,0,.24); ball(s.hc,s.hr,K,s.headp,seg_=48)
            h=mat('hair'+s.id,hair,.7); ball((0,.035,.31),(.252,.24,.235),h,s.headp)
            for sd in(-1,1): ball(s.surf(sd*20,2,1.0),(.019,.010,.026),mat('eye','#15151A',.2),s.headp)
            if mouth=='smile': tube([s.surf(a,-24-6*math.cos(R(a*5)),1.005) for a in(-15,-8,0,8,15)],.007,mat('eye'),s.headp)
            elif mouth=='flat': tube([s.surf(a,-25+3*math.cos(R(a*5)),1.005) for a in(-11,-5,0,5,11)],.007,mat('eye'),s.headp)
            s.mouth=ball(s.surf(0,-31,.975),(.05,.02,.05),mat('mouth','#3B1418',.6),s.headp) if mouth=='open' else None
            if bun: ball((0,.17,.50),(.10,.10,.10),h,s.headp); ball((0,.02,.36),(.250,.235,.225),h,s.headp)
            if cap:
                q=mat('cap'+s.id,cap,.6); ball((0,.01,.335),(.258,.255,.21),q,s.headp); ball((0,-.23,.375),(.17,.15,.022),q,s.headp,rot=(R(8),0,0))
            if shades:
                for sd in(-1,1): ball(s.surf(sd*21,4,1.02),(.072,.022,.052),mat('shade','#0B0C10',.12,coat=.9),s.headp,rot=(0,0,R(sd*21)))
                tube([s.surf(a,7,1.05) for a in(-12,0,12)],.008,mat('shade'),s.headp)
        s.arm={}; s.hand={}; s.cuff={}
        for sd in(-1,1):
            s.arm[sd]=tube([(0,0,0)]*4,.068,T,s.body); s.hand[sd]=empty((0,0,0),s.body)
            ball((0,0,0),(.062,.054,.066),K,s.hand[sd]); ball((sd*-.045,-.02,.022),(.022,.022,.036),K,s.hand[sd],rot=(0,sd*R(-30),0))
        s.legs=None
    def surf(s,az,el,k=1.0):
        a,e=R(az),R(el); return (s.hc[0]+k*s.hr[0]*math.sin(a)*math.cos(e), s.hc[1]-k*s.hr[1]*math.cos(a)*math.cos(e), s.hc[2]+k*s.hr[2]*math.sin(e))
    def eyes_mix(s,a,b='line',t=0,shift=(0,0),blink=0):
        for sd in(-1,1):
            A,B=EXP[a](sd),EXP[b](sd); pts=[]
            for (x0,y0),(x1,y1) in zip(A,B):
                x,y=lerp(x0,x1,t),lerp(y0,y1,t); y=lerp(y,-1.5,blink*.8); pts.append(s.surf(x+shift[0],y+shift[1],1.0))
            settube(s.eyes[sd],pts,[lerp(1,1.35,t)*(1-.45*blink)]*N)
    def head(s,yaw=0,pitch=0,roll=0): s.headp.rotation_euler=Euler((R(pitch),R(roll),R(yaw)),'XYZ')
    def reach(s,sd,target,bend=(0,.12,-.16),rot=(0,0,0)):
        """target en coordenadas del cuerpo"""
        sh=Vector((sd*.20,-.005,1.15)); h=Vector(target); mid=(sh+h)/2+Vector((sd*abs(bend[0]) if bend[0] else sd*.10,bend[1],bend[2]))
        d=(h-mid).normalized(); w=h-d*.055
        settube(s.arm[sd],[sh,sh+(mid-sh)*.55+Vector((sd*.02,0,0)),mid,w],[1.12,1.05,.98,.86]); s.hand[sd].location=h; s.hand[sd].rotation_euler=rot

    def stand(s,pant='#3F4658',shoe='#F2F2F2',walk=0,sit=False,amp=.17):
        P=mat('pant'+s.id,pant,.85,sheen=.2); Q=mat('sh'+s.id,shoe,.5,coat=.2)
        if not s.legs: s.legs={sd:(tube([(0,0,0)]*4,.088,P,s.root),ball((0,0,0),(.075,.125,.055),Q,s.root)) for sd in(-1,1)}
        for sd in(-1,1):
            L,F=s.legs[sd]
            if sit:
                settube(L,[(sd*.10,-.02,.72),(sd*.12,-.28,.74),(sd*.12,-.42,.62),(sd*.12,-.42,.12)]); F.location=(sd*.12,-.47,.055)
            else:
                a=math.sin(walk+(0 if sd>0 else math.pi)); y=-amp*a if walk else 0; z=max(0,.07*math.cos(walk+(0 if sd>0 else math.pi))) if walk else 0
                settube(L,[(sd*.095,0,.82),(sd*.105,y*.35-.02,.5),(sd*.105,y*.75,.3+z*.5),(sd*.105,y,.09+z)]); F.location=(sd*.105,y-.045,.055+z)
def area(loc,to,e,size,col):
    l=bpy.data.lights.new('a','AREA'); l.energy=e; l.size=size; l.color=hexc(col)[:3]; o=bpy.data.objects.new('a',l); bpy.context.scene.collection.objects.link(o); o.location=loc; o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); return o
def world(col,k):
    w=bpy.data.worlds.new('w'); bpy.context.scene.world=w; w.use_nodes=True; n=w.node_tree.nodes['Background']; n.inputs[0].default_value=hexc(col); n.inputs[1].default_value=k
def camera(lens=46,f=1.8):
    sc=bpy.context.scene; c=bpy.data.cameras.new('c'); o=bpy.data.objects.new('c',c); sc.collection.objects.link(o); sc.camera=o; c.lens=lens; c.sensor_fit='VERTICAL'; c.sensor_height=36; c.dof.use_dof=True; c.dof.aperture_fstop=f; return o
def aim(cam,loc,tgt,focus=None):
    loc,tgt=Vector(loc),Vector(tgt); cam.location=loc; cam.rotation_euler=(tgt-loc).to_track_quat('-Z','Y').to_euler(); cam.data.dof.focus_distance=(Vector(focus or tgt)-loc).length
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True); _m.clear(); return {}
def plant(x,y,s=1,pot='#C8643C'):
    g=mat('leaf','#3F8F4E',.55,coat=.2); cyl((x,y,.2*s),.15*s,.20*s,.4*s,mat('pot'+pot,pot,.7)); random.seed(int(x*10)+7)
    for i in range(12):
        a=i*2.4; l=(.45+.25*random.random())*s; tip=(x+math.cos(a)*l*.65,y+math.sin(a)*l*.45,.45*s+l*1.1); tube([(x,y,.38*s),(x+math.cos(a)*.1*s,y+math.sin(a)*.1*s,.38*s+l*.8),tip],.011*s,g); ball(tip,(.10*s,.05*s,.16*s),g,rot=(0,math.cos(a)*.8,a))
def phone(parent=None,loc=(0,0,0),rot=(0,0,0),glow=1.2,name='scr'):
    P=empty(loc,parent); P.rotation_euler=rot; box((0,0,0),(.105,.012,.205),mat('ph','#101114',.25,metal=.4,coat=.5),P,r=.006); box((0,-.0068,0),(.095,.001,.194),mat(name,'#FF7A10',.3,emit=glow),P,r=0); return P
def lamp(x,y,z,e=10,shade='#F3E3C8'):
    cyl((x,y,z+.02),.07,.07,.03,mat('brass','#B98A46',.3,metal=.8)); tube([(x,y,z+.02),(x,y,z+.26)],.010,mat('brass')); m=mat('lshade'+shade,shade,.8,emit=.95); cyl((x,y,z+.33),.13,.085,.17,m,bev=0); l=bpy.data.lights.new('p','POINT'); l.energy=e; l.color=hexc('#FFB463')[:3]; l.shadow_soft_size=.12; o=bpy.data.objects.new('p',l); bpy.context.scene.collection.objects.link(o); o.location=(x,y-.02,z+.52)
def window(x,y,z,w,h,sky,emit=1.4,frame='#F4F1EA',city=None,stars=0,sun=None):
    f=mat('wf'+frame,frame,.45,coat=.2); box((x,y,z),(w+.14,.10,h+.14),f,r=.03); box((x,y-.055,z),(w,.02,h),mat('sky'+sky,sky,.9,emit=emit),r=0); random.seed(3)
    if sun: cyl((x+w*.15,y-.068,z-h*.18),.17,.17,.004,mat('sun',sun,emit=1.0),rot=(R(90),0,0),bev=0)
    if city:
        n=6
        for i in range(n): q=.18+.42*random.random(); box((x-w/2+w*(i+.5)/n,y-.075,z-h/2+h*q/2),(w/n*.82,.012,h*q),mat('ct'+city,city,.9,emit=.6),r=0)
    for i in range(stars): ball((x+random.uniform(-.47,.47)*w,y-.07,z+random.uniform(-.1,.46)*h),.006,mat('star','#FFFFFF',emit=1.0),seg_=8)
    box((x,y-.085,z),(.032,.03,h),f,r=.005); box((x,y-.085,z),(w,.03,.032),f,r=.005)
def laptop(loc,rot,open_=105,glow=1.0,parent=None):
    L=empty(loc,parent); L.rotation_euler=(0,0,rot); s=mat('lap','#B9BDC4',.3,metal=.75); box((0,0,.010),(.40,.28,.018),s,L,r=.008); box((0,.03,.0195),(.35,.13,.002),mat('keys','#23252B',.6),L,r=0); box((0,-.09,.0195),(.12,.07,.002),mat('pad','#A3A7AE',.3,metal=.5),L,r=0)
    H=empty((0,.135,.018),L); H.rotation_euler=(R(-(open_-90)),0,0); box((0,.006,.135),(.40,.012,.27),s,H,r=.006); sc=box((0,-.0012,.137),(.375,.001,.245),mat('lscr','#FFF3E4',.3,emit=glow),H,r=0); return L,H,sc

import bpy, sys, math, random, os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from nox3d import *
def build(font):
    bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; S={}
    W=mat('wall','#E9D9C2',.9); W2=mat('wall2','#5E8C86',.85); wood=mat('wood','#B9783F',.45,coat=.25); white=mat('white','#F4F1EA',.45,coat=.2); steel=mat('steel','#C9CDD2',.28,metal=.9)
    box((0,2.6,1.6),(7,.1,3.6),W,r=0); box((0,2.53,.45),(7,.06,.95),W2,r=0); box((0,2.51,.94),(7,.08,.05),white,r=.01)
    box((0,0,-.05),(9,9,.1),mat('floor','#C9B79E',.5,coat=.15),r=0)
    # ventana
    box((-.95,2.53,1.95),(1.35,.10,1.25),white,r=.03); box((-.95,2.475,1.95),(1.2,.02,1.10),mat('sky','#A9D8F5',.9,emit=1.6),r=0)
    for i in range(5): box((-1.45+i*.25,2.455,1.50+.12*((i*7)%4)),(.20,.012,.35+.24*((i*7)%4)),mat('city','#7FB2D6',.9,emit=.8),r=0)
    box((-.95,2.445,1.95),(.035,.03,1.1),white,r=.005); box((-.95,2.445,1.95),(1.2,.03,.035),white,r=.005)
    # mesada, heladera, cafetera
    box((1.25,2.15,.45),(2.0,.7,.9),mat('cab','#3E6A66',.5,coat=.2),r=.02); box((1.25,2.13,.92),(2.06,.76,.05),white,r=.015)
    for x in(.6,1.25,1.9): box((x-.0,1.785,.5),(.58,.02,.72),mat('cab2','#4B7C77',.5,coat=.2),r=.015); box((x+.2,1.765,.75),(.02,.02,.12),steel,r=.006)
    box((.75,2.15,1.13),(.30,.34,.38),mat('cof','#24262C',.35,coat=.4),r=.04); box((.75,1.99,1.05),(.20,.06,.16),mat('cof2','#0E0F12'),r=.02); cyl((.75,1.93,1.0),.04,.045,.09,white)
    ball((.86,1.97,1.26),.012,mat('led','#FF4A1A',emit=6))
    box((1.25,2.40,1.95),(1.9,.36,.62),mat('cab2'),r=.02)
    cyl((.28,2.47,2.45),.17,.17,.04,white,rot=(R(90),0,0)); tube([(.28,2.44,2.45),(.28,2.44,2.55)],.006,mat('eye','#15151A')); tube([(.28,2.44,2.45),(.35,2.44,2.45)],.006,mat('eye'))
    # planta
    cyl((-1.75,2.05,.22),.17,.22,.44,mat('pot','#C8643C',.7)); g=mat('leaf','#3F8F4E',.55,coat=.2); random.seed(4)
    for i in range(13):
        a=i*2.4; l=.45+.25*random.random(); tip=(-1.75+math.cos(a)*l*.65,2.05+math.sin(a)*l*.45,.5+l*1.1); tube([(-1.75,2.05,.42),(-1.75+math.cos(a)*.1,2.05+math.sin(a)*.1,.42+l*.8),tip],.012,g); ball(tip,(.10,.05,.16),g,rot=(0,math.cos(a)*.8,a))
    # lámpara colgante
    tube([(.0,.25,3.4),(.0,.25,2.62)],.008,mat('eye')); cyl((0,.25,2.54),.27,.08,.20,mat('lamp','#FF8A1F',.4,coat=.4)); ball((0,.25,2.46),.07,mat('bulb','#FFE2B0',emit=14))
    # mesa
    box((0,-.52,.735),(1.9,.95,.055),wood,r=.025); 
    for x in(-.8,.8): cyl((x,-.35,.36),.03,.04,.72,steel)
    # silla
    box((0,.26,.98),(.50,.05,.55),mat('chair','#D9572B',.5,coat=.2),r=.10); box((0,.02,.46),(.5,.5,.06),mat('chair'),r=.03)
    # vianda
    B=S['box']=empty((.03,-.60,.763)); gl=mat('tup','#CFE9F5',.08,alpha=.28,coat=.6)
    for dx,dy,sx,sy in((-.145,0,.012,.24),(.145,0,.012,.24),(0,-.115,.30,.012),(0,.115,.30,.012)): box((dx,dy,.045),(sx,sy,.09),gl,B,r=.005)
    box((0,0,.006),(.29,.23,.012),gl,B,r=.004)
    pa=mat('pasta','#F0B94A',.42,coat=.3); random.seed(9)
    for i in range(46):
        x,y=random.uniform(-.115,.115),random.uniform(-.085,.085); a=random.random()*6.28; r=random.uniform(.03,.06); z=.03+.055*random.random()*(1-(x/.15)**2)
        tube([(x+r*math.cos(a+k*1.1),y+r*.8*math.sin(a+k*1.1),z+.012*math.sin(k*2+i)) for k in range(5)],.0062,pa,B)
    for x,y in((-.05,.02),(.04,-.03),(.075,.045)): ball((x,y,.098),.026,mat('meat','#8E3B22',.5,coat=.3),B)
    for x,y in((-.02,-.05),(.0,.055),(-.09,-.02),(.09,-.0)): ball((x,y,.092),(.017,.012,.005),g,B,rot=(.4,.3,x*20))
    lid=box((.33,-.70,.775),(.31,.25,.02),mat('lid','#FF8A1F',.45,coat=.2),r=.01,rot=(0,0,.35))
    # vaso y servilleta
    cyl((-.62,-.42,.83),.042,.05,.13,mat('mug','#F4F1EA',coat=.4)); tube([(-.67,-.42,.87),(-.72,-.42,.86),(-.72,-.42,.80),(-.665,-.42,.79)],.010,mat('mug'))
    # celular
    P=S['phone']=empty((-.34,-.68,.772)); P.rotation_euler=(0,0,.28); box((0,0,0),(.105,.205,.012),mat('ph','#101114',.25,metal=.4,coat=.5),P,r=.006)
    S['scr']=box((0,0,.0068),(.095,.194,.001),mat('scr','#FF7A10',.3,emit=.01),P,r=0)
    # Nox
    n=S['nox']=Doll((0,.0,0),0,True,font=font,tag='nox')
    F=S['fork']=empty((0,0,0),n.hand[1]); tube([(0,-.0,-.055),(0,-.03,.03),(0,-.075,.10)],.0055,steel,F)
    for d in(-.012,-.004,.004,.012): tube([(d,-.075,.10),(d,-.095,.118),(d,-.11,.145)],.0022,steel,F)
    S['bite']=empty((0,-.105,.135),F)
    for k in range(5): tube([(.022*math.cos(k+j*1.3),.018*math.sin(k+j*1.3),-.004*j+.002*k) for j in range(6)],.0055,pa,S['bite'])
    # compañeros
    c=S['c1']=Doll((.62,1.55,0),R(150),False,skin='#D79A74',top='#7FA7D9',hair='#2B1D16',tag='c1'); 
    for sd in(-1,1): tube([(sd*.09,0,.78),(sd*.10,0,.4),(sd*.10,0,.06)],.075,mat('pant','#33405A',.8),c.root); ball((sd*.10,-.04,.045),(.07,.12,.05),mat('shoe','#22242A'),c.root)
    d=S['c2']=Doll((-1.28,1.35,0),R(-38),False,skin='#F0C6A4',top='#D98AA0',hair='#A5552B',tag='c2')
    for sd in(-1,1): tube([(sd*.09,0,.78),(sd*.10,0,.4),(sd*.10,0,.06)],.075,mat('pant2','#4A4038',.8),d.root); ball((sd*.10,-.04,.045),(.07,.12,.05),mat('shoe'),d.root)
    cyl((0,-.06,.02),.036,.04,.09,white,d.hand[1])
    # luces
    def area(loc,to,e,size,col):
        l=bpy.data.lights.new('a','AREA'); l.energy=e; l.size=size; l.color=hexc(col)[:3]; o=bpy.data.objects.new('a',l); sc.collection.objects.link(o); o.location=loc; o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); return o
    area((-2.3,-1.9,2.9),(0,0,1.1),120,1.3,'#FFE9CF'); area((2.6,-1.6,2.0),(0,0,1.1),38,1.6,'#BFD8FF'); area((1.5,1.4,2.9),(0,0,1.4),95,.7,'#FFB36B'); area((-1.6,1.5,2.8),(0,0,1.4),70,.7,'#FFD9A8')
    area((0,1.0,3.3),(0,2.2,.8),75,2.4,'#FFF0DC')
    S['pl']=area((-.34,-.72,.86),(-.25,-.1,1.3),.01,.12,'#FF8A1F')
    w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=hexc('#CFE0EE'); w.node_tree.nodes['Background'].inputs[1].default_value=.35
    cam=bpy.data.cameras.new('c'); S['cam']=bpy.data.objects.new('c',cam); sc.collection.objects.link(S['cam']); sc.camera=S['cam']; cam.lens=46; cam.sensor_fit='VERTICAL'; cam.sensor_height=36; cam.dof.use_dof=True; cam.dof.focus_distance=3.0; cam.dof.aperture_fstop=1.6
    return S
def pose(S,t):
    n=S['nox']; TB=1.35  # vibra el celular
    # cámara: empuje suave
    cx=S['cam']; k=ease(t/3.2); loc=Vector((-.10+.05*k,-3.10+.32*k,1.62-.02*k)); tgt=Vector((0,-.1,1.40)); cx.location=loc; cx.rotation_euler=(tgt-loc).to_track_quat('-Z','Y').to_euler(); cx.data.dof.focus_distance=(Vector((0,-.25,1.45))-loc).length
    br=math.sin(t*2.6)
    # comer: baja al plato, sube a la boca, mastica; tras el cobro repite
    dip=(.10,-.47,.925); mouth=(.125,-.40,1.335)
    def eat(u):  # 0..1 : plato->boca->plato
        a=seg(u,.12,.46)-seg(u,.72,1.0); p=[lerp(dip[i],mouth[i],a) for i in range(3)]; p[1]-=.07*math.sin(math.pi*a); return p,a
    if t<TB+.25: p,a=eat((t+.10)/1.45)
    elif t<2.35:
        p,a=list(dip),0
    else: p,a=eat((t-2.35)/1.45)
    stir=.012*math.sin(t*11)*(1-a)*(1 if t<TB else .15)
    n.reach(1,(p[0]+stir,p[1],p[2]),bend=(.13,.10,-.10),rot=(R(lerp(105,-2,a)),R(-8),R(lerp(8,20,a))))
    ate=(.62<=(t+.10)/1.45<1.2) or t>3.24
    S['bite'].scale=(0.001,)*3 if ate or (t>TB and t<2.45) else (1,1,1)
    n.reach(-1,(-.20,-.36+.006*br,.795),bend=(.14,.06,-.07),rot=(R(70),0,R(25)))
    look=seg(t,TB+.10,TB+.34)-seg(t,2.45,2.75)
    chew=.9*math.sin(t*15)*(1 if (.75<t<TB) else 0)
    n.head(yaw=lerp(4*math.sin(t*1.2),-17,look),pitch=lerp(9-7*a,15,look)+chew,roll=lerp(1.5*br*.5,-7,look))
    hp=seg(t,TB+.34,TB+.56); bl=max(0,1-abs(t-.42)/.07)
    n.eyes_mix('line','happy',hp,shift=(0,lerp(-1,4,look)),blink=bl)
    n.body.rotation_euler=(R(lerp(1.5,5,look)+.35*br),R(lerp(0,-2.5,look)),R(lerp(0,-4,look)))
    bounce=.022*math.exp(-6*max(0,t-TB-.40))*math.sin(max(0,t-TB-.40)*22) if t>TB+.40 else 0
    n.body.location=(0,0,.004*br+bounce)
    # celular
    on=1 if t>TB else 0; q=math.exp(-3.2*max(0,t-TB))*on
    S['phone'].location=(-.34+.006*math.sin(t*95)*q,-.68,.772+.010*abs(math.sin(t*60))*q); S['phone'].rotation_euler=(0,0,.28+.05*math.sin(t*88)*q)
    g=bpy.data.materials['scr'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength']; f=seg(t,TB,TB+.12); g.default_value=.03+1.25*f; S['pl'].data.energy=.01+2.6*f
    # compañeros
    c=S['c1']; c.head(yaw=6*math.sin(t*1.3),pitch=6); c.reach(1,(.13,-.33,1.05)); c.reach(-1,(-.16,-.32,1.0+.03*math.sin(t*3)))
    d=S['c2']; d.head(yaw=10+5*math.sin(t*1.7),pitch=-2+2.5*math.sin(t*6)); d.reach(1,(.17,-.27,1.12+.012*math.sin(t*2.2)),rot=(0,0,0)); d.reach(-1,(-.27,-.13+.03*math.sin(t*5),.98+.05*math.sin(t*4)))

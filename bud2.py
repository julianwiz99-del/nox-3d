"""Escenas del reel 'BUDGET' (2 ene): ascensor, pasta de dientes, Cancun, prestamo de la hermana, Netflix, renuncia."""
from debt import *
from debt import _h,_mn
from nox3d import _bm
from planner import _gl
HERE=os.path.dirname(os.path.abspath(__file__))
def pic(name,w,h,parent=None,loc=(0,0,0),rot=(0,0,0),e=.95):
    me=bpy.data.meshes.new('pic'); me.from_pydata([(-w/2,0,-h/2),(w/2,0,-h/2),(w/2,0,h/2),(-w/2,0,h/2)],[],[(0,1,2,3)]); u=me.uv_layers.new(); [setattr(u.data[i],'uv',q) for i,q in enumerate(((0,0),(1,0),(1,1),(0,1)))]
    o=bpy.data.objects.new('pic_'+name,me); k='tx'+name; m=bpy.data.materials.get(k)
    if not m:
        m=bpy.data.materials.new(k); m.use_nodes=True; T=m.node_tree; N=T.nodes; N.clear(); t=N.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(os.path.join(HERE,'tex',name+'.png'),check_existing=True); E=N.new('ShaderNodeEmission'); E.inputs[1].default_value=e; O=N.new('ShaderNodeOutputMaterial'); T.links.new(t.outputs[0],E.inputs[0]); T.links.new(E.outputs[0],O.inputs[0])
    link(o,m,parent,smooth=False); o.location=loc; o.rotation_euler=rot; return o
def ph(parent=None,loc=(0,-.055,.06),rot=(R(-18),0,0),s=1,tx='lock'):
    P=empty(loc,parent); P.rotation_euler=rot; P.scale=(s,)*3; box((0,0,0),(.112,.012,.222),mat('phb','#101114',.25,metal=.4,coat=.5),P,r=.010); pic(tx,.102,.208,P,(0,-.0072,0)); return P
def sitn(loc,rot): n=nx(loc,rot); n.stand('#4C5670',sit=True); feet(n,-loc[2]); return n
# ---- 1. ascensor
def ele_b(jan=False):
    S=reset(); m=mat('stl','#AEB6C0',.30,metal=.75); box((0,0,-.05),(5,6,.1),mat('elf','#3A4152',.35,coat=.4),r=0); box((0,2.05,1.7),(3.4,.1,3.4),mat('elb','#8F2F2A',.45,coat=.4),r=0); [box((sd*1.62,0,1.7),(.1,6,3.4),mat('elb'),r=0) for sd in(-1,1)]
    for x in(-1.08,0,1.08): box((x,1.98,1.95),(.98,.03,1.5),mat('elp','#D9A05A',.35,coat=.5),r=.02); box((x,1.98,.62),(.98,.03,.9),mat('elp'),r=.02)
    tube([(-1.5,1.86,1.12),(0,1.86,1.12),(1.5,1.86,1.12)],.035,m); box((0,.5,3.32),(3.2,3.4,.08),mat('elc','#E9E4DA',.6),r=0); [box((x,.7,3.27),(.7,.7,.02),mat('ell','#FFFFFF',.5,emit=1.1),r=0) for x in(-.75,.75)]
    I=empty((0,.42,2.95)); box((0,0,0),(.74,.10,.30),mat('ind','#030304',1),I,r=.03); bpy.data.materials['ind'].node_tree.nodes['Principled BSDF'].inputs['Specular IOR Level'].default_value=0; text('13',.23,mat('dgt','#EE0000',.9,emit=1.0),(.12,-.055,0),parent=I,font=FT,ext=.001); t_=cyl((-.17,-.056,0),.085,.085,.006,mat('dgt'),I,rot=(R(90),0,0),bev=0,n=3); [cyl((sd*.25,0,.22),.012,.012,.24,m,I,bev=0) for sd in(-1,1)]
    P=((-.86,.62,'#1FA39A','#23201F','#B97A50','a','flat',{}),(.88,.62,'#F2B632','#7A4A22','#E8B48E','c','flat',{}),(-.60,1.46,'#D96F8A','#B9B4B0','#EDBE9B','b','flat',{'bun':True}),(.64,1.46,'#3D7BE0','#4A2C1C','#F0C3A0','d','flat',{'bun':True}))
    S['f']=[]
    for x,y,t,h,s,g,mo,k in P:
        d=folk((x,y,0),-4*x,t,h,s,g,mo,**k); S['f'].append(d); rest(d)
        if jan: ph(d.hand[-1 if x>0 else 1],(0,-.06,.09),(R(-10),0,0),1.35,'bud')
    n=S['n']=nx((0,-.12,0)); S['ph']=ph(n.hand[-1],s=1.15); world('#E8EEF6',.45); area((-1.3,-2.6,2.9),(0,0,1.3),95,1.2,'#FFF6EA'); area((1.3,-2.0,2.0),(0,0,1.2),40,1.1,'#FFD9B0'); area((0,.5,3.15),(0,1.0,1.0),60,1.8,'#FFFFFF'); area((1.1,.7,2.9),(0,0,1.5),35,.6,'#BFE0FF'); S['cam']=camera(43,3.2); return S
def elA(S,t):
    k=ease(t/2.7); aim(S['cam'],(.05-.08*k,-3.95+.55*k,1.64),(0,0,1.54),(0,-.35,1.5)); n=S['n']; br=sn(t*2.6); bz=max(math.exp(-6*(t-q)) if t>q else 0 for q in(.3,.95,1.6,2.2))
    for i,d in enumerate(S['f']): rest(d,t,i); d.head(yaw=4*sn(t*.7+i*2),pitch=-9+3*sn(t*.9+i),roll=2*sn(t+i))
    y=28*(seg(t,.55,.8)-seg(t,1.35,1.6)); n.reach(1,(.25,-.16,.93+.006*br),bend=(.13,.05,-.07)); n.reach(-1,(-.20+.004*sn(t*90)*bz,-.40,1.10+.006*br),bend=(.13,.05,-.12),rot=(R(6),0,R(6))); n.head(yaw=-6+y,pitch=7,roll=-5+2*br); n.eyes_mix('line','happy',max(1-seg(t,.35,.5),seg(t,1.7,1.9)),shift=(y*.18,3),blink=blink(t,1.05))
def elB(S,t):
    elA(S,2.6+t); k=ease(t/.9); aim(S['cam'],(.22,-2.25+.18*k,1.66),(.04,.3,1.60),(0,-.4,1.55)); n=S['n']; f=seg(t,0,.2); n.reach(1,(lerp(.16,.045,f),-.335,lerp(1.2,1.40,f)),bend=(.20,.02,-.12),rot=(R(-8),R(-4),0)); n.head(yaw=2,pitch=4,roll=-8+3*k); n.eyes_mix('happy','closed',seg(t,.50,.58)-seg(t,.74,.82),shift=(0,4))
# ---- 2. lunes: pasta de dientes
def bat_b():
    S=reset(); box((0,1.6,2.3),(6,.1,4.8),mat('btw','#F2C230',.35,coat=.4),r=0); [box((0,1.545,.12+.30*i),(6,.004,.010),mat('grt2','#FFF3C4',.7),r=0) for i in range(16)]; [box((-3+.30*i,1.545,2.3),(.010,.004,4.8),mat('grt2'),r=0) for i in range(21)]; box((0,0,-.05),(8,8,.1),mat('btf','#F4F1EA'),r=0)
    window(-.95,1.53,2.35,.8,1.0,'#BFE6FF',1.1,sun='#FFD23F',frame='#FFFFFF'); tube([(.62,1.42,2.35),(1.0,1.42,2.35),(1.4,1.42,2.35)],.022,mat('twr0','#C9CDD2',.3,metal=.7)); box((.98,1.41,2.02),(.50,.07,.72),mat('twl','#1556D6',.95,sheen=.6),r=.034); [box((.98,1.372,1.76+.05*q),(.50,.004,.022),mat('tws','#FFFFFF',.9),r=0) for q in(0,1)]
    box((0,-.52,.80),(2.6,.66,.08),mat('ctp','#FFFFFF',.2,coat=.7),r=.02); box((0,-.50,.40),(2.5,.58,.76),mat('cbn','#1F6B66',.5,coat=.3),r=.02); [box((x,-.80,.42),(.72,.02,.56),mat('cbn2','#2A8A82',.5,coat=.3),r=.02) for x in(-.8,0,.8)]
    cyl((.60,-.46,.92),.055,.045,.15,mat('cupb','#EE0000',.3,coat=.5)); tube([(.60,-.46,.95),(.64,-.45,1.10),(.665,-.45,1.17)],.009,mat('tb1','#FFFFFF',.4)); ball((-.66,-.44,.89),(.075,.05,.055),mat('soap','#F7A6C4',.4,coat=.5))
    # cepillo acostado
    B=S['br']=empty((.02,-.66,.853)); tube([(.36,0,.006),(.16,0,.006),(.0,0,.006)],.013,mat('brh','#1556D6',.3,coat=.6),B); box((-.035,0,.006),(.11,.034,.016),mat('brh'),B,r=.006); box((-.035,0,.030),(.095,.028,.036),mat('brs','#FFFFFF',.7),B,r=.004); S['drop']=ball((-.04,0,.055),(.036,.018,.018),mat('pst','#5FD6E8',.25,coat=.8),B)
    n=S['n']=nx((0,.10,0)); T=S['tb']=empty((0,-.46,1.30)); T.scale=(1.55,)*3; W=mat('tubw','#FFFFFF',.35,coat=.6)
    def f(b):
        V=[]
        for k in range(9):
            q=k/8; z=lerp(.092,-.030,q); w=lerp(.058,.036,q**1.6); h=lerp(.007,.032,q**.8); V.append([b.verts.new((w*cs(a),h*sn(a),z)) for a in [i*math.pi/14 for i in range(28)]])
        for A,B_ in zip(V,V[1:]): [b.faces.new((A[i],A[(i+1)%28],B_[(i+1)%28],B_[i])) for i in range(28)]
        b.faces.new(V[-1]); bmesh.ops.recalc_face_normals(b,faces=b.faces)
    o=_bm(f,'tubo'); link(o,W,T); box((0,-.0185,.066),(.092,.006,.012),mat('rd','#EE0000',.5),T,r=.002,rot=(R(-9),0,0)); text('MINT',.038,mat('mnt','#1556D6',.5),(0,-.029,.030),(R(84),0,0),parent=T,font=FT,ext=.001); cyl((0,0,-.047),.022,.026,.036,mat('rd'),T,bev=.003)
    cyl((0,-.012,.106),.021,.021,.122,W,T,rot=(0,R(90),0),bev=.004)
    for sd in(-1,1): tube([(sd*.0615,-.012+(.018-.0016*k)*cs(k*.7),.106+(.018-.0016*k)*sn(k*.7)) for k in range(11)],.0016,mat('spr','#9AA3AF',.5),T)
    S['bl']=ball((0,0,-.070),(.010,.010,.012),mat('pst'),T)
    S['ph']=ph(None,(-.36,-.62,1.01),(R(-12),0,R(8)),1.45); box((-.36,-.57,.90),(.12,.10,.10),mat('std','#23252C',.5),r=.02)
    warm(1.0); area((0,.7,3.4),(0,1.5,1.6),60,1.6,'#F4FFFF'); S['cam']=camera(43,2.8); return S
def _sq(S,t,g=1):
    n=S['n']; w=g*sn(t*44); u=g*(.5+.5*sn(t*7)); T=S['tb']; T.location=(.004*w-.02,-.60,1.17-.012*u); T.rotation_euler=(R(4),R(3*w),0); n.reach(1,(.105+.004*w,-.53,1.24-.012*u),bend=(.22,.02,-.10),rot=(0,R(-20),0)); n.reach(-1,(-.145+.004*w,-.53,1.24-.012*u),bend=(.22,.02,-.10),rot=(0,R(20),0)); n.body.location=(.004*w,0,.012*u); return u
def tpA(S,t):
    k=ease(t/2.9); aim(S['cam'],(.04,-4.0+.55*k,1.72),(0,-.1,1.42),(0,-.35,1.45)); n=S['n']; u=_sq(S,t); n.head(yaw=3*sn(t*3),pitch=15+3*u,roll=6*sn(t*3.6)); n.eyes_mix('flat','closed',.5+.5*sn(t*7),shift=(0,-2)); S['drop'].scale=(.001,)*3; S['bl'].scale=(.010,.010,.012+.010*seg(t,1,2.8)); q=math.exp(-3*(t-2.75)) if t>2.75 else 0; S['ph'].location=(-.36+.006*sn(t*95)*q,-.62,1.01)
def tpB(S,t):
    k=ease(t/1.7); _sq(S,1,0); aim(S['cam'],(-.42+.05*k,-2.25+.16*k,1.46),(-.17,-.3,1.32),(-.30,-.55,1.2)); n=S['n']; q=math.exp(-3*t); S['ph'].location=(-.36+.006*sn(t*95)*q,-.62,1.01); S['drop'].scale=(.001,)*3; n.head(yaw=-24*seg(t,0,.2),pitch=14,roll=-5); n.eyes_mix('flat','happy',seg(t,.2,.4),shift=(-4,0))
def tpC(S,t):
    k=ease(t/1.5); aim(S['cam'],(.05,-2.55+.2*k,1.50),(0,-.3,1.30),(0,-.5,1.3)); u=_sq(S,t+.3,1-seg(t,.85,.95)); n=S['n']; f=seg(t,.55,.72); T=S['tb'].location; S['bl'].scale=(.010,.010,.018) if f<=0 else (.001,)*3; S['drop'].scale=(.036,.018,.018) if f>=1 else (.018,)*3; S['drop'].location=(-.04,0,lerp(.20,.055,f)) if f>0 else (0,0,-1); n.head(yaw=0,pitch=15-9*seg(t,.85,1.05),roll=6*sn(t*3.6)*(1-f)-6*f); n.eyes_mix('flat','happy',seg(t,.75,.9),shift=(0,-2+5*f))
# ---- 3. martes: el sillon
def sfa_b(night_=False):
    S=reset(); box((0,2.4,2.3),(8,.1,4.8),mat('cw7','#1556D6' if not night_ else '#2B2F55',.9),r=0); box((0,0,-.05),(9,9,.1),mat('df','#7A5236',.5),r=0); cyl((0,-.3,.008),1.5,1.5,.02,mat('rug','#F2C230' if not night_ else '#8C4A5A',.95,sheen=.5),bev=0,n=64); window(.95 if not night_ else -.92,2.33,2.25,1.0,1.2,'#BFE6FF' if not night_ else '#0F1A3E',1.0,sun='#FFD23F' if not night_ else None,stars=18 if night_ else 0,city='#0A1130' if night_ else None,frame='#FFFFFF')
    if not night_: [box((x,2.32,z),(w,.04,h),mat('fr%d'%i,c,.6),r=.02) for i,(x,z,w,h,c) in enumerate(((-.95,2.35,.55,.7,'#FFFFFF'),(-.95,2.35,.44,.58,'#EE0000')))]; box((-.95,2.29,2.35),(.44,.02,.58),mat('frr','#EE0000',.6),r=0); ball((-.95,2.275,2.35),(.15,.01,.15),mat('dot','#FFD23F',.7)); plant(-1.45,1.5,1.1,'#EE0000')
    s=mat('sofa','#F35600' if not night_ else '#2F6E66',.9,sheen=.6); box((0,.42,.36),(2.3,.95,.36),s,r=.10); box((0,.82,.74),(2.3,.28,.76),s,r=.13); [box((sd*1.10,.36,.50),(.26,.95,.52),s,r=.12) for sd in(-1,1)]; S['n']=sitn((0,.24,-.20),0); S['cam']=camera(43,2.6); return S
def sfA_b():
    S=sfa_b(); L,H,sc=laptop((0,-.24,.625),R(180),110,1.0); S['L']=L; tb=mat('tw','#FFFFFF',.35,coat=.5); box((0,-.98,.52),(1.7,.60,.06),tb,r=.02); [cyl((x,-1.0,.25),.03,.03,.50,tb) for x in(-.75,.75)]; box((0,-.98,.10),(1.4,.40,.04),tb,r=.01); S['ph']=ph(None,(.42,-1.02,.68),(R(-14),0,R(-12)),1.35); box((.42,-.97,.58),(.10,.08,.08),mat('std','#23252C',.5),r=.02); cyl((-.42,-1.0,.615),.055,.065,.14,mat('mug','#EE0000',.35,coat=.5)); cyl((0,.0128,.137),.022,.022,.002,mat('lg','#E9EAEE',.3,emit=.35),H,rot=(R(90),0,0),bev=0); warm(1.0); area((0,1.0,3.4),(0,2.3,1.9),60,1.4,'#FFF2DC'); area((.0,-.10,.85),(0,.1,1.3),2.5,.3,'#FFFFFF'); return S
def sfA(S,t):
    k=ease(t/1.4); aim(S['cam'],(-.30+.1*k,-3.55+.3*k,1.72),(0,.1,1.10),(0,-.1,1.2)); n=S['n']; q=lambda f,p:max(0,sn(t*f+p)); [n.reach(sd,(sd*.10,-.42,.86+.020*q(17,1.2*sd)),bend=(.17,.06,-.10),rot=(R(75),0,R(-10*sd))) for sd in(-1,1)]; n.head(yaw=3*sn(t*2),pitch=13+1.5*sn(t*5),roll=-4); n.eyes_mix('line','happy',seg(t,.7,.9),shift=(0,1),blink=blink(t,.4))
def sfB(S,t):
    k=ease(t/1.2); aim(S['cam'],(.0,-3.25+.2*k,1.66),(0,.1,1.16),(0,.0,1.25)); n=S['n']; u=back(t/.35); [n.reach(sd,(sd*lerp(.25,.27,u),lerp(-.30,.16,u),lerp(.95,1.50,u)),bend=(.24,.02,.02)) for sd in(-1,1)]; n.head(yaw=0,pitch=-4*u,roll=6*u); n.eyes_mix('line','happy',seg(t,.05,.25),shift=(0,4)); n.body.rotation_euler=(R(-5*u),0,0)
def scr_b():
    S=dkS_b(); recol('dk1','#1556D6'); return S
# ---- 4. miercoles: Cancun
def can_b():
    S=reset(); box((0,2.4,2.3),(8,.1,4.8),mat('ofw','#E9EDF2',.9),r=0); box((0,0,-.05),(9,9,.1),mat('off','#4B5B73',.7),r=0); window(-.85,2.33,2.25,1.1,1.1,'#CFE3F2',1.0,city='#8FA6BC',frame='#FFFFFF'); box((.85,2.33,2.25),(.95,.05,.72),mat('wbf','#C9CDD2',.4,metal=.5),r=.02); box((.85,2.30,2.25),(.88,.03,.65),mat('wbd','#FFFFFF',.3,coat=.4),r=0); [box((.85+.26*(i-1),2.275,2.08+.05*i),(.13,.01,.18+.10*i),mat('bar%d'%i,c,.6),r=0) for i,c in enumerate(('#EE0000','#F2B632','#1FA39A'))]
    for sd in(-1,1): box((sd*1.25,1.5,.62),(1.0,.06,1.24),mat('cub','#6F86A8',.9),r=.02)
    c=S['c']=folk((.42,.14,0),-14,'#1FA39A','#C46A2A','#E8735A','cow','open'); [ball((.20*sn(a)*cs(e),-.02-.165*cs(a)*cs(e),1.02+.27*sn(e)),(.034,.02,.034),mat('hw%d'%(i%2),('#FFD23F','#FF7FB0')[i%2],.8),c.body) for i,(a,e) in enumerate(((-.5,.55),(.5,.6),(0,.25),(-.95,.15),(.95,.1),(.35,-.1),(-.4,-.12)))]
    H=empty((0,.01,.44),c.headp); H.rotation_euler=(R(-10),0,R(0)); st=mat('strw','#EBC36B',.9,sheen=.3); cyl((0,0,0),.46,.44,.022,st,H,n=56); ball((0,0,.03),(.215,.215,.17),st,H); cyl((0,0,.045),.222,.216,.05,mat('rdb','#EE0000',.7),H,n=56)
    for sd in(-1,1): ball(c.surf(sd*21,3,1.03),(.068,.022,.050),mat('shade','#0B0C10',.12,coat=.9),c.headp,rot=(0,0,R(sd*21)))
    tube([c.surf(a,6,1.05) for a in(-12,0,12)],.008,mat('shade'),c.headp); ball(c.surf(0,-10,1.0),(.03,.02,.02),mat('zinc','#FFFFFF',.8),c.headp)
    # flotador
    F=S['fl']=empty((0,0,.80),c.body); p=mat('fla','#FF6FA5',.25,coat=.7); tube([(.36*cs(R(a)),.31*sn(R(a)),0) for a in range(0,391,20)],.105,p,F); tube([(-.30,-.26,.03),(-.33,-.33,.20),(-.31,-.33,.34),(-.29,-.38,.40)],.045,p,F); ball((-.285,-.40,.41),(.062,.070,.058),p,F); ball((-.28,-.475,.385),(.026,.045,.022),mat('bk1','#15161A',.3),F); [ball((-.285+sd*.05,-.425,.43),.011,mat('eye','#15151A',.2),F) for sd in(-1,1)]
    G=S['tg']=empty((.10,-.43,-.05),F); G.scale=(1.35,)*3; tube([(0,.02,.05),(0,0,0),(0,0,-.03)],.004,mat('blk2','#15161A',.6),G); box((0,0,-.13),(.36,.008,.20),mat('stk','#FFD23F',.5,emit=.15),G,r=.006); text('PAID OFF',.064,mat('blk2'),(0,-.006,-.085),parent=G,font=FT,ext=.0004); text('IN AUGUST',.070,mat('rdt','#E00000',.8),(0,-.006,-.175),parent=G,font=FT,ext=.0004)
    S['cp']=ph(c.hand[-1],(0,-.06,.12),(0,0,0),1.7,'beach'); n=S['n']=nx((-.56,-.10,0),18); S['ph']=ph(n.hand[1],s=1.15); warm(1.05); area((0,1.0,3.5),(0,2.2,1.5),60,1.6,'#FFF6E8'); S['cam']=camera(42,2.8); return S
def cnA(S,t):
    k=ease(t/4.0); aim(S['cam'],(0,-4.15+.5*k,1.66),(0,0,1.44),(.2,0,1.45)); c,n=S['c'],S['n']; u=back(seg(t,.35,.70)); wv=sn(t*3.2)
    c.reach(-1,(lerp(-.44,-.42,u)+.02*wv*u,lerp(-.40,-.34,u),lerp(1.30,1.40,u)+.02*sn(t*6)),bend=(.18,.04,-.08)); c.reach(1,(.42,-.16,1.30+.08*sn(t*5)),bend=(.16,.03,-.06)); c.head(yaw=-12+6*sn(t*2.1),pitch=-3+4*sn(t*8),roll=5*sn(t*2.6)); mv(c,t); c.body.location=(0,0,.025*abs(sn(t*6))); c.body.rotation_euler=(0,0,R(5*sn(t*3))); S['tg'].rotation_euler=(0,.16*sn(t*4.2),0)
    n.reach(-1,(-.25,-.16,.93),bend=(.13,.05,-.07)); n.reach(1,(.18,-.38,1.02),bend=(.13,.05,-.12),rot=(R(6),0,R(-12))); n.head(yaw=26,pitch=2,roll=2*sn(t*2)); n.eyes_mix('flat','flat',0,shift=(6,2),blink=blink(t,1.0,2.4,3.5))
def cnB(S,t):
    cnA(S,4+t); k=ease(t/2.5); aim(S['cam'],(-.30,-2.95+.25*k,1.62),(-.32,0,1.46),(-.55,-.2,1.5)); n=S['n']; n.root.rotation_euler=(0,0,R(8)); nod=seg(t,.12,.25)*(1-seg(t,.95,1.1)); z=seg(t,1.35,1.6); n.reach(1,(lerp(.18,.12,z),-.42,lerp(1.02,1.18,z)),bend=(.15,.05,-.12),rot=(R(6),0,R(-6))); n.head(yaw=lerp(24,-3,seg(t,1.15,1.4)),pitch=3+10*max(0,sn((t-.15)*12))*nod,roll=-7*z); n.eyes_mix('flat','happy',seg(t,1.4,1.6),shift=(lerp(5,0,z),3)); c=S['c']; c.mouth.scale=(.03,.02,.012); c.head(yaw=-20,pitch=4,roll=6)
# ---- 5. jueves: dormido en el sillon
def slp_b():
    S=sfa_b(True); n=S['n']; b=mat('blkt','#EE0000',.95,sheen=.6); S['bk']=box((0,-.08,.72),(1.0,.86,.15),b,r=.07,segs=8); box((0,-.50,.45),(1.0,.14,.62),b,r=.065,segs=8); [box((x,-.574,.45),(.05,.006,.60),mat('bkw','#FFFFFF',.95),r=0) for x in(-.30,0,.30)]; box((0,-1.05,.40),(1.5,.55,.06),mat('tw','#A9724A',.5,coat=.3),r=.02); [cyl((sd*.62,-1.05,.19),.03,.03,.38,mat('tw')) for sd in(-1,1)]
    S['ph']=ph(None,(.36,-1.06,.60),(R(-14),0,R(-10)),1.55,'lockn'); box((.36,-1.0,.47),(.12,.10,.09),mat('std','#23252C',.5),r=.02); cyl((-.30,-1.02,.50),.16,.11,.14,mat('bwl','#FFD23F',.4,coat=.4)).rotation_euler=(R(180),0,0); random.seed(4); [ball((-.30+.12*random.uniform(-1,1),-1.02+.12*random.uniform(-1,1),.575+.03*random.random()),.028,mat('pop','#FFF6DC',.8),seg_=10) for _ in range(26)]
    S['z']=[text('Z',.13+.05*i,mat('zz','#FFFFFF',.6,emit=.9),(0,0,0),font=FT,ext=.004) for i in range(3)]; lamp(1.42,1.5,.75,12); box((1.42,1.5,.37),(.40,.40,.74),mat('ns','#A86C3E',.5,coat=.2),r=.03)
    world('#3A56A0',.36); area((-2.0,-2.2,2.6),(0,0,1.0),55,1.4,'#8FB0FF'); S['tv']=area((.3,-3.0,1.3),(0,.2,1.0),26,1.2,'#9DB8FF'); area((1.9,.4,2.0),(0,.2,1.1),36,.8,'#FFB463'); area((-1.4,1.3,2.8),(0,.2,1.4),45,.6,'#7DA6FF'); S['pl']=area((.36,-1.2,.62),(.1,0,1.0),.3,.12,'#FFFFFF'); return S
def slpA(S,t):
    k=ease(t/1.5); aim(S['cam'],(.0,-3.75+.25*k,1.55),(0,0,1.08),(0,.0,1.2)); n=S['n']; br=sn(t*1.9); n.eyes_mix('closed'); n.head(yaw=8,pitch=9+1.5*br,roll=20+1.5*br); [n.reach(sd,(sd*.16,-.36,.96+.008*br),bend=(.16,.05,-.12)) for sd in(-1,1)]; S['bk'].scale=(1,1,1+.05*br); S['tv'].data.energy=26+9*sn(t*9)*sn(t*5.3)
    for i,o in enumerate(S['z']): u=(t*.45+i/3)%1; o.location=(.40+.32*u,.05,1.62+.62*u); q=min(1,u/.15)*(1-seg(u,.8,1)); o.scale=(max(.001,q),)*3
def slpB(S,t):
    slpA(S,1.4+t); k=ease(t/1.9); aim(S['cam'],(.10,-3.45+.2*k,1.42),(.06,-.2,.98),(.2,-.7,.9)); q=max([math.exp(-5*(t-b)) for b in(.72,1.08,1.44) if t>b] or [0]); S['ph'].location=(.36+.008*sn(t*90)*q,-1.06,.60+.010*q); S['pl'].data.energy=.3+1.5*q
# ---- 6. viernes: el prestamo de la hermana
def flag(P,loc,w=.95,h=.56):
    F=empty(loc,P); [box((w/2,0,h*(i+.5)/7-h),(w,.012,h/7*.995),mat('fgr' if i%2==0 else 'fgw','#D80A1E' if i%2==0 else '#FFFFFF',.8,emit=.06),F,r=0) for i in range(7)]; box((w*.21,-.004,-h*2/7),(w*.42,.014,h*4/7),mat('fgb','#12307E',.8),F,r=0); [ball((w*(.05+.08*i),-.012,-h*(.09+.128*j)),(.013,.004,.013),mat('fgw'),F,seg_=8) for i in range(5) for j in range(4)]; return F
def sis_b():
    S=reset(); box((0,2.4,2.3),(8,.1,4.8),mat('siw','#1FA39A',.9),r=0); box((0,0,-.05),(9,9,.1),mat('sif','#C98B4E',.4,coat=.3),r=0); cyl((0,.1,.008),1.35,1.35,.02,mat('rug','#FFFFFF',.95,sheen=.5),bev=0,n=64); box((-.95,2.33,2.30),(.80,.05,.62),mat('gfr','#D9A441',.3,metal=.7),r=.02); box((-.95,2.30,2.30),(.70,.03,.52),mat('dpl','#FFFDF6',.7),r=0); text('DIPLOMA',.13,mat('blk2','#15161A',.6),(-.95,2.28,2.40),font=FT,ext=.001); [box((-.95,2.28,2.24-.07*i),(.46-.12*i,.004,.016),mat('ink','#8A8F96'),r=0) for i in range(2)]; ball((-.72,2.27,2.12),(.05,.01,.05),mat('rd','#EE0000',.5)); plant(-1.35,1.4,1.0,'#F2B632')
    cyl((1.02,.75,.05),.17,.17,.08,mat('gfr')); cyl((1.02,.75,1.35),.018,.018,2.6,mat('gfr'),bev=0); ball((1.02,.75,2.68),.045,mat('gfr')); S['fg']=flag(None,(1.02,.75,2.60)); S['fg'].scale=(-1,1,1)
    d=S['d']=folk((.34,.16,0),-10,'#F2B632','#5A2E1C','#EDBE9B','sis','smile',bun=True); L=S['l']=empty((0,-.05,.08),d.hand[-1]); L.scale=(1.62,)*3; box((0,0,.04),(.27,.005,.32),mat('pap','#FFFFFF',.8,emit=.12),L,r=0); text('STUDENT LOAN',.053,mat('blk2'),(0,-.005,.155),parent=L,font=FT,ext=.0004); text('$0',.165,mat('grt','#00893F',.7),(0,-.006,.045),parent=L,font=FT,ext=.0004); [box((0,-.004,-.055-.03*i),(.18,.002,.010),mat('ink'),L,r=0) for i in range(2)]
    n=S['n']=nx((-.56,-.06,0),14); S['ph']=ph(n.hand[1],s=1.15); warm(1.05); area((0,1.0,3.5),(0,2.2,1.5),60,1.6,'#FFF6E8'); S['cam']=camera(42,2.8); return S
def siA(S,t):
    k=ease(t/2.2); aim(S['cam'],(0,-4.25+.45*k,1.70),(0,.1,1.52),(.2,0,1.45)); d,n=S['d'],S['n']; j=abs(sn(t*8)); d.body.location=(0,0,.06*j); d.reach(-1,(-.18,-.44,.93+.01*sn(t*9)),bend=(.15,.06,-.12)); d.reach(1,(.34,-.14,1.52+.05*sn(t*9)),bend=(.18,.02,-.08)); d.head(yaw=-8+5*sn(t*3),pitch=3,roll=6*sn(t*4)); n.reach(-1,(-.25,-.16,.93),bend=(.13,.05,-.07)); n.reach(1,(.16,-.38,1.02),bend=(.13,.05,-.12),rot=(R(6),0,R(-10))); n.head(yaw=22,pitch=2,roll=-5+2*sn(t*2)); n.eyes_mix('line','happy',seg(t,.3,.5),shift=(5,3))
def siB(S,t):
    siA(S,0); k=ease(t/1.4); aim(S['cam'],(.0,-4.15+.25*k,1.72),(.0,.1,1.56),(.2,0,1.45)); d,n=S['d'],S['n']; u=back(seg(t,.02,.25)); d.body.location=(0,0,0); d.root.rotation_euler=(0,0,R(16)); d.head(yaw=lerp(0,14,u),pitch=-7*u,roll=0); d.reach(1,(lerp(.26,.215,u),lerp(-.2,-.17,u),lerp(1.05,1.635,u)),bend=(.26,.02,-.04),rot=(0,R(-40),0)); d.reach(-1,(-.22,-.40,.96),bend=(.15,.06,-.10)); S['fg'].rotation_euler=(0,0,.05*sn(t*5)); z=seg(t,.35,.6); n.head(yaw=lerp(22,-24,z),pitch=lerp(2,-6,z),roll=-5); n.eyes_mix('happy','line',z,shift=(lerp(4,-5,z),3)); n.reach(1,(.18,-.32,.98),bend=(.13,.05,-.10),rot=(R(6),0,R(-10)))
# ---- 7. sabado: el cuñado
def bro_b():
    S=reset(); box((0,2.0,2.3),(8,.1,4.8),mat('bow','#4B2E83',.9),r=0); box((0,0,-.05),(9,9,.1),mat('bof','#7A5236',.45,coat=.2),r=0); cyl((0,0,.008),1.4,1.4,.02,mat('rug','#F2B632',.95,sheen=.5),bev=0,n=64); box((0,1.92,2.42),(1.98,.06,1.14),mat('tvb','#0B0C0F',.3,coat=.5),r=.02); S['s1']=pic('slide',1.90,1.07,None,(0,1.885,2.42)); S['s2']=pic('flix',1.90,1.07,None,(0,1.885,2.42)); box((0,1.75,.30),(2.2,.40,.50),mat('mbl','#C98B4E',.5,coat=.3),r=.03); plant(-1.5,1.5,.9,'#EE0000')
    b=S['b']=Doll((.42,.35,0),R(-10),False,skin='#E8B48E',top='#1556D6',hair='#3A241A',tag='bro',mouth='open',cap='#EE0000'); b.stand('#33405C'); tube([(.13*sn(a),-.10-.105*cs(a),1.20-.16*max(0,cs(a))) for a in [i*.35-1.75 for i in range(11)]],.012,mat('gch','#F2B632',.2,metal=1),b.body); cyl((0,-.212,1.02),.045,.045,.014,mat('gch'),b.body,rot=(R(90),0,0)); text('$',.07,mat('blk2','#15161A',.6),(0,-.221,1.02),parent=b.body,font=FT,ext=.001); S['rm']=box((0,-.05,.05),(.045,.03,.17),mat('rmt','#17181B',.4),b.hand[-1],r=.01); n=S['n']=nx((-.50,-.02,0),16); S['ph']=ph(n.hand[1],s=1.15); warm(1.0); area((0,.7,3.5),(0,1.8,1.5),45,1.6,'#FFF6E8'); S['cam']=camera(42,4); return S
def brA(S,t):
    _h(S['s2']); _h(S['rm']); _h(S['s1'],False); k=ease(t/3); aim(S['cam'],(0,-4.35+.45*k,1.78),(0,.4,1.66),(.2,.4,1.5)); b,n=S['b'],S['n']; b.reach(1,(.40,-.10,1.62+.08*sn(t*5)),bend=(.18,.03,-.06)); b.reach(-1,(-.34,-.30,1.22+.09*sn(t*5+1.4)),bend=(.16,.03,-.10)); b.head(yaw=-12+8*sn(t*2.1),pitch=-3+4*sn(t*8),roll=5*sn(t*2.7)); mv(b,t,.04); b.body.location=(0,0,.02*abs(sn(t*6))); n.reach(-1,(-.25,-.16,.93),bend=(.13,.05,-.07)); n.reach(1,(.18,-.36,1.00),bend=(.13,.05,-.12),rot=(R(6),0,R(-12))); n.head(yaw=22,pitch=2,roll=2*sn(t*2)); n.eyes_mix('flat','flat',0,shift=(5,2),blink=blink(t,.7,2.0))
def brB(S,t):
    brA(S,3+t); _h(S['s2'],False); _h(S['s1']); _h(S['rm'],False); k=ease(t/1.7); aim(S['cam'],(0,-3.95+.25*k,1.82),(0,.6,1.74),(0,1.0,1.7)); b,n=S['b'],S['n']; b.root.rotation_euler=(0,0,R(-28)); b.reach(-1,(-.26,-.42,1.26+.01*sn(t*9)),bend=(.15,.04,-.10)); b.reach(1,(.26,-.18,.95),bend=(.13,.05,-.07)); b.mouth.scale=(.05,.02,.018); b.head(yaw=8,pitch=-3,roll=5*sn(t*3)); b.body.location=(0,0,0); z=seg(t,.75,1.0); n.head(yaw=lerp(26,-8,z),pitch=lerp(-3,4,z),roll=-6*z); n.eyes_mix('flat','flat',0,shift=(lerp(5,0,z),2),blink=blink(t,1.35))
# ---- 8. domingo: la renuncia
def brk_b():
    S=reset(); box((0,2.2,2.3),(8,.1,4.8),mat('ktw','#F7A6B8',.9),r=0); box((0,0,-.05),(9,9,.1),mat('ktf','#E9E4DA',.4,coat=.3),r=0); window(-.72,2.13,2.18,1.15,1.25,'#BFE6FF',1.15,sun='#FFD23F',frame='#FFFFFF'); box((.95,2.05,2.35),(1.0,.28,.06),mat('shf','#FFFFFF',.5),r=.01); [cyl((.62+.20*i,2.03,2.47),.065,.055,.16,mat('mg%d'%i,('#EE0000','#1556D6','#F2B632','#1FA39A')[i],.4,coat=.4)) for i in range(4)]; plant(1.35,1.4,1.0,'#1556D6')
    box((0,-.45,.735),(2.1,.95,.06),mat('tw','#C98B4E',.5,coat=.3),r=.02); box((0,-.84,.66),(1.9,.05,.12),mat('tw'),r=.01); [box((x,y,.36),(.09,.09,.72),mat('tw'),r=.015) for x in(-.72,.72) for y in(-.82,-.10)]; cyl((-.52,-.50,.775),.20,.20,.018,mat('pl','#FFFFFF',.25,coat=.5),bev=.004); [cyl((-.52+.006*i,-.50,.80+.032*i),.145,.145,.030,mat('pnk','#D9944A',.7),bev=.010) for i in range(4)]; box((-.51,-.51,.935),(.05,.05,.022),mat('btr','#FFE57A',.4,coat=.5),r=.006); tube([(-.60,-.60,.91),(-.60,-.645,.87),(-.60,-.65,.80)],.014,mat('syr','#7A3A12',.15,coat=.9)); cyl((.66,-.42,.83),.052,.060,.14,mat('mug','#EE0000',.35,coat=.5)); cyl((.66,-.42,.897),.05,.05,.004,mat('cof','#3A2014',.15,coat=.8),bev=0); tube([(.715,-.42,.87),(.77,-.42,.86),(.77,-.42,.80),(.71,-.42,.79)],.012,mat('mug'))
    n=S['n']=nx((.02,.14,0)); S['pp']=box((.10,-.56,.768),(.40,.42,.004),mat('pap','#FFFFFF',.8,emit=.14),r=0,rot=(0,0,R(4))); text('2 WEEKS',.105,mat('rdt','#E00000',.8),(.10,-.47,.772),(0,0,R(4)),font=FT,ext=.0003); text('NOTICE',.105,mat('rdt'),(.105,-.575,.772),(0,0,R(4)),font=FT,ext=.0003); box((.11,-.68,.771),(.28,.008,.001),mat('ink','#8A8F96'),r=0,rot=(0,0,R(4))); G=S['pen']=empty((0,-.03,0),n.hand[1]); tube([(0,-.05,-.09),(0,0,0),(0,.04,.09)],.011,mat('pen','#1556D6',.3,coat=.6),G); S['ph']=ph(n.hand[-1],s=1.2); warm(1.05); area((0,1.0,3.5),(0,2.1,1.6),60,1.6,'#FFF6E8'); S['cam']=camera(43,2.8); return S
def nvA(S,t):
    k=ease(t/3.3); aim(S['cam'],(.05,-3.85+.5*k,1.78),(0,-.1,1.36),(0,-.2,1.4)); n=S['n']; b=sn(t*2.2); w=seg(t,2.6,2.9); n.reach(-1,(-.25,-.40,1.16+.006*b),bend=(.16,.05,-.10),rot=(R(6),0,R(8))); n.reach(1,(lerp(.27,.17,w)+.02*sn(t*14)*w,lerp(-.36,-.58,w),lerp(.98,.88,w)),bend=(.16,.05,-.10)); n.head(yaw=lerp(-10,6,w)+3*b*(1-w),pitch=lerp(6,13,w),roll=-5+2*b); n.eyes_mix('line','happy',seg(t,.35,.55),shift=(lerp(-2,2,w),2),blink=blink(t,.2))
def nvP_b():
    S=reset(); box((0,0,.70),(3,3,.06),mat('tw','#C98B4E',.5,coat=.3),r=0); P=empty((0,0,.735)); P.rotation_euler=(R(-90),0,R(3)); w=mat('pap','#FFFFFF',.8,emit=.12); box((0,.001,0),(.62,.004,.84),w,P,r=0); K=mat('blk2','#15161A',.6)
    text('MY TWO',.120,K,(0,-.004,.315),parent=P,font=FT,ext=.0005); text("WEEKS' NOTICE",.120,mat('rdt','#E00000',.8),(0,-.004,.185),parent=P,font=FT,ext=.0005); [box((-.04 if i==3 else 0,-.004,.085-.045*i),(.36 if i==3 else .48,.002,.014),mat('ink','#A9ADB5'),P,r=0) for i in range(4)]; box((-.02,-.004,-.31),(.46,.002,.006),K,P,r=0)
    pts=[(-.22,-.28),(-.19,-.16),(-.17,-.28),(-.13,-.15),(-.10,-.27),(-.05,-.21),(-.01,-.27),(.03,-.20),(.07,-.28),(.12,-.20),(.17,-.26),(.22,-.23)]; S['pts']=pts; S['sg']=tube([(x,-.008,z) for x,z in pts],.0065,mat('pni','#1556D6',.4),P); S['sg'].data.bevel_factor_mapping_end='SPLINE'
    G=S['g']=empty((0,0,0)); K2=mat('glove','#15161A',.38,coat=.35); tube([(0,0,0),(.10,-.012,.085),(.27,.015,.23)],.014,mat('pen','#1556D6',.3,coat=.6),G); ball((.165,-.080,.080),(.085,.072,.055),K2,G); [ball((.105+.030*i,-.022-.010*i,.092+.012*i),(.040,.022,.022),K2,G,rot=(0,0,R(35))) for i in range(3)]; ball((.085,-.040,.055),(.045,.022,.022),K2,G,rot=(0,0,R(20))); tube([(.20,-.115,.08),(.30,-.27,.10),(.50,-.58,.16)],.072,mat('sl','#17181C',.8),G)
    cyl((-.50,.30,.75),.19,.19,.018,mat('pl','#FFFFFF',.25,coat=.5),bev=.004); [cyl((-.50,.30,.775+.03*i),.135,.135,.028,mat('pnk','#D9944A',.7),bev=.010) for i in range(3)]; Q=ph(None,(.47,.28,.745),(R(-90),0,R(-12)),1.35)
    warm(.8); S['cam']=camera(44,5); return S
def nvP(S,t):
    k=ease(t/1.7); aim(S['cam'],(0,-.78+.03*k,2.05-.08*k),(0,-.02,.73)); u=max(.001,min(1,(t-.15)/1.0)); S['sg'].data.bevel_factor_end=u; p=S['pts']; f=u*(len(p)-1); i=min(len(p)-2,int(f)); f-=i; x=lerp(p[i][0],p[i+1][0],f); z=lerp(p[i][1],p[i+1][1],f); a=R(3); q=seg(t,1.2,1.45); S['g'].location=(x*cs(a)-z*sn(a)+.10*q,x*sn(a)+z*cs(a)-.06*q,.746+.10*q)
# ---- 9. enero: el mismo ascensor
def jan2_b(): return ele_b(True)
def jnA(S,t):
    k=ease(t/3.2); aim(S['cam'],(0,-4.05+.65*k,1.62),(0,0,1.50),(0,-.2,1.5)); n=S['n']; br=sn(t*2.4)
    for i,d in enumerate(S['f']):
        s=1 if d.root.location.x<0 else -1; d.reach(s,(s*-.02,-.38,1.05+.01*sn(t*3+i)),bend=(.20,.04,-.10)); d.reach(-s,(-s*.24,-.18,.93),bend=(.13,.05,-.07)); d.head(yaw=3*sn(t+i),pitch=10+2*sn(t*2+i),roll=2*sn(t*1.4+i))
    f=seg(t,1.75,2.0); n.reach(-1,(-.20,-.40,1.08+.006*br),bend=(.13,.05,-.12),rot=(R(6),0,R(6))); n.reach(1,(lerp(.25,.045,f),lerp(-.16,-.335,f),lerp(.93,1.40,f)),bend=(.18,.03,-.10)); n.head(yaw=16*(seg(t,.3,.5)-seg(t,.8,1.0))-16*(seg(t,.9,1.1)-seg(t,1.4,1.6)),pitch=4,roll=-6*f); n.eyes_mix('line','happy',seg(t,1.7,1.9),shift=(0,3),blink=blink(t,.7))
B2={'elA':(ele_b,elA),'elB':(ele_b,elB),'tpA':(bat_b,tpA),'tpB':(bat_b,tpB),'tpC':(bat_b,tpC),'sfA':(sfA_b,sfA),'sfS':(scr_b,dscr),'sfB':(sfA_b,sfB),'cnA':(can_b,cnA),'cnB':(can_b,cnB),'slpA':(slp_b,slpA),'slpB':(slp_b,slpB),'siA':(sis_b,siA),'siB':(sis_b,siB),'brA':(bro_b,brA),'brB':(bro_b,brB),'nvA':(brk_b,nvA),'nvP':(nvP_b,nvP),'jnA':(jan2_b,jnA)}
B2={k:(_gl(b),p) for k,(b,p) in B2.items()}

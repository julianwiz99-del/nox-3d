"""Escenas del reel 'Your family has no idea / PLANNER' (30 dic)."""
from gym import *
from gym import FT
from nox3d import _bm
import random,math,bmesh

def bk(P,loc,rot=(0,0,0),s=1,c='#FF8A1F',txt=True):
    B=empty(loc,P); B.rotation_euler=rot; B.scale=(s,)*3; box((0,0,0),(.23,.030,.31),mat('pc'+c,c,.5,coat=.3),B,r=.012); box((.006,.0,0),(.222,.022,.296),mat('pg','#FFFDF6',.7),B,r=.004)
    for i in range(8): cyl((-.112,0,-.125+.036*i),.013,.013,.008,mat('chr','#DADDE2',.18,metal=1),B,bev=0,n=16)
    if txt: text('2027',.092,mat('wtx','#FFFFFF',.6,emit=.3),(.01,-.018,.045),parent=B,font=FT,ext=.001); text('PLANNER',.045,mat('blk2','#15161A',.6),(.01,-.018,-.035),parent=B,font=FT,ext=.001)
    return B
def nx(loc,rot=0):
    n=Doll(loc,R(rot),font=FT,tag='nox'); n.stand('#4C5670'); return n
def folk(loc,rot,top,hair,skin,tag,mouth='smile',**k):
    d=Doll(loc,R(rot),False,skin=skin,top=top,hair=hair,tag=tag,mouth=mouth,**k); d.stand('#33405C'); return d
def rest(d,t=0,p=0):
    for sd in(-1,1): d.reach(sd,(sd*.25,-.16,.93+.006*sn(t*2+p)),bend=(.13,.05,-.07))
def mv(d,t,k=.03):
    if d.mouth: d.mouth.scale=(.05,.02,.022+k*abs(sn(t*9)))
def warm(k=1):
    world('#FFE9D2',.40); area((-2.2,-2.1,2.9),(0,0,1.2),100*k,1.3,'#FFF0DA'); area((2.3,-1.7,2.1),(0,0,1.2),42*k,1.4,'#FFB57A'); area((1.5,1.3,2.9),(0,0,1.4),70*k,.7,'#FFB36B'); area((-1.5,1.3,2.9),(0,0,1.4),70*k,.7,'#FFD9A8')
def pendant(x,y,z,c='#E8743B'):
    tube([(x,y,z+.1),(x,y,4.5)],.008,mat('wire','#1B1B22',.7)); cyl((x,y,z),.24,.07,.20,mat('pd'+c,c,.5,coat=.3),bev=.005); ball((x,y,z-.08),.065,mat('blb','#FFE2B0',.5,emit=1.2))
# ---- 1. gancho: cena familiar
def din_b():
    S=reset(); box((0,3.6,2.3),(9,.1,5),mat('dwl','#1F6B66',.9),r=0); box((0,0,-.05),(10,10,.1),mat('dfl','#8A5230',.4,coat=.3),r=0); box((0,3.54,.09),(9,.04,.18),mat('pz','#F0E4D2',.5),r=.01); window(1.35,3.53,2.15,1.0,1.25,'#1B2B66',1.0,stars=18,city='#121B40')
    for x,z,w,h,c in((-1.45,2.45,.5,.6,'#F0B94A'),(-.85,2.62,.36,.36,'#E8743B')): box((x,3.52,z),(w,.04,h),mat('frm','#7A4B2A',.5,coat=.2),r=.02); box((x,3.495,z),(w-.09,.01,h-.09),mat('pic'+c,c,.8),r=0)
    cyl((0,2.0,.80),1.25,1.25,.06,mat('tw','#A9724A',.5,coat=.2),n=72); cyl((0,2.0,.40),.10,.16,.8,mat('tw')); ball((0,2.0,.93),(.28,.20,.15),mat('trk','#B5642A',.35,coat=.6)); [ball((sd*.20,1.90,.98),(.10,.055,.055),mat('trk'),rot=(0,sd*.6,0)) for sd in(-1,1)]; cyl((0,2.0,.845),.36,.36,.02,mat('pl','#F4F1EA',.3,coat=.4))
    for a in(20,100,160,-50,-120): x,y=.86*cs(R(a)),2.0+.86*sn(R(a)); cyl((x,y,.845),.15,.15,.015,mat('pl'),bev=.004)
    for x in(-.55,.52): glass(None,(x,1.75,.835),'#FF9A2A')
    S['f']=[folk((-1.12,2.25,-.08),50,'#D96F8A','#B9B4B0','#EDBE9B','mom','open',bun=True),folk((-.42,3.02,-.08),12,'#3D7BE0','#CFCBC6','#E8B48E','dad','open'),folk((.50,3.0,-.08),-14,'#F2B632','#3A2A20','#D9A07A','bro','open',cap='#EE0000'),folk((1.16,2.2,-.08),-52,'#7F56BE','#4A2C1C','#F0C3A0','sis','open',bun=True)]
    pendant(0,2.0,2.55); n=S['n']=nx((0,-.1,0)); S['ph']=phone(n.hand[-1],(0,-.055,.06),(R(-18),0,0)); world('#6B8AA8',.38); area((-2.0,-2.4,2.9),(0,0,1.2),80,1.2,'#FFE0B8'); area((2.1,-1.8,2.0),(0,0,1.2),40,1.1,'#FF8A3A'); area((1.5,1.0,2.9),(0,.0,1.4),75,.7,'#FF9A4A'); area((-1.6,1.0,2.9),(0,.0,1.4),75,.7,'#7FC4FF'); area((0,1.7,3.4),(0,2.4,1.0),110,1.4,'#FFC27A'); S['pl']=area((-.26,-.72,1.0),(-.05,-.2,1.5),4,.25,'#FF8A1F'); S['cam']=camera(44,2.4); return S
def eatfam(S,t):
    for i,d in enumerate(S['f']):
        d.reach(1,(.24,-.36,1.14+.12*sn(t*4+i*2)),bend=(.14,.04,-.10)); d.reach(-1,(-.24,-.38,1.02+.02*sn(t*3+i)),bend=(.14,.04,-.10)); d.head(yaw=14*sn(t*1.6+i*1.7),pitch=-4+4*sn(t*6+i),roll=5*sn(t*2.2+i)); mv(d,t+i*.3)
def dinA(S,t):
    k=ease(t/2.7); aim(S['cam'],(.06-.10*k,-3.95+.60*k,1.62),(0,0,1.54),(0,-.35,1.5)); n=S['n']; br=sn(t*2.6); eatfam(S,t); y=34*(seg(t,.5,.72)-seg(t,1.35,1.55)); bz=max(math.exp(-6*(t-q)) if t>q else 0 for q in(.3,.95,1.6,2.2))
    n.reach(1,(.045-.004*y*.3,-.335,1.40),bend=(.20,.02,-.12),rot=(R(-8),R(-4),0)); n.reach(-1,(-.20+.004*sn(t*90)*bz,-.38,1.06+.006*br),bend=(.13,.05,-.12),rot=(R(12),0,R(14))); n.head(yaw=y,pitch=5,roll=-5+2*br); n.eyes_mix('line','happy',max(1-seg(t,.35,.5),seg(t,1.6,1.8)),shift=(y*.18,4),blink=max(0,1-abs(t-1.05)/.07)); n.body.rotation_euler=(0,R(1.2*br),R(6*y/34)); S['pl'].data.energy=4+5*bz
def dinB(S,t):
    dinA(S,2.4+t*.5); eatfam(S,2.6+t); k=ease(t/1.45); aim(S['cam'],(.34,-2.05+.20*k,1.66),(.10,.4,1.62),(0,-.4,1.55)); n=S['n']; n.head(yaw=4,pitch=4,roll=-8+3*k); w=seg(t,.75,.85)-seg(t,1.0,1.1); n.eyes_mix('happy','closed',w,shift=(0,4))
# ---- 2. lunes: devolver la tostadora
def toast(P,loc,rot=0):
    T=empty(loc,P); T.rotation_euler=(0,0,rot); m=mat('tst','#DDE1E6',.16,metal=.9,coat=.4); box((0,0,.15),(.40,.24,.25),m,T,r=.07); box((0,0,.02),(.38,.22,.04),mat('blk','#17181B',.5),T,r=.012)
    for y in(-.05,.05): box((0,y,.274),(.28,.035,.012),mat('blk'),T,r=0)
    box((.205,0,.17),(.03,.05,.03),mat('blk'),T,r=.008); cyl((.10,-.122,.09),.026,.026,.02,mat('org','#FF8A1F',.4),T,rot=(R(90),0,0))
    tube([(-.19,0,.10),(-.28,-.08,.04),(-.20,-.20,.012),(-.06,-.24,.012)],.008,mat('blk'),T)
    G=empty((-.09,-.128,.17),T); G.rotation_euler=(0,R(9),0); box((0,-.004,0),(.17,.006,.105),mat('tag','#FFF3C4',.7,emit=.1),G,r=.004); text('$12',.090,mat('rd','#EE0000',.6,emit=.2),(0,-.009,0),parent=G,font=FT,ext=.001); return T
def ret_b():
    S=reset(); box((0,3.4,2.3),(9,.1,5),mat('rw','#F2E7D6',.9),r=0); box((0,0,-.05),(10,10,.1),mat('rf2','#B9C2C8',.35,coat=.3),r=0)
    for j in range(3):
        box((0,3.1,.75+j*.62),(5.6,.45,.05),mat('shf','#C98B4E',.6),r=.01)
        for i in range(15): c=('#EE0000','#FF8A1F','#3D7BE0','#1FA39A','#F2B632')[(i*3+j)%5]; box((-2.6+i*.37,3.0,.75+j*.62+.18),(.27,.25,.24+.09*((i*7+j)%3)),mat('bxs'+c,c,.6),r=.02)
    B=empty((0,1.5,2.85)); box((0,0,0),(1.75,.08,.42),mat('sg','#E00000',.95),B,r=.05); text('RETURNS',.29,mat('wtx','#FFFFFF',.6,emit=.5),(0,-.05,0),parent=B,font=FT); [tube([(x,1.5,2.8),(x,1.5,4.4)],.008,mat('chr','#DADDE2',.18,metal=1)) for x in(-.7,.7)]
    box((0,-.52,.46),(2.8,.62,.92),mat('ctr','#F6EFE2',.5,coat=.2),r=.03); box((0,-.52,.945),(2.9,.70,.05),mat('tw','#A9724A',.5,coat=.2),r=.02); S['T']=toast(None,(-.04,-.58,.97),R(-8))
    n=S['n']=nx((-.40,.10,0),10); c=S['c']=folk((.44,.06,0),-16,'#EE0000','#4A2C1C','#F0C3A0','clk','smile',bun=True); box((0,-.172,1.02),(.14,.02,.06),mat('nm','#FFFFFF',.5),c.body,r=.01); S['ph']=phone(n.hand[-1],(0,-.055,.06),(R(-18),0,0))
    S['q']=[folk((-1.0,1.25,0),10,'#1FA39A','#23201F','#B97A50','q1','flat'),folk((.12,1.75,0),-4,'#F2B632','#7A4A22','#E8B48E','q2','flat')]
    M=S['m']=empty((0,-.05,.01),c.hand[-1]); [box((-.05,-.004*i,.012*i),(.21,.004,.10),mat('bil','#7FC48A',.7,emit=.12),M,r=.002,rot=(0,R(4*i),0)) for i in range(3)]; text('$12',.07,mat('blg','#14622E',.6),(-.05,-.013,.024),parent=M,font=FT,ext=.0005)
    warm(); area((0,1.0,3.6),(0,2.8,1.4),90,2,'#FFF6E8'); S['pl']=area((-.72,-.6,1.05),(-.45,-.1,1.5),.01,.2,'#FF8A1F'); S['cam']=camera(44,2.4); return S
def retA(S,t):
    k=ease(t/2.7); aim(S['cam'],(.02,-4.15+.45*k,1.72),(.02,-.1,1.40),(-.35,-.15,1.5)); n,c=S['n'],S['c']; br=sn(t*2.4); TB=2.20; q=math.exp(-3*(t-TB)) if t>TB else 0; u=seg(t,TB-.05,TB+.25); p=seg(t,.0,.7)
    S['T'].location=(-.20+.22*p,-.58,.97); n.reach(1,(lerp(.10,.24,p),-.50,1.10),bend=(.16,.06,-.10)); n.reach(-1,(-.24,lerp(-.40,-.44,u),lerp(1.02,1.10,u)),bend=(.14,.05,-.12),rot=(R(12),0,R(12))); n.hand[-1].location.x+=.006*sn(t*95)*q
    n.head(yaw=lerp(14,-14,u),pitch=lerp(3,12,u),roll=lerp(0,-6,u)+br); n.eyes_mix('line','line',0,shift=(lerp(4,-3,u),2),blink=max(0,1-abs(t-1.1)/.07)); bpy.data.materials['scr'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=.03+1.2*u; S['pl'].data.energy=.01+4*u*(.6+q); S['m'].scale=(.001,)*3
    c.reach(1,(.20,-.44,1.08),bend=(.14,.05,-.10)); c.reach(-1,(-.24,-.44,1.08+.02*br),bend=(.14,.05,-.10)); c.head(yaw=-8+4*sn(t*2),pitch=10,roll=3*br)
    for i,d in enumerate(S['q']): rest(d,t,i); d.head(yaw=8*sn(t*1.1+i),pitch=3,roll=4*sn(t*1.4+i))
def retB(S,t):
    retA(S,2.6+t); k=ease(t/1.1); aim(S['cam'],(-.78,-1.80+.16*k,1.40),(-.40,-.05,1.52),(-.42,-.2,1.5)); n=S['n']; n.head(yaw=-14,pitch=10,roll=-7); n.body.location=(0,0,.03*math.exp(-4*t)*abs(sn(t*16))); n.eyes_mix('line','happy',seg(t,0,.12),shift=(0,6))
def retC(S,t):
    retA(S,4); k=ease(t/1.2); aim(S['cam'],(.02,-3.55+.2*k,1.64),(.02,-.1,1.42),(0,-.35,1.3)); n,c=S['n'],S['c']; S['m'].scale=(1.25,)*3; g=seg(t,.30,.55); p=seg(t,.55,.95); S['T'].location=(.30+.30*0,-.58,.97)
    c.reach(-1,(-.28-.20*p*0,-.50,1.34),bend=(.16,.05,-.12)); c.head(yaw=-14,pitch=4,roll=-3); n.reach(1,(lerp(.20,.36,g)-.10*p,lerp(-.44,-.44,g),lerp(1.06,1.34,g)),bend=(.16,.05,-.12)); n.head(yaw=lerp(-4,22,seg(t,0,.25)),pitch=3,roll=-5); n.eyes_mix('happy','happy',0,shift=(4,4)); n.reach(-1,(-.24,-.42,1.04),bend=(.14,.05,-.12),rot=(R(12),0,R(12)))
# ---- 3. martes: escritorio en casa, de noche con luz naranja
def desk_b():
    S=reset(); box((0,2.0,2.3),(6,.1,4.8),mat('dk1','#C4512A',.9),r=0); box((0,0,-.05),(8,8,.1),mat('kf','#6E4630',.5,coat=.2),r=0); box((-.80,1.90,1.62),(1.0,.22,.05),mat('shf','#F0D9A8',.6),r=.01); box((-.80,1.90,2.12),(1.0,.22,.05),mat('shf'),r=.01)
    for i in range(7): c=('#1FA39A','#F2B632','#3D7BE0','#F4F1EA','#EE0000')[i%5]; box((-1.18+i*.10,1.86,1.77),(.075,.17,.25+.03*(i%3)),mat('bks'+c,c,.7),r=.01)
    bk(None,(-.52,1.82,2.31),(0,0,0),1.05); plant(1.45,1.45,1.05,'#1FA39A'); ball((-1.2,1.84,2.24),(.09,.09,.09),mat('glb','#3D7BE0',.4,coat=.5))
    box((0,-.45,.735),(2.0,.95,.055),mat('tw','#E9D3B0',.5,coat=.2),r=.02); lamp(.70,-.25,.765,9); n=S['n']=nx((-.10,.10,0)); L,H,sc=laptop((.0,-.50,.765),R(180),112,1.0); S['L']=L; cyl((0,.0128,.137),.022,.022,.002,mat('lg','#E9EAEE',.3,emit=.35),H,rot=(R(90),0,0),bev=0); cyl((-.56,-.60,.83),.050,.058,.135,mat('mug','#1FA39A',.4,coat=.4)); tube([(-.61,-.60,.87),(-.67,-.60,.86),(-.67,-.60,.80),(-.605,-.60,.79)],.011,mat('mug'))
    warm(.85); area((.05,-.38,.98),(-.1,.0,1.45),3.5,.32,'#FFE1B8'); S['cam']=camera(46,2); return S
def deskA(S,t):
    k=ease(t/1.2); aim(S['cam'],(-.42+.10*k,-3.0+.3*k,1.62),(-.02,-.1,1.38),(-.1,-.2,1.5)); n=S['n']; q=lambda f,p:max(0,sn(t*f+p)); d=seg(t,.50,.60)-seg(t,.70,.82)
    n.reach(1,(.20,-.43,.815+.022*q(17,0)+.20*d),bend=(.15,.10,-.12),rot=(R(75),0,R(-10))); n.reach(-1,(-.06,-.43,.815+.022*q(17,2.4)),bend=(.15,.10,-.12),rot=(R(75),0,R(10))); n.head(yaw=5+3*sn(t*2),pitch=11+1.5*sn(t*5)); n.eyes_mix('line','happy',0,shift=(2*sn(t*4),1),blink=max(0,1-abs(t-.35)/.07)); n.body.rotation_euler=(R(3),0,0)
def dscr_b():
    S=desk_b(); S['n'].root.location=(0,3,-3); S['L'].rotation_euler=(0,0,0); return S
def dscr(S,t): k=ease(t/4.1); aim(S['cam'],(.012-.024*k,-1.30+.10*k,1.08),(0,-.36,.925),(0,-.36,.92))
def deskB(S,t):
    deskA(S,t+3); k=ease(t/1.1); aim(S['cam'],(-.10,-2.45+.15*k,1.62),(-.08,-.1,1.46),(-.1,-.2,1.5)); n=S['n']; u=back(t/.32)
    n.reach(1,(.36,-.22,.93+.22*u),bend=(.14,.04,-.10),rot=(0,R(50),0)); n.reach(-1,(-.36,-.22,.93+.22*u),bend=(.14,.04,-.10),rot=(0,R(-50),0)); n.head(yaw=0,pitch=2,roll=9*u); n.eyes_mix('line','happy',seg(t,.05,.25),shift=(0,4)); n.body.location=(0,0,.02*u)
# ---- 4. miercoles: el vecino y la lancha
def loft(secs,m,P):
    def f(b):
        rs=[]
        for x,w,kz,tz in secs: rs.append([b.verts.new((x,y,z)) for y,z in((-w,tz),(-w*.97,tz-.16),(-w*.72,kz+.12),(0,kz),(w*.72,kz+.12),(w*.97,tz-.16),(w,tz))])
        for a,c in zip(rs,rs[1:]):
            for i in range(6): b.faces.new((a[i],a[i+1],c[i+1],c[i]))
            b.faces.new((a[0],c[0],c[6],a[6]))
        b.faces.new(rs[0]); b.faces.new(rs[-1][::-1]); bmesh.ops.recalc_face_normals(b,faces=b.faces)
    o=_bm(f,'loft'); link(o,m,P); d=o.modifiers.new('b','BEVEL'); d.width=.03; d.segments=3; d.angle_limit=R(28); return o
def boat(loc,rot):
    P=empty(loc); P.rotation_euler=(0,0,rot); w=mat('hul','#FFFFFF',.15,coat=1); s=mat('chr','#DADDE2',.18,metal=1); b=mat('blu','#1556D6',.2,coat=1)
    S_=[(1.75,.72,.72,1.42),(.9,.76,.70,1.42),(-.2,.74,.70,1.46),(-1.1,.58,.76,1.54),(-1.75,.30,.92,1.62),(-2.15,.05,1.18,1.68)]; loft(S_,w,P); loft([(x,q*1.012,t-.34,t-.20) for x,q,k,t in S_],b,P)
    box((.45,0,1.475),(1.9,1.10,.05),mat('dkk','#C98B4E',.5),P,r=.01); box((-.30,0,1.70),(.55,.95,.42),w,P,r=.08); box((-.62,0,1.98),(.05,.95,.36),mat('gls','#1B2A3A',.08,coat=1),P,r=.01,rot=(0,R(28),0)); [box((.55,y,1.66),(.40,.38,.34),mat('sea','#EE0000',.5,coat=.3),P,r=.07) for y in(-.26,.26)]
    [tube([(x,y,1.5),(x,y,2.62)],.022,s,P) for x in(-.15,1.05) for y in(-.55,.55)]; box((.45,0,2.65),(1.55,1.30,.07),b,P,r=.03); box((1.90,0,1.45),(.30,.34,.55),mat('mot','#17181B',.3,coat=.6),P,r=.08); box((1.95,0,.95),(.12,.12,.55),mat('mot'),P,r=.03)
    for y in(-.55,.55): box((.2,y,.52),(3.4,.08,.08),s,P,r=.01)
    box((-2.0,0,.52),(1.3,.08,.08),s,P,r=.01)
    for y in(-.80,.80): wheel(.55,y,.34,P,.20); wheel(1.20,y,.34,P,.20)
    G=empty((.45,-.66,2.36),P,'SIGN'); box((0,-.02,.06),(1.72,.02,.66),mat('stk','#FFD23F',.5,emit=.15),G,r=.02); text('84 PAYMENTS',.34,mat('blk2','#15161A',.6),(0,-.034,.20),parent=G,font=FT,ext=.001); text('LEFT',.27,mat('rdt','#E00000',.8),(0,-.034,-.11),parent=G,font=FT,ext=.001); return P
def mower(P):
    M=empty((0,-.92,0),P); o=mat('mw','#FF7A10',.3,coat=.8); box((0,0,.20),(.52,.58,.16),o,M,r=.06); cyl((0,0,.33),.13,.15,.14,mat('blk','#17181B',.5),M); cyl((0,0,.41),.07,.07,.03,mat('rd','#EE0000',.5),M)
    for x in(-.28,.28):
        for y in(-.22,.22): cyl((x,y,.11),.11,.11,.07,mat('tire','#17181B',.8),M,rot=(0,R(90),0),bev=.02); cyl((x*1.14,y,.11),.05,.05,.02,mat('rim','#D5D9DE',.25,metal=.9),M,rot=(0,R(90),0))
    for x in(-.19,.19): tube([(x,.24,.24),(x,.40,.62),(x,.48,.93)],.017,mat('chr'),M)
    tube([(-.21,.48,.94),(0,.48,.94),(.21,.48,.94)],.022,mat('blk'),M); box((0,.36,.36),(.36,.34,.30),mat('bag','#2F6E66',.9),M,r=.08); return M
def yard():
    S=reset(); box((0,0,-.05),(60,60,.1),mat('gr','#6FB64C',.95),r=0); random.seed(4)
    S['tf']=[]
    for i in range(420):
        x,y=random.uniform(-4,4),random.uniform(-3.4,6)
        if x>.92: continue
        S['tf'].append(tube([(x,y,0),(x+.01,y,.05),(x+random.uniform(-.03,.03),y,.09+.05*random.random())],.010,mat('gr%d'%(i%3),('#5FA540','#83C95A','#4E9238')[i%3],.9),radii=[1,.8,.2])); S['tf'][-1]['p']=(x,y)
    box((2.7,4.6,.012),(3.4,9,.03),mat('dr','#CFC9BE',.9),r=0)
    box((-2.6,10.2,1.7),(5.4,2.6,3.4),mat('hs1','#F3D9A6',.8),r=.03); o=_bm(lambda b:bmesh.ops.create_cone(b,cap_ends=True,segments=4,radius1=4.3,radius2=.5,depth=1.6),'rf'); o.location=(-2.6,10.2,4.2); o.rotation_euler=(0,0,R(45)); link(o,mat('rf','#B9452A',.7),smooth=False)
    for x in(-4.1,-2.6,-1.1): window(x,8.86,1.75,.8,.95,'#BFE3FF',.6,frame='#FFFFFF')
    box((2.9,11.4,2.0),(4.4,2.6,4.0),mat('hs2','#9CC4D6',.8),r=.03); o=_bm(lambda b:bmesh.ops.create_cone(b,cap_ends=True,segments=4,radius1=3.7,radius2=.5,depth=1.5),'rf'); o.location=(2.9,11.4,4.75); o.rotation_euler=(0,0,R(45)); link(o,mat('rf2','#5A6478',.7),smooth=False); box((2.9,10.06,1.1),(2.4,.08,2.1),mat('gar','#FFFFFF',.6),r=.02); [box((2.9,10.01,.45+.5*i),(2.3,.02,.03),mat('garl','#C9CDD2',.6),r=0) for i in range(4)]
    for i in range(13): box((-5+i*.36,7.2,.42),(.26,.05,.84),mat('fnc','#FFFFFF',.6),r=.03)
    for x,y,s in((-4.4,7.6,1),(.35,8.2,.8)): cyl((x,y,.9),.13,.16,1.8,mat('trn','#7A5230',.9)); [ball((x+dx*s,y,2.3+dz*s),(.75*s,.7*s,.65*s),mat('lf2','#4E9A45',.9)) for dx,dz in((-.4,0),(.4,.1),(0,.6))]
    world('#BFE3FF',.78); area((-3.5,-3.2,5.2),(0,.5,.8),430,1.0,'#FFF0D2'); area((3.2,-2.5,2.5),(0,.5,1),70,2,'#FFD9A8'); area((-2.6,1.0,4.2),(1.2,3.2,1.2),260,1.6,'#FFFFFF'); area((.2,2.0,3.6),(-.2,0,1.4),70,.8,'#FFFFFF'); return S
def boat_b():
    S=yard(); S['bt']=boat((.62,4.3,0),R(12)); n=S['n']=nx((-.72,.10,0),22); S['mw']=mower(n.root); S['$']=cash_(n.body,(-.23,-.15,.99),(0,R(-14),R(-30)),1.35); b=S['b']=folk((.66,1.0,0),-24,'#FF5FA8','#D9B36A','#F0B48E','ngb','open',shades=True); b.stand('#F4F1EA','#8C5A34')
    for a,z in((40,1.08),(-30,1.0),(5,.92),(-55,1.12),(60,.95)): ball((.23*sn(R(a)),-.172*cs(R(a)),z),(.030,.012,.030),mat('flw','#FFF3C4',.7),b.body)
    ball((0,.0,.50),(.30,.29,.022),mat('hat','#F0D9A8',.8),b.headp); cyl((0,.0,.55),.18,.15,.13,mat('hat'),b.headp,bev=.03); S['cam']=camera(36,3.6); return S
def dist(w,a): k=int((w+math.pi/2)//math.pi); return a*(2*k+(-1)**k*sn(w))
def cash_(P,loc,rot=(0,0,0),s=1):
    C=empty(loc,P); C.rotation_euler=rot; C.scale=(s,)*3
    for i in range(5): box((-.03+.015*i,-.006*i,.0+.012*(i%3)),(.115,.004,.23),mat('bil%d'%(i%2),('#58B368','#7FD08C')[i%2],.7,emit=.10),C,r=.002,rot=(0,R(-16+8*i),0))
    text('$',.11,mat('blg','#14622E',.6),(.03,-.030,.055),(R(90),R(-16),0),C,FT,.0005); return C
def push(n,t,sp=6.2):
    w=t*sp; n.stand('#4C5670',walk=w+.01,amp=.20); n.body.location=(0,0,.016*abs(cs(w))); [n.reach(sd,(sd*.13,-.44,.965),bend=(.13,.06,-.10),rot=(R(70),0,0)) for sd in(-1,1)]; n.body.rotation_euler=(R(4),R(1.4*sn(w)),0)
def boatA(S,t):
    k=ease(t/2.8); aim(S['cam'],(-.30+.35*k,-4.75+.55*k,2.05-.10*k),(.20,.5,1.34),(-.3,.4,1.5)); n,b=S['n'],S['b']; rest(n,t); [n.reach(sd,(sd*.13,-.44,.965),bend=(.13,.06,-.10),rot=(R(70),0,0)) for sd in(-1,1)]
    pt=seg(t,.55,.85); b.root.location=(.66,1.0,.03*abs(sn(t*6.5))); b.reach(1,(lerp(.30,.40,pt),lerp(-.30,.10,pt),lerp(1.1,1.55,pt)+.04*sn(t*7)),bend=(.14,.04,-.08)); b.reach(-1,(-.34,-.26,1.34+.05*sn(t*8)),bend=(.18,.04,-.10)); b.head(yaw=lerp(-6,16,pt)+7*sn(t*2.2),pitch=-7+4*sn(t*8),roll=4*sn(t*2.4)); mv(b,t)
    n.head(yaw=lerp(-6,26,seg(t,.3,.55)),pitch=2,roll=2*sn(t*2)); n.eyes_mix('flat','flat',0,shift=(6,2),blink=max(0,1-abs(t-1.3)/.08,1-abs(t-2.2)/.08))
def mowB_b():
    S=boat_b(); n=S['n']; n.root.location=(-.10,.3,0); n.root.rotation_euler=(0,0,R(30)); S['b'].root.location=(1.05,3.3,0); S['bt'].location=(1.5,5.6,0); [setattr(c,'hide_render',True) for o in bpy.data.objects if o.name.startswith('SIGN') for c in o.children]; S['cl']=[ball((0,0,-1),(.018,.018,.018),mat('gr1','#83C95A',.9),seg_=10) for _ in range(26)]; return S
def mowB(S,t):
    n=S['n']; b=S['b']; an=R(30); d=dist(t*6.2,.20); dm=.20*2*6.2*t/math.pi; X0,Y0=-1.02,1.75; x,y=X0+sn(an)*d,Y0-cs(an)*d; xm,ym=X0+sn(an)*dm,Y0-cs(an)*dm; n.root.location=(x,y,0); k=ease(t/2.9)
    aim(S['cam'],(xm+.42,ym-3.75+.12*k,1.66),(xm+.30,ym-.2,1.18),(x,y-.25,1.45)); push(n,t); n.body.location.x=.0
    for q in S['tf']:
        px,py=q['p']; u=(px-X0)*sn(an)-(py-Y0)*cs(an); v=(px-X0)*cs(an)+(py-Y0)*sn(an); cut=abs(v)<.27 and u<d+.95; q.scale=(1,1,.18 if cut else 1)
    n.head(yaw=lerp(-8,-22,seg(t,1.4,1.7)),pitch=3,roll=5*sn(t*3.1)); n.eyes_mix('line','happy',seg(t,.5,.7),shift=(0,4)); S['mw'].location=(.004*sn(t*80),-.92,.004*abs(sn(t*70)))
    b.reach(1,(.34,-.20,1.45+.1*sn(t*7)),bend=(.14,.04,-.08)); b.reach(-1,(-.34,-.20,1.40-.1*sn(t*7)),bend=(.14,.04,-.08)); b.head(yaw=-14,pitch=-4,roll=6*sn(t*3)); mv(b,t); random.seed(9)
    for i,o in enumerate(S['cl']): u=(t*1.6+i/26)%1; a=random.uniform(-1,1); q=random.uniform(.3,1); o.location=(x+.40+.25*u*q+.1,y-.80+.4*a*u,.18+1.0*u*q-1.1*u*u)
# ---- 5. jueves: "enfermo"
def sick_b():
    S=reset(); box((0,2.0,2.3),(6,.1,4.8),mat('sk','#3F5FA8',.9),r=0); box((0,0,-.05),(8,8,.1),mat('df','#7A5236',.5),r=0); window(-.95,1.93,2.0,1.05,1.25,'#CFE9FF',1.0,city='#8FB2D6'); s=mat('sofa','#C8453A',.9,sheen=.6); box((0,.42,.36),(2.2,.95,.36),s,r=.10); box((0,.82,.74),(2.2,.28,.76),s,r=.13); [box((sd*1.06,.36,.50),(.26,.95,.52),s,r=.12) for sd in(-1,1)]; box((.62,.60,.76),(.44,.17,.44),mat('cu','#F2B632',.9),r=.09,rot=(R(-14),0,R(-12)))
    n=S['n']=nx((-.10,.26,-.20)); n.stand('#4C5670',sit=True); c=mat('bkt','#1FA39A',.95,sheen=.6); c2=mat('bk2','#F2B632',.95,sheen=.6); c3=mat('bk3','#F4F1EA',.95,sheen=.6)
    def f(b):
        N,M=72,60; V=[]
        for j in range(M+1):
            u=j/M*1.50; row=[]
            for i in range(N+1):
                a=i/N*2-1; x=-.10+a*.62
                if u<.80: y,z=.26-u,.60
                elif u<1.0: q=(u-.80)/.20*math.pi/2; y,z=.26-.80-.13*sn(q),.60-.13*(1-cs(q))
                else: y,z=-.67,.47-(u-1.0)
                kn=sum(math.exp(-((x+.10-s_*.13)/.09)**2) for s_ in(-1,1)); z+=(.055*kn-.03)*min(1,u*2)*(1 if u<.9 else max(0,1-(u-.9)*4)); g=max(0,(u-.75)/.75); y+=-.05*g*sn(a*11+.6)-.03*g*sn(a*23); z-=.16*max(0,abs(a)-.72)**1.0*(1 if u<.9 else .4)*3*max(0,abs(a)-.4); y-=.05*kn*g*.5
                row.append(b.verts.new((x*(1+.06*g)+.006*sn(u*30),y,z+.006*sn(a*17+u*9))))
            V.append(row)
        for j in range(M):
            for i in range(N): F=b.faces.new((V[j][i],V[j+1][i],V[j+1][i+1],V[j][i+1])); F.material_index=1 if i%18 in(4,5,6) else 2 if (i%18 in(9,)) or (j%15==7) else 1 if j%15 in(2,3) else 0
        bmesh.ops.recalc_face_normals(b,faces=b.faces)
    o=_bm(f,'blk'); link(o,c); o.data.materials.append(c2); o.data.materials.append(c3); m=o.modifiers.new('s','SOLIDIFY'); m.thickness=.03; o.modifiers.new('ss','SUBSURF').render_levels=1
    tube([(.20*cs(R(a)),.0+.19*sn(R(a)),1.285+.02*sn(R(a*2))) for a in range(0,390,30)],.062,mat('scf','#EE0000',.95,sheen=.5),n.body); tube([(.07,-.19,1.26),(.10,-.235,1.12),(.09,-.235,.95)],.055,mat('scf'),n.body); ball((-.01,-.05,.03),(.075,.06,.075),mat('tsp','#FFFFFF',.95),n.hand[-1]); ball((-.04,-.07,.08),(.045,.04,.05),mat('tsp'),n.hand[-1])
    ball((0,.0,.585),(.18,.17,.06),mat('ice','#8FD0FF',.35,coat=.5),n.headp); cyl((0,.0,.655),.045,.05,.05,mat('icc','#F4F1EA',.4),n.headp);
    S['ph']=phone(n.hand[1],(-.02,.0,.03),(0,R(0),R(70)),.5); box((.72,-.45,.30),(.62,.46,.58),mat('tw','#E9D3B0',.5,coat=.2),r=.03); box((.60,-.48,.655),(.24,.15,.12),mat('tis','#7FC4FF',.6),r=.015); ball((.60,-.48,.73),(.055,.03,.06),mat('tsp','#FFFFFF',.9)); cyl((.86,-.50,.65),.055,.045,.12,mat('mug','#FF8A1F',.4,coat=.4)); plant(1.62,1.35,1.1); warm(1.0); S['cam']=camera(44,2.4); return S
def sick(S,t):
    k=ease(t/1.45); aim(S['cam'],(.12,-3.05+.25*k,1.60),(.02,-.1,1.12),(-.1,.0,1.35)); n=S['n']; c=sn(t*22)*(seg(t,.10,.18)-seg(t,.50,.60)); n.reach(1,(.33,-.06,1.52),bend=(.22,.02,-.12),rot=(0,R(-10),0)); f=seg(t,.05,.20)-seg(t,.75,.95); n.reach(-1,(lerp(-.30,-.05,f),lerp(-.34,-.36,f),lerp(.90,1.38,f)),bend=(.18,.05,-.12)); n.head(yaw=-3,pitch=lerp(4,12,f)+3*c,roll=lerp(-8,3,f)); n.eyes_mix('closed','happy',seg(t,.85,1.0),shift=(0,3)); n.body.location=(0,-.02*abs(c),0)
def tray_b():
    S=reset(); box((0,2.0,2.3),(6,.1,4.8),mat('sk','#3F5FA8',.9),r=0); box((0,1.75,.5),(4,.8,1.4),mat('sofa','#C8453A',.9,sheen=.6),r=.14); box((.50,.80,.30),(2.6,1.0,.58),mat('tw','#E9D3B0',.5,coat=.2),r=.03)
    P=S['ph']=empty((.50,.84,.715)); P.rotation_euler=(R(-14),0,R(-4)); box((0,0,0),(.118,.012,.232),mat('ph','#101114',.25,metal=.4,coat=.5),P,r=.010); box((0,-.0068,0),(.107,.001,.221),mat('scr','#FFF6EA',.4,emit=.9),P,r=0); box((.50,.86,.598),(.13,.10,.02),mat('dk','#2A2C33',.4),r=.008)
    box((.30,.98,.66),(.17,.13,.13),mat('tis','#7FC4FF',.6),r=.012); ball((.30,.98,.745),(.05,.03,.05),mat('tsp','#FFFFFF',.9)); cyl((.69,.98,.65),.05,.042,.11,mat('mug','#FF8A1F',.4,coat=.4)); warm(.8); S['pl']=area((.50,.70,.72),(.45,.1,.8),.5,.12,'#FFE2C4'); S['cam']=camera(46,2.6); return S
def tray(S,t):
    k=ease(t/3.2); aim(S['cam'],(.56-.04*k,.16+.10*k,.86-.02*k),(.50,.84,.690),(.50,.84,.72)); q=0
    for b in(1.15,1.92,2.72): q=max(q,math.exp(-6*(t-b)) if t>b else 0)
    S['ph'].location=(.50+.0035*sn(t*92)*q,.84,.715+.003*q); S['pl'].data.energy=.5+1.6*q
# ---- 6. viernes: los viejos
def par_b():
    S=reset(); box((0,2.4,2.3),(8,.1,4.8),mat('pw2','#E9B55A',.9),r=0); box((0,2.34,.45),(8,.05,.95),mat('mw2','#FFF6E6',.8),r=0); box((0,0,-.05),(9,9,.1),mat('mf','#8A5A3C',.55,coat=.2),r=0); box((1.05,2.35,1.25),(.95,.08,2.5),mat('hd','#2F6E66',.45,coat=.3),r=.03); ball((.72,2.27,1.15),.04,mat('brass','#B98A46',.3,metal=.8))
    for x,z,w,h,c in((-1.25,2.1,.46,.56,'#7FA7D9'),(-.62,2.28,.40,.40,'#E8743B'),(-.10,2.05,.38,.50,'#5E8C86')): box((x,2.33,z),(w,.04,h),mat('frm','#7A4B2A',.5,coat=.2),r=.02); box((x,2.305,z),(w-.09,.01,h-.09),mat('pic'+c,c,.8),r=0)
    lamp(-1.6,1.9,.86,14); box((-1.6,1.95,.42),(.8,.45,.84),mat('cr','#8C5A34',.5,coat=.2),r=.03); plant(1.95,1.8,1.1)
    n=S['n']=nx((-.58,-.05,0),18); m=S['m']=folk((.10,.25,0),4,'#D96F8A','#CFCBC6','#EDBE9B','mom','open',bun=True); d=S['d']=folk((1.30,.60,0),20,'#3D7BE0','#B9B4AE','#E8B48E','dad','smile'); b=S['b']=folk((1.16,.18,0),-24,'#F2B632','#3A2A20','#D9A07A','bro','smile',cap='#EE0000')
    L=S['l']=empty((0,-.05,.08),m.hand[-1]); box((.05,0,.04),(.30,.004,.36),mat('pap','#FFFFFF',.8,emit=.12),L,r=0); text('RENT',.095,mat('blk2','#15161A',.6),(.05,-.005,.13),parent=L,font=FT,ext=.001); [box((.05,-.004,.055-.03*i),(.20,.002,.009),mat('ink','#8A8F96'),L,r=0) for i in range(2)]; text('PAID',.120,mat('red','#EE0000',.6,emit=.3),(.05,-.007,-.055),(R(90),R(-10),0),L,FT)
    warm(1.05); area((.6,1.2,3.0),(.4,0,1.4),60,.8,'#FFE0B0'); S['cam']=camera(42,2.6); return S
def parA(S,t):
    k=ease(t/2.1); aim(S['cam'],(-.30+.05*k,-3.65+.35*k,1.68),(-.20,0,1.42),(-.2,-.1,1.5)); n,m,d,b=S['n'],S['m'],S['d'],S['b']; m.reach(-1,(-.10,-.42,.98+.01*sn(t*5)),bend=(.13,.06,-.12)); m.reach(1,(.30,-.16,1.48+.03*sn(t*9)),bend=(.20,.0,-.10)); m.head(yaw=-6+5*sn(t*2),pitch=8,roll=-6+4*sn(t*3)); mv(m,t); m.body.location=(0,0,.03*abs(sn(t*6)))
    rest(n,t); n.head(yaw=24,pitch=3,roll=-5+2*sn(t*2)); n.eyes_mix('line','happy',seg(t,.55,.75),shift=(5,4)); rest(d,t); d.reach(1,(.30,-.30,1.4+.05*sn(t*7)),bend=(.16,.04,-.10)); d.head(yaw=-24,pitch=0,roll=4*sn(t*3)); mv(d,t+.3); rest(b,t); b.head(yaw=0,pitch=10)
def parB(S,t):
    parA(S,2.1+t); k=ease(t/1.35); aim(S['cam'],(.02,-4.35+.3*k,1.72),(.04,0,1.44),(-.4,-.4,1.5)); n,m,d,b=S['n'],S['m'],S['d'],S['b']; n.root.location=(-.56,-.40,0); m.root.location=(-.10,1.45,0); d.root.location=(.24,.42,0); d.root.rotation_euler=(0,0,R(16)); b.root.location=(.80,.36,0); b.root.rotation_euler=(0,0,R(-10))
    sh=.02*sn(t*13); d.reach(1,(.66,-.20,1.20+sh),bend=(.02,.16,.08)); d.reach(-1,(.20,-.40,1.16+sh),bend=(.02,-.10,-.12)); d.head(yaw=14,pitch=-2,roll=8+4*sn(t*5)); b.head(yaw=-10+5*sn(t*3),pitch=6,roll=-6); b.reach(-1,(-.06,-.30,1.08),bend=(.18,.04,-.08)); b.reach(1,(.26,-.16,.93),bend=(.13,.05,-.07)); b.body.location=(.012*sn(t*13),0,0)
    n.root.rotation_euler=(0,0,R(6)); n.head(yaw=lerp(30,-2,seg(t,.62,.85)),pitch=3,roll=lerp(0,-7,seg(t,.62,.85))); n.eyes_mix('flat','happy',seg(t,.85,1.0),shift=(lerp(6,0,seg(t,.62,.85)),4)); rest(n,t)
# ---- 7. sabado: el companero y su curso
def cou_b():
    S=reset(); box((0,2.2,2.3),(8,.1,4.8),mat('cw1','#2B4C8C',.9),r=0); box((0,0,-.05),(9,9,.1),mat('cf1','#33415C',.6),r=0); box((.34,1.2,2.16),(1.62,.08,.98),mat('blk','#17181B',.4,coat=.3),r=.03); box((.34,1.152,2.16),(1.52,.01,.88),mat('tvs','#FFF3E4',.5,emit=1.0),r=0); text('GET RICH',.235,mat('rdt','#EE0000',.6,emit=.5),(.34,1.14,2.37),font=FT); text('LESSON 2 OF 64',.150,mat('blk2','#15161A',.6),(.34,1.14,2.11),font=FT); box((.34,1.142,1.90),(1.25,.01,.055),mat('pb','#D5CFC4',.6),r=0); box((-.265,1.136,1.90),(.045,.012,.055),mat('rdt'),r=0)
    c=S['c']=folk((.45,.22,0),-16,'#1FA39A','#C46A2A','#F0C3A0','cow','open'); box((0,-.182,1.02),(.05,.02,.26),mat('tie','#F2B632',.6),c.body,r=.008); n=S['n']=nx((-.55,-.30,0),20); M=S['mg']=empty((0,-.05,.0),n.hand[1]); cyl((0,0,0),.050,.056,.13,mat('mug2','#FF8A1F',.4,coat=.4),M)
    G=S['g']=empty((0,-.05,.06),c.hand[1]); G.rotation_euler=(0,R(8),0); box((0,0,.06),(.44,.008,.22),mat('rcp','#FFFFFF',.7,emit=.15),G,r=.01); text('-$997',.150,mat('rdt'),(0,-.008,.06),parent=G,font=FT,ext=.001)
    plant(-1.55,1.6,1.2,'#FF8A1F'); [box((-1.0+.0*i,2.12,1.5+.33*i),(.8,.03,.05),mat('ln2','#7FA7E9',.6,emit=.5),r=.01) for i in range(3)]
    world('#7FA2E0',.42); area((-2.2,-2.0,2.8),(0,0,1.1),90,1.3,'#FFE9D2'); area((2.4,-1.4,2.2),(0,0,1.1),50,1.0,'#FF9A4A'); area((-1.4,.9,2.9),(-.4,0,1.4),70,.6,'#7FC4FF'); area((1.5,.8,2.8),(.4,0,1.4),70,.6,'#FFB067'); S['cam']=camera(42,2.8); return S
def couA(S,t):
    k=ease(t/4.4); aim(S['cam'],(-.10,-4.55+.45*k,1.70),(-.05,0,1.44),(-.3,-.4,1.5)); c,n=S['c'],S['n']; c.reach(1,(.22,-.42,1.02+.02*sn(t*6)),bend=(.18,.05,-.12)); c.reach(-1,(-.38,-.14,1.44+.09*sn(t*6)),bend=(.13,.02,-.08)); c.head(yaw=-10+9*sn(t*2.4),pitch=-5+4*sn(t*9),roll=4*sn(t*3)); mv(c,t); c.body.location=(0,0,.025*abs(sn(t*6)))
    sip=seg(t,1.0,1.35)-seg(t,2.6,2.95); n.reach(1,(lerp(.20,.05,sip),lerp(-.36,-.385,sip),lerp(1.02,1.35,sip)),bend=(.16,.05,-.14),rot=(R(lerp(0,-16,sip)),0,0)); n.reach(-1,(-.24,-.18,.93),bend=(.13,.05,-.08)); n.head(yaw=26-4*sip,pitch=4,roll=2*sn(t*2)); n.eyes_mix('flat','flat',0,shift=(5,2),blink=max(0,1-abs(t-.8)/.08,1-abs(t-2.2)/.08,1-abs(t-3.7)/.08))
def couB_b():
    S=cou_b(); n=S['n']; [setattr(o,'hide_render',True) for o in list(S['g'].children)+list(S['mg'].children)]; n.root.location=(-.46,-.05,0); S['c'].root.location=(.42,.12,0); S['c'].root.rotation_euler=(0,0,R(-34))
    B=S['bl']=empty((.02,-.09,.05),n.hand[1]); B.rotation_euler=(0,R(8),0); box((.06,0,.02),(.26,.005,.125),mat('bil','#58B368',.7,emit=.12),B,r=.003); text('$5',.10,mat('blg','#14622E',.6),(.06,-.006,.02),parent=B,font=FT,ext=.001); return S
def couB(S,t):
    k=ease(t/1.9); aim(S['cam'],(-.04,-3.15+.2*k,1.66),(-.02,0,1.46),(-.2,-.2,1.5)); c,n=S['c'],S['n']; g=seg(t,.55,.95); up=.03*sn(t*9)
    c.reach(-1,(-.14,-.50,1.12+up),bend=(.16,.05,-.10),rot=(R(-60),0,0)); c.reach(1,(.30,-.20,.96),bend=(.13,.05,-.08)); c.head(yaw=-10+3*sn(t*2),pitch=8,roll=9+3*sn(t*3)); mv(c,t)
    n.root.rotation_euler=(0,0,R(16)); n.reach(1,(lerp(.22,.36,g),lerp(-.20,-.42,g),lerp(.94,1.22,g)),bend=(.14,.05,-.12)); n.reach(-1,(-.24,-.18,.93),bend=(.13,.05,-.08)); u=seg(t,.95,1.2); n.head(yaw=lerp(22,-16,u),pitch=3,roll=-3); n.eyes_mix('flat','flat',0,shift=(lerp(5,0,u),2),blink=max(0,1-abs(t-.35)/.08,1-abs(t-1.5)/.09))
# ---- 8. domingo: sin alarma
def alarm(P,loc,s=1):
    A=empty(loc,P); A.scale=(s,)*3; r=mat('alr','#EE0000',.25,coat=.8); cyl((0,0,0),.15,.15,.10,r,A,rot=(R(90),0,0),bev=.02); cyl((0,-.052,0),.122,.122,.01,mat('ckw','#FFF8EC',.5,emit=.35),A,rot=(R(90),0,0),bev=0)
    for sd in(-1,1): ball((sd*.10,0,.155),(.065,.05,.045),mat('chr','#DADDE2',.18,metal=1),A,rot=(0,sd*R(35),0)); tube([(sd*.08,0,-.12),(sd*.12,0,-.18)],.014,mat('chr'),A)
    box((0,0,.18),(.02,.02,.06),mat('chr'),A,r=.004)
    for a,l in((R(180),.065),(R(0),.095)): box((l/2*sn(a),-.062,l/2*cs(a)),(.014,.006,l),mat('blk2','#15161A',.6),A,r=0,rot=(0,a,0))
    return A
def mor_b(bin_=False):
    S=reset(); box((0,2.4,2.3),(7,.1,4.8),mat('bmw','#F6C667',.9),r=0); box((0,0,-.05),(8,8,.1),mat('df','#C79A6B',.55),r=0); window(-1.05,2.33,2.0,1.15,1.35,'#BFE6FF',1.1,sun='#FFD23F');
    B=bed(0,1.0,0,'#EE6A3A'); box((0,.70,.62),(.80,.42,.20),mat('pil','#FFFFFF',.85),B,r=.09,rot=(R(14),0,0)); n=S['n']=nx((0,-.10,-.22)); n.stand('#4C5670',sit=True); box((.90,.35,.28),(.50,.46,.54),mat('ns','#A86C3E',.5,coat=.2),r=.03); S['al']=alarm(None,(.84,.28,.74),.95); plant(-1.6,1.3,1.1,'#1FA39A')
    warm(1.15); area((-1.4,1.7,2.6),(0,0,1.0),70,1,'#FFF0C0'); S['cam']=camera(43,2.6); return S
def morA(S,t):
    k=ease(t/3.2); aim(S['cam'],(.12,-3.85+.30*k,1.60),(.12,0,1.12),(0,-.2,1.3)); n=S['n']; u=seg(t,0,.35)-seg(t,.95,1.3); b=sn(t*2.4); [n.reach(sd,(sd*lerp(.26,.46,u),lerp(-.38,-.02,u),lerp(.86,1.62,u)),bend=(.18,.03,-.06)) for sd in(-1,1)]; n.head(yaw=4*sn(t*1.6),pitch=lerp(6,-8,u),roll=lerp(-4,6,u)+2*b); n.eyes_mix('closed','happy',seg(t,.95,1.15),shift=(0,4)); n.body.rotation_euler=(R(lerp(0,-5,u)),0,0)
def binn_b():
    S=mor_b(); n=S['n']; n.root.location=(-.28,-.30,0); n.stand('#4C5670'); n.root.rotation_euler=(0,0,R(20)); g=mat('bin','#5A6478',.4,metal=.4,coat=.3); cyl((.52,-.62,.36),.24,.30,.72,g,bev=.02); cyl((.52,-.62,.725),.27,.27,.012,mat('bk0','#0B0C0F',.9),bev=0); tube([(.52+.30*cs(R(a)),-.62+.30*sn(R(a)),.72) for a in range(0,390,30)],.020,g); S['al'].location=(0,0,0); return S
def binn(S,t):
    k=ease(t/2.5); aim(S['cam'],(.14,-3.65+.2*k,1.74),(.10,-.2,1.42),(-.1,-.4,1.4)); n=S['n']; T=1.02; v=max(0,t-T); r=.10*(seg(t,.0,.2)); a=S['al']; x,y,z=.42,-.62,1.46+.02*abs(sn(t*8)); q=2.6*v-0*v; z2=z-4.6*v*v; a.location=(x+.10*min(1,v/.3),y,max(-.6 if v>.5 else -1,z2)); a.rotation_euler=(v*5,.10*sn(t*60)*(1 if t<T else 0),v*4); a.scale=(.95 if z2>.62 else .001,)*3
    w=seg(t,T,T+.15); cr,sr=cs(R(-20)),sn(R(-20)); lx,ly=x+.28,y+.30; bx,by=lx*cr-ly*sr,lx*sr+ly*cr; n.reach(1,(bx-.02,by+.0,z+.16-.0*w),bend=(.10,.05,-.10),rot=(0,0,0)); u=seg(t,1.75,2.0); n.reach(-1,(lerp(-.24,-.44,u),-.10,lerp(.93,1.55,u)),bend=(.14,.04,-.08)); n.head(yaw=lerp(16,-14,seg(t,1.25,1.5)),pitch=lerp(6,0,w),roll=-5); n.eyes_mix('line','happy',seg(t,T+.05,T+.2),shift=(2,4)); n.body.location=(0,0,.05*max(0,sn((t-1.8)*9))*u)
# ---- 9. enero: todos compran planners
def shop_b():
    S=reset(); box((0,0,-.05),(20,20,.1),mat('shf0','#D9D2C6',.35,coat=.3),r=0); box((0,6.2,3.4),(14,.1,7),mat('shw','#F4E3C6',.9),r=0); cols=['#FF8A1F','#EE0000','#1FA39A','#3D7BE0','#F2B632']
    for sd in(-1,1):
        for j in range(4):
            box((sd*1.85,2.6,.35+j*.62),(.42,6.2,.05),mat('shf','#A9724A',.6),r=.01)
            for i in range(14): c=cols[(i*2+j)%5]; box((sd*1.72,-.2+i*.43,.35+j*.62+.21),(.05,.29,.36),mat('sp'+c,c,.5,coat=.2),r=.01)
        box((sd*2.08,2.6,1.4),(.06,6.3,2.8),mat('shb','#7A5236',.7),r=0)
    B=empty((0,3.9,2.75)); box((0,0,0),(2.5,.08,.52),mat('sg','#E00000',.95),B,r=.05); text('2027 PLANNERS',.30,mat('wtx','#FFFFFF',.6,emit=.5),(0,-.05,0),parent=B,font=FT)
    g=['#8E939C','#A3A7AE','#7B8089','#9A9EA6','#888C95','#ABAFB6']; S['cr']=[]
    for i,(x,y) in enumerate(((-.92,.55),(.94,.65),(-.80,1.75),(.84,1.85),(-1.45,2.5),(1.45,2.6),(.02,3.0))):
        d=Doll((x,y,0),R(-14*x),False,skin='#C9CCD1',top=g[i%6],hair='#5C6068',tag='cr%d'%i,mouth='open'); d.stand('#6A6E77','#8A8E96'); bk(d.hand[1],(0,-.05,.12),(0,R(8),0),.95,cols[i%5],i<4); S['cr'].append((d,i*1.7))
    n=S['n']=nx((0,-.2,0)); world('#FFF0DC',.6); area((-2.4,-3.2,3.8),(0,0,1),190,1.0,'#FFEFD2'); area((2.4,-2.2,2.4),(0,0,1.1),55,1.6,'#FFD9A8'); area((0,1.4,3.8),(0,1.2,1.0),120,1.6,'#FFF6E8'); area((0,3.0,3.8),(0,4,1.5),90,2,'#FFF6E8'); S['cam']=camera(42,1.8); return S
def shopW(S,t,D=3.4):
    n=S['n']; w=t*6.2; y=1.45-dist(w,.20); ym=1.45-.20*2*w/math.pi; n.root.location=(0,y,0); aim(S['cam'],(0,-3.55+.62*(ym-1.45),1.60),(0,.2+.55*(ym-1.45),1.38),(0,y-.25,1.5))
    n.stand('#4C5670',walk=w+.01,amp=.20); n.body.location=(0,0,.018*abs(cs(w))); n.body.rotation_euler=(0,R(1.8*sn(w)),0); f=seg(t,1.75,1.95); n.reach(1,(lerp(.27,.045,f),lerp(-.10+.16*sn(w+math.pi),-.335,f),lerp(.86,1.40,f)),bend=(lerp(.07,.20,f),.05,lerp(-.02,-.12,f)),rot=(R(-8*f),0,0)); n.reach(-1,(-.27,-.10+.16*sn(w),.86),bend=(.07,.05,-.02)); n.head(yaw=3*sn(t*1.6),pitch=3,roll=2*sn(w)); n.eyes_mix('line','happy',seg(t,1.9,2.1),shift=(0,4),blink=max(0,1-abs(t-.8)/.07))
    for d,p in S['cr']: d.reach(1,(.18,-.30,1.52+.08*sn(t*6+p)),bend=(.20,.05,-.10)); d.reach(-1,(-.32,-.14,1.40+.14*sn(t*7+p)),bend=(.14,.02,-.08)); d.head(yaw=10*sn(t*2.6+p),pitch=-5+5*sn(t*8+p),roll=5*sn(t*3+p)); mv(d,t+p,.035); d.body.location=(0,0,.03*abs(sn(t*6+p)))
# ---- 10. cta
def ctaP_b():
    import scenes as Z
    S=Z.cta(); n=S['n']; S['tx'].data.size=.42; S['bk']=bk(n.hand[-1],(0,-.05,.13),(0,R(-8),0),1.15); return S
def ctaP(S,t):
    import scenes as Z
    Z.p_cta(S,t); S['tx'].data.body='PLANNER'[:max(0,min(7,int((t-.18)/.055)))] or ' '; n=S['n']; n.reach(-1,(-.30,-.34,1.10+.03*abs(sn(t*5))),bend=(.15,.05,-.10))
PLAN={'dinA':(din_b,dinA),'dinB':(din_b,dinB),'retA':(ret_b,retA),'retB':(ret_b,retB),'retC':(ret_b,retC),'deskA':(desk_b,deskA),'dscr':(dscr_b,dscr),'deskB':(desk_b,deskB),'boatA':(boat_b,boatA),'mowB':(mowB_b,mowB),'sick':(sick_b,sick),'tray':(tray_b,tray),'parA':(par_b,parA),'parB':(par_b,parB),'couA':(cou_b,couA),'couB':(couB_b,couB),'morA':(mor_b,morA),'binn':(binn_b,binn),'shopW':(shop_b,shopW),'ctaP':(ctaP_b,ctaP)}

def _gl(B):
    def g():
        S=B(); m=bpy.data.materials.get('helmet')
        if m: I=m.node_tree.nodes['Principled BSDF'].inputs; I['Coat Weight'].default_value=.75; I['Coat Roughness'].default_value=.12; I['Roughness'].default_value=.28
        return S
    return g
PLAN={k:(_gl(b),p) for k,(b,p) in PLAN.items()}

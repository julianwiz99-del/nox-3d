"""Escenas del reel 'PLANNER' (3 ene): mercado, cafe, casa del banco, hamaca, abuela en verano, heladero, oficina."""
from bud2 import *
from bud2 import _h,_mn,_gl
from planner import bk
from nox3d import _bm
K_=lambda:mat('blk2','#15161A',.6)
WT=lambda:mat('wtx','#FFFFFF',.6,emit=.5)
def fl(c,c2=None):
    box((0,0,-.05),(24,24,.1),mat('p3f'+c,c,.5,coat=.25),r=0)
# ---- mercado (gancho, lunes, enero)
def mkt_b(mode='hook'):
    S=reset(); fl('#E8DCC6'); box((0,4.2,2.6),(12,.1,6),mat('mkw','#1E8A5A',.9),r=0)
    for i in range(14): box((-3.25+.5*i,3.55,3.02),(.5,1.1,.05),mat('aw%d'%(i%2),('#FFFFFF','#EE0000')[i%2],.7),r=0,rot=(R(24),0,0)); cyl((-3.25+.5*i,3.04,2.78),.25,.25,.04,mat('aw%d'%(i%2)),rot=(R(90),0,0),bev=0)
    random.seed(5); C=(('#EE0000',.085),('#F2B632',.085),('#F35600',.09),('#5FB548',.10),('#8C3FB0',.075),('#FFD23F',.085))
    for j in range(2):
        for i in range(6):
            x=-2.55+1.02*i; y=3.15-.62*j; z=1.05-.42*j; box((x,y,z),(.96,.58,.20),mat('crt','#B9824C',.7),r=.01,rot=(R(18),0,0)); c,r=C[(i+2*j)%6]
            for a in range(5):
                for b in range(3): ball((x-.36+.18*a+random.uniform(-.02,.02),y-.18+.18*b,z+.14+.055*b),r,mat('fr'+c,c,.35,coat=.5),seg_=14)
    box((0,2.95,.35),(6.4,1.2,.7),mat('std2','#7A5236',.7),r=.02)
    P=((-.98,1.0,'#1FA39A','#3A2A20','#B97A50','a','flat',{}),(.98,1.1,'#3D7BE0','#7A4A22','#E8B48E','c','smile',{'bun':True}),(-.45,1.75,'#D96F8A','#B9B4B0','#EDBE9B','b','smile',{'bun':True}),(.50,1.85,'#7F56BE','#23201F','#F0C3A0','d','flat',{}))
    S['f']=[]
    for i,(x,y,t,h,s,g,m,k) in enumerate(P):
        if mode=='mon' and i in(0,1): continue
        d=folk((x,y,0),-12*x,t,h,s,g,m,**k); rest(d); S['f'].append(d)
        if mode=='jan': bk(d.hand[1 if x<0 else -1],(0,-.07,.12),(0,0,0),1.05,('#EE0000','#F35600','#1556D6','#8C3FB0')[i])
        else: B=empty((0,0,-.17),d.hand[-1]); box((0,0,0),(.24,.16,.26),mat('bag','#C99A62',.8),B,r=.01); [ball((.05*q-.05,0,.15),.055,mat('fr#5FB548'),B,seg_=12) for q in range(3)]
    n=S['n']=nx((0 if mode!='mon' else -.36,-.15 if mode!='mon' else .05,0),0 if mode!='mon' else 14); S['ph']=ph(n.hand[-1] if mode!='mon' else None,s=1.2) if mode!='mon' else ph(None,(-.42,-.60,1.16),(R(-14),0,R(4)),1.45)
    if mode=='hook':
        B=S['bk']=empty((0,0,-.20),n.hand[1]); box((0,0,0),(.34,.24,.20),mat('bsk','#EE0000',.5,coat=.3),B,r=.03); tube([(-.15,0,.08),(-.10,0,.20),(.10,0,.20),(.15,0,.08)],.012,mat('bsk'),B); cyl((.02,-.02,.13),.055,.055,.15,mat('can','#FFFFFF',.3,metal=.2),B); tube([(-.10,0,.08),(-.12,0,.26)],.03,mat('brd0','#D9A15C',.7),B)
    if mode=='mon':
        box((0,-.50,.50),(2.6,.70,1.0),mat('ctr','#FFFFFF',.35,coat=.4),r=.03); box((0,-.50,1.015),(2.5,.56,.03),mat('blt','#23252C',.7),r=.005); box((-.42,-.53,1.04),(.14,.12,.04),mat('std','#23252C',.5),r=.01)
        for x,c in((.50,'#EE0000'),): cyl((x,-.58,1.15),.082,.082,.22,mat('cn'+c,c,.35,coat=.5)); cyl((x,-.58,1.265),.080,.080,.012,mat('chr','#DADDE2',.18,metal=1)); box((x,-.662,1.145),(.12,.004,.08),mat('lbw','#FFFFFF',.6),r=0); text('SOUP',.068,mat('rdt','#E00000',.8),(x,-.666,1.145),font=FT,ext=.0004)
        c=S['c']=folk((.72,.26,0),-20,'#1E8A5A','#7A4A22','#E8B48E','csh','flat',bun=True); box((0,-.185,.93),(.30,.02,.42),mat('apr','#FFFFFF',.8),c.body,r=.01)
        U=S['cu']=empty((.0,-.06,.13),n.hand[1]); box((0,0,0),(.36,.006,.21),mat('cpn','#FFD23F',.6,emit=.12),U,r=.004); text('50¢',.20,mat('rdt'),(0,-.006,.028),parent=U,font=FT,ext=.0004); text('OFF SOUP',.080,K_(),(0,-.006,-.068),parent=U,font=FT,ext=.0004)
    warm(1.0); area((0,1.2,4.2),(0,2.8,1.0),150,2.2,'#FFF6E4'); S['cam']=camera(43,3.0); return S
def mkA(S,t):
    k=ease(t/3.7); aim(S['cam'],(.06-.10*k,-3.95+.55*k,1.62),(0,0,1.50),(0,-.35,1.5)); n=S['n']; br=sn(t*2.6); bz=max(math.exp(-6*(t-q)) if t>q else 0 for q in(.3,1.0,1.7,2.3))
    for i,d in enumerate(S['f']): rest(d,t,i); d.head(yaw=8*sn(t*.7+i*2),pitch=4*sn(t*.9+i),roll=2*sn(t+i))
    f=seg(t,2.62,2.85); n.reach(-1,(-.21+.004*sn(t*90)*bz,-.40,1.10+.006*br),bend=(.13,.05,-.12),rot=(R(6),0,R(6))); n.reach(1,(.30,-.20,.92+.006*br),bend=(.13,.05,-.07)); S['bk'].rotation_euler=(0,R(4*sn(t*3)),0); y=26*(seg(t,.7,.95)-seg(t,1.5,1.75)); n.head(yaw=-6+y,pitch=7-3*f,roll=-5-4*f+2*br); n.eyes_mix('line','happy',max(1-seg(t,.5,.65),seg(t,1.8,2.0)),shift=(y*.18,3),blink=blink(t,1.2,2.9))
def mnA(S,t):
    k=ease(t/3.7); aim(S['cam'],(0,-3.55+.45*k,1.74),(.08,0,1.52),(-.2,-.2,1.4)); n,c=S['n'],S['c']; u=back(seg(t,.55,.85)); q=max(math.exp(-3*(t-3.1)) if t>3.1 else 0,0); n.reach(1,(.30,lerp(-.25,-.42,u),lerp(.95,1.06,u)+.008*sn(t*3)),bend=(.17,.05,-.10),rot=(0,0,R(-14))); n.reach(-1,(-.26,-.22,.98),bend=(.13,.05,-.07)); n.head(yaw=14,pitch=3,roll=-5+2*sn(t*2)); n.eyes_mix('line','happy',seg(t,.7,.9),shift=(3,3),blink=blink(t,.3,2.2)); rest(c,t); c.head(yaw=-16,pitch=8+2*sn(t*2),roll=3); S['ph'].location=(-.42+.006*sn(t*95)*q,-.60,1.16)
def mnB(S,t):
    mnA(S,3.7); k=ease(t/2.3); aim(S['cam'],(-.40+.10*k,-2.75+.2*k,1.60),(-.14,0,1.37),(-.36,-.2,1.4)); n=S['n']; q=math.exp(-3*t); S['ph'].location=(-.42+.008*sn(t*95)*q,-.60,1.16); a=seg(t,.15,.35)-seg(t,1.0,1.2); w=seg(t,1.15,1.4); n.head(yaw=lerp(14,-14,a),pitch=3+9*a,roll=-5); n.eyes_mix('line','happy',max(a,w),shift=(lerp(3,-3,a),3)); n.reach(1,(.30+.02*sn(t*14)*w,lerp(-.42,-.48,w),1.06+.04*w),bend=(.17,.05,-.10),rot=(0,0,R(-14)))
def jan3_b(): return mkt_b('jan')
def j3A(S,t):
    k=ease(t/3.2); aim(S['cam'],(0,-4.05+.65*k,1.62),(0,0,1.50),(0,-.2,1.5)); n=S['n']
    for i,d in enumerate(S['f']): s=1 if d.root.location.x<0 else -1; d.reach(s,(s*.10,-.36,1.14+.03*abs(sn(t*6+i))),bend=(.18,.04,-.10)); d.reach(-s,(-s*.25,-.16,.93),bend=(.13,.05,-.07)); d.head(yaw=3*sn(t+i),pitch=8+2*sn(t*2+i),roll=3*sn(t*2+i)); d.body.location=(0,0,.02*abs(sn(t*6+i)))
    f=seg(t,1.75,2.0); n.reach(-1,(-.20,-.40,1.10),bend=(.13,.05,-.12),rot=(R(6),0,R(6))); n.reach(1,(lerp(.25,.045,f),lerp(-.16,-.335,f),lerp(.93,1.40,f)),bend=(.18,.03,-.10)); n.head(yaw=18*(seg(t,.3,.5)-seg(t,.8,1.0))-18*(seg(t,.9,1.1)-seg(t,1.4,1.6)),pitch=4,roll=-6*f); n.eyes_mix('line','happy',seg(t,1.7,1.9),shift=(0,3),blink=blink(t,.7))
# ---- martes: cafe
def caf_b():
    S=reset(); fl('#8A5A3A'); box((0,2.4,2.3),(8,.1,4.8),mat('cfw','#1556D6',.9),r=0); box((0,2.33,2.45),(1.9,.05,.95),mat('cfb','#15161A',.9),r=.02); [box((0,2.32,q),(1.98,.06,.05),mat('crt','#B9824C',.7),r=.01) for q in(1.97,2.93)]; text('COFFEE',.52,WT(),(0,2.29,2.45),font=FT)
    for x in(-1.15,1.15): tube([(x,1.2,3.1),(x,1.2,4.6)],.008,mat('wire','#1B1B22',.7)); cyl((x,1.2,3.0),.26,.08,.20,mat('pdk','#FFFFFF',.5,coat=.3),bev=.005); ball((x,1.2,2.90),.07,mat('blb','#FFE2B0',.5,emit=1.2))
    plant(-1.45,1.6,1.1,'#FFFFFF'); n=S['n']=sitn((0,.22,-.20),0); box((0,.55,.28),(.9,.5,.5),mat('std2','#5A3826',.7),r=.05); t=mat('tbw','#FFFFFF',.3,coat=.5); cyl((0,-.50,.74),.78,.78,.05,t,n=64); cyl((0,-.50,.36),.05,.05,.74,K_()); L,H,sc=laptop((0,-.46,.765),R(180),112,1.0); cyl((0,.0128,.137),.022,.022,.002,mat('lg','#E9EAEE',.3,emit=.35),H,rot=(R(90),0,0),bev=0)
    S['ph']=ph(None,(.45,-.80,.90),(R(-14),0,R(-12)),1.3); box((.45,-.74,.79),(.10,.08,.07),mat('std','#23252C',.5),r=.01); cyl((-.45,-.78,.84),.055,.040,.15,mat('cupw','#FFFFFF',.5)); cyl((-.45,-.78,.845),.056,.047,.07,mat('crt')); cyl((-.45,-.78,.92),.06,.06,.018,K_()); warm(1.0); area((0,-.2,1.0),(0,.1,1.4),2.5,.3,'#FFFFFF'); area((0,1.2,3.4),(0,2.3,2.0),50,1.6,'#FFE9C8'); S['cam']=camera(43,2.8); return S
def cfA(S,t):
    k=ease(t/2); aim(S['cam'],(-.30+.1*k,-3.55+.3*k,1.72),(0,.1,1.22),(0,0,1.2)); n=S['n']; q=lambda f,p:max(0,sn(t*f+p)); [n.reach(sd,(sd*.10,-.46,1.01+.020*q(17,1.2*sd)),bend=(.17,.06,-.10),rot=(R(75),0,R(-10*sd))) for sd in(-1,1)]; n.head(yaw=3*sn(t*2),pitch=11+1.5*sn(t*5),roll=-4); n.eyes_mix('line','happy',seg(t,1.1,1.3),shift=(0,1),blink=blink(t,.6))
def cfB(S,t):
    k=ease(t/1.4); aim(S['cam'],(0,-3.1+.2*k,1.70),(0,.1,1.30),(0,.0,1.25)); n=S['n']; u=back(t/.35); [n.reach(sd,(sd*lerp(.25,.27,u),lerp(-.30,.16,u),lerp(.95,1.50,u)),bend=(.24,.02,.02)) for sd in(-1,1)]; n.head(yaw=0,pitch=-4*u,roll=6*u); n.eyes_mix('line','happy',seg(t,.05,.25),shift=(0,4)); n.body.rotation_euler=(R(-5*u),0,0)
def scP_b(): S=dkS_b(); recol('dk1','#1556D6'); return S
# ---- miercoles: la casa es del banco
def hou_b():
    S=reset(); fl('#6DBB4C'); box((0,14,4),(40,.1,16),mat('sky3','#8FD3FF',.9,emit=.95),r=0); [ball((x,13,z),(s,.3,s*.45),mat('cl','#FFFFFF',.9,emit=1.0)) for x,z,s in((-2.6,6.2,1.1),(2.8,7.0,1.3))]; box((.0,2.2,.005),(1.0,7,.02),mat('pth','#D8CDBA',.8),r=0)
    w=mat('hsw','#FFF3D6',.8); box((.15,6,1.5),(4.2,2.6,3.0),w,r=.04); rf=mat('hsr','#1556D6',.7); [box((.15+sd*1.15,6,3.62),(2.85,3.0,.14),rf,r=.02,rot=(0,R(sd*30),0)) for sd in(-1,1)]; link(_bm(lambda b:b.faces.new([b.verts.new(v) for v in((-1.95,4.70,2.9),(2.25,4.70,2.9),(.15,4.70,4.15))]),'gab'),w,smooth=False); tube([(.15,4.5,4.30),(.15,6,4.30),(.15,7.5,4.30)],.13,rf); ball((.15,4.48,4.30),(.15,.10,.15),rf); box((.15,4.66,1.0),(.85,.08,1.9),mat('hsd','#8A3A1E',.5,coat=.3),r=.02)
    for x in(-1.20,1.50): box((x,4.67,1.65),(.86,.08,.86),mat('wf0','#FFFFFF',.5),r=.02); box((x,4.62,1.65),(.72,.04,.72),mat('gls','#BFE6FF',.1,emit=.5),r=0)
    B=S['bn']=empty((.15,4.45,2.74)); box((0,0,0),(3.7,.05,.74),mat('bnr','#EE0000',.8),B,r=.01); text('OWNED BY THE BANK',.52,WT(),(0,-.035,0),parent=B,font=FT,ext=.002)
    [ball((x,4.3,.28),(.42,.32,.34),mat('bsh','#3F8F4E',.8)) for x in(-1.7,-.85,1.15,1.95)]
    c=S['c']=folk((.55,.35,0),-14,'#8C3FB0','#7A4A22','#E8B48E','cow','open'); n=S['n']=nx((-.58,-.05,0),14); S['ph']=ph(n.hand[-1],s=1.1); G=S['ky']=empty((0,-.06,.10),n.hand[1]); G.scale=(1.5,)*3; y=mat('kyg','#F2B632',.25,metal=.8); tube([(.045*cs(a),0,.12+.045*sn(a)) for a in [i*.63 for i in range(11)]],.011,y,G); tube([(0,0,.075),(0,0,-.04)],.011,y,G); [box((.02,0,z),(.04,.014,.014),y,G,r=0) for z in(-.03,0)]; box((-.15,-.01,-.03),(.24,.008,.14),mat('tgg','#00994D',.6,emit=.1),G,r=.006); text('PAID OFF',.078,WT(),(-.15,-.017,-.03),parent=G,font=FT,ext=.0003)
    world('#DFF1FF',.55); area((-3,-3.5,5),(0,0,1.2),330,1.2,'#FFF3DC'); area((2.6,-2.2,2.4),(0,0,1.2),60,1.2,'#FFE2C0'); area((0,1,6),(0,5.5,2),420,3,'#FFF6E6'); S['cam']=camera(40,5); return S
def hwA(S,t):
    _h(S['n'].hand[1],False); [_h(o,True) for o in S['ky'].children]; k=ease(t/3.6); aim(S['cam'],(0,-4.25+.5*k,1.66),(0,.3,1.72),(.2,.1,1.5)); c,n=S['c'],S['n']; c.reach(1,(.42,.06,1.52+.05*sn(t*5)),bend=(.18,.03,-.06)); c.reach(-1,(-.40,.02,1.44+.05*sn(t*5+1)),bend=(.16,.03,-.08)); c.head(yaw=-10+8*sn(t*2.1),pitch=-4+4*sn(t*8),roll=5*sn(t*2.7)); mv(c,t,.04); c.body.location=(0,0,.025*abs(sn(t*6))); z=seg(t,2.5,2.75); n.reach(-1,(-.25,-.30,1.0),bend=(.13,.05,-.10)); n.reach(1,(.25,-.16,.93),bend=(.13,.05,-.07)); n.head(yaw=22,pitch=-3*z,roll=2*sn(t*2)); n.eyes_mix('flat','line',z,shift=(5,2+3*z),blink=blink(t,.8,2.2))
def hwB(S,t):
    hwA(S,3.5); [_h(o,False) for o in S['ky'].children]; k=ease(t/2.5); aim(S['cam'],(-.30,-3.0+.22*k,1.60),(-.32,0,1.46),(-.6,-.3,1.4)); n=S['n']; n.root.rotation_euler=(0,0,R(4)); u=back(seg(t,.05,.32)); f=seg(t,1.25,1.5); n.reach(1,(lerp(.24,.42,u),-.32,lerp(.95,1.10,u)),bend=(.16,.05,-.10)); n.reach(-1,(lerp(-.25,-.045,f),lerp(-.30,-.335,f),lerp(1.0,1.40,f)),bend=(.20,.03,-.12)); [_h(o,f>.02) for o in S['ph'].children]; n.head(yaw=lerp(6,0,f),pitch=3,roll=-6+10*f); n.eyes_mix('happy','closed',seg(t,1.85,1.93)-seg(t,2.1,2.18),shift=(0,4)); c=S['c']; c.head(yaw=-25,pitch=0,roll=0); c.mouth.scale=(.05,.02,.03)
# ---- jueves: hamaca
def ham_b():
    S=reset(); mat('p3f#2F5A45','#2F5A45',1.0); fl('#2F5A45'); box((0,9,4),(30,.1,14),mat('nsk','#14225C',.9,emit=.9),r=0); random.seed(9); [ball((random.uniform(-4.2,4.2),8.8,random.uniform(2.6,7)),random.uniform(.012,.03),mat('star','#FFFFFF',emit=1.0),seg_=8) for _ in range(60)]; ball((1.35,8.6,4.9),(.48,.05,.48),mat('moon','#FFF1C4',.9,emit=1.1)); ball((1.15,8.5,5.0),(.42,.05,.42),mat('nsk'))
    for i,x in enumerate((-2.3,-.2,1.2,2.5)): cyl((x,6+.4*i,1.3),.85,.02,2.7,mat('pin','#1F5240',.9),bev=0)
    T=mat('tnt','#F35600',.8); link(_bm(lambda b:[b.faces.new([b.verts.new(v) for v in q]) for q in(((-2.25,2.6,0),(-1.35,2.6,1.75),(-1.35,4.6,1.75),(-2.6,4.6,0)),((-.45,2.6,0),(-1.35,2.6,1.75),(-1.35,4.6,1.75),(-.2,4.6,0)))],'tent'),T,smooth=False); link(_bm(lambda b:b.faces.new([b.verts.new(v) for v in((-2.2,2.75,0),(-.5,2.75,0),(-1.35,2.75,1.66))]),'tin'),mat('tin','#FFD58A',.9,emit=.75),smooth=False)
    R_=mat('chrd','#EE0000',.85,sheen=.5); box((.12,.60,.82),(.98,.20,1.15),R_,r=.09,rot=(R(-8),0,0)); box((.12,.22,.30),(.92,.78,.30),R_,r=.09); [box((.12+sd*.50,.14,.52),(.17,.74,.46),R_,r=.08) for sd in(-1,1)]
    n=S['n']=sitn((.12,.18,-.08),0)
    cyl((.60,-.80,.24),.25,.28,.48,mat('trk','#7A5236',.9)); cyl((.60,-.80,.485),.245,.245,.01,mat('rng','#D9A15C',.8),bev=0); S['ph']=ph(None,(.57,-.88,.68),(R(-14),0,R(-10)),1.6,'lockn'); box((.57,-.80,.54),(.12,.10,.10),mat('std','#23252C',.5),r=.02)
    [cyl((-.62,-.72,.07),.055,.055,.62,mat('log','#6B4630',.9),rot=(R(90),0,R(a))) for a in(25,-35,85)]; [ball((-.62+.30*cs(a),-.72+.30*sn(a),.05),(.09,.08,.07),mat('stn','#8A93A3',.9)) for a in [q*.785 for q in range(8)]]
    S['fr']=[cyl((-.62+dx,-.72+dy,.13+h/2),w,.006,h,mat('fl%d'%i,c,.6,emit=.9),bev=0) for i,(dx,dy,w,h,c) in enumerate(((0,0,.17,.52,'#F35600'),(-.09,-.03,.11,.34,'#F35600'),(.09,-.03,.11,.38,'#F35600'),(0,-.10,.11,.30,'#FFD23F')))]
    S['z']=[text('Z',.16+.06*i,mat('zz','#FFFFFF',.6,emit=.9),(0,0,0),font=FT,ext=.004) for i in range(3)]; world('#4C66B0',.60); area((1.8,-2.6,3.4),(.1,0,1.1),150,1.2,'#BFD2FF'); area((-.9,1.9,3.2),(.1,.3,1.3),120,.8,'#9DC0FF'); S['fl']=area((-.80,-1.05,.55),(.1,.1,1.0),26,.4,'#FF9A4A'); S['cam']=camera(42,2.8); return S
def hmA(S,t):
    k=ease(t/3.5); aim(S['cam'],(0,-4.15+.25*k,1.42),(.02,.2,1.12),(.1,0,1.2)); n=S['n']; b_=sn(t*1.9); n.eyes_mix('closed'); n.head(yaw=-4,pitch=12+1.5*b_,roll=15+1.5*b_); n.body.scale=(1,1+.02*b_,1); [n.reach(sd,(sd*.075,-.30,.90+.006*b_),bend=(.20,.05,-.10)) for sd in(-1,1)]
    for i,o in enumerate(S['z']): u=(t*.45+i/3)%1; o.location=(.42+.38*u,-.1,1.72+.42*u); q=min(1,u/.15)*(1-seg(u,.8,1)); o.scale=(max(.001,q),)*3
    for i,o in enumerate(S['fr']): o.scale=(1,1,1+.14*sn(t*(9+2*i)+i))
    q=math.exp(-5*(t-1.35)) if t>1.35 else 0; S['ph'].location=(.57+.008*sn(t*90)*q,-.88,.68); S['fl'].data.energy=26+4*sn(t*11)+2*sn(t*17)
# ---- viernes: la abuela en verano
def gma_b():
    S=reset(); fl('#C98B4E'); box((0,2.4,2.3),(8,.1,4.8),mat('gmw','#F2C230',.9),r=0); cyl((0,.1,.008),1.35,1.35,.02,mat('rug','#FFFFFF',.95,sheen=.5),bev=0,n=64); window(-.72,2.33,2.32,1.25,1.25,'#9DB6D2',.95,frame='#FFFFFF'); random.seed(2); S['sn']=[ball((-.72+random.uniform(-.56,.56),2.20,0),random.uniform(.012,.024),mat('snw','#FFFFFF',.9,emit=.9),seg_=8) for _ in range(40)]; box((-.72,2.22,1.72),(1.25,.10,.14),mat('snw2','#FFFFFF',.95),r=.05)
    rd=mat('rdr','#FFFFFF',.4,coat=.4); [box((.70+.13*i,2.18,.62),(.10,.14,.86),rd,r=.045) for i in range(7)]; None
    m=S['m']=folk((.36,.12,0),-10,'#FF5C8A','#F1EEEA','#EDBE9B','gma','smile',bun=True); m.root.scale=(.94,)*3; [ball((.205*sn(a)*cs(e),-.02-.165*cs(a)*cs(e),1.02+.27*sn(e)),(.034,.02,.034),mat('hw%d'%(i%2),('#FFD23F','#FFFFFF')[i%2],.8),m.body) for i,(a,e) in enumerate(((-.5,.55),(.5,.6),(0,.25),(-.95,.15),(.95,.1),(.35,-.1),(-.4,-.12)))]; [ball(m.surf(sd*21,3,1.03),(.072,.022,.056),mat('shade','#0B0C10',.12,coat=.9),m.headp,rot=(0,0,R(sd*21))) for sd in(-1,1)]; tube([m.surf(a,6,1.05) for a in(-12,0,12)],.008,mat('shade'),m.headp)
    G=empty((0,-.05,.12),m.hand[1]); cyl((0,0,0),.060,.040,.20,mat('jug','#F35600',.2,coat=.8),G); tube([(.02,0,.08),(.05,0,.24)],.008,mat('rd','#EE0000',.5),G); cyl((-.05,0,.10),.05,.05,.014,mat('lem','#FFD23F',.5),G,rot=(R(90),0,0))
    F=S['fn']=empty((-.05,-.06,.10),m.hand[-1]); F.scale=(.85,)*3; [box((.17*sn(a),0,.17*cs(a)),(.065,.008,.30),mat('fan%d'%(i%2),('#1556D6','#FFFFFF')[i%2],.7),F,r=0,rot=(0,a,0)) for i,a in enumerate([R(-60+15*q) for q in range(9)])]
    n=S['n']=nx((-.56,-.08,0),14); S['ph']=ph(n.hand[-1],s=1.1); B=S['bl']=empty((.0,-.06,.13),n.hand[1]); box((0,0,0),(.32,.005,.38),mat('pap','#FFFFFF',.8,emit=.12),B,r=0); text('HEATING',.090,K_(),(0,-.005,.130),parent=B,font=FT,ext=.0004); text('PAID',.19,mat('grt','#00893F',.7),(0,-.006,.0),parent=B,font=FT,ext=.0004); [box((0,-.004,-.11-.03*i),(.22,.002,.010),mat('ink','#8A8F96'),B,r=0) for i in range(2)]
    warm(1.05); area((0,1.0,3.5),(0,2.2,1.5),60,1.6,'#FFF6E8'); S['cam']=camera(42,3.2); return S
def _snow(S,t):
    for i,o in enumerate(S['sn']): o.location.z=1.74+((i*.137-t*.35)%1.0)*1.14
def gmA(S,t):
    _snow(S,t); k=ease(t/2.0); aim(S['cam'],(-.08,-4.25+.3*k,1.70),(-.08,.1,1.50),(.0,0,1.45)); m,n=S['m'],S['n']; m.reach(-1,(-.30,-.26,1.02+.03*sn(t*10)),bend=(.18,.04,-.08)); S['fn'].rotation_euler=(0,R(18*sn(t*10)),0); m.reach(1,(.30,-.28,1.14),bend=(.16,.04,-.10)); m.head(yaw=4*sn(t*2),pitch=-3,roll=5*sn(t*2.4)); u=back(seg(t,.0,.3)); n.reach(1,(lerp(.25,.19,u),-.40,lerp(.90,1.00,u)),bend=(.15,.05,-.12),rot=(0,0,R(-12))); n.reach(-1,(-.25,-.24,.98),bend=(.13,.05,-.07)); n.head(yaw=4,pitch=3,roll=-6); n.eyes_mix('happy','happy',0,shift=(0,3))
def gmB(S,t):
    gmA(S,2+t); k=ease(t/1.9); aim(S['cam'],(-.10,-3.85+.2*k,1.66),(-.10,.1,1.50),(.36,0,1.45)); m,n=S['m'],S['n']; m.head(yaw=-10+14*sn(t*2.2),pitch=-6,roll=7*sn(t*2.2)); m.body.location=(.02*sn(t*4.4),0,.015*abs(sn(t*4.4))); [_h(o) for o in S['bl'].children]; n.reach(1,(.25,.10,.98),bend=(.14,.08,-.05)); n.head(yaw=lerp(26,-4,seg(t,.9,1.15)),pitch=2,roll=5); n.eyes_mix('flat','happy',seg(t,1.0,1.2),shift=(lerp(5,0,seg(t,.9,1.15)),3),blink=blink(t,.5))
# ---- sabado: el carrito de helados
def ice_b():
    S=reset(); fl('#D8CDBA'); box((0,12,4),(40,.1,16),mat('sky4','#FFB3C7',.9,emit=.95),r=0); [cyl((x,8,h/2),w,w,h,mat('pal','#8A5A3A',.9)) for x,h,w in((-2.4,4.4,.10),(2.5,5.0,.11))]
    for x,h in((-2.4,4.4),(2.5,5.0)): [tube([(x,8,h),(x+.7*cs(a),8,h+.35),(x+1.3*cs(a),8+.3*sn(a),h-.25)],.10,mat('plm','#2F8F5A',.8)) for a in [i*1.05 for i in range(6)]]
    w=mat('crw','#1FA39A',.4,coat=.5); box((.05,1.35,.62),(1.7,.75,.80),w,r=.05); box((.05,1.35,1.05),(1.8,.85,.07),mat('crt2','#FFFFFF',.3,coat=.5),r=.02); [cyl((x,.95,.24),.24,.24,.07,K_(),rot=(R(90),0,0)) for x in(-.55,.65)]; text('ICE CREAM',.34,WT(),(-.02,.965,.62),font=FT); [cyl((x,1.55,1.75),.022,.022,1.4,mat('chr','#DADDE2',.18,metal=1),bev=0) for x in(-.72,.82)]
    for i in range(8): box((-.79+.24*i,1.35,2.50),(.24,1.1,.06),mat('aw%d'%(i%2),('#FFFFFF','#EE0000')[i%2],.7),r=0); cyl((-.79+.24*i,.80,2.47),.12,.12,.03,mat('aw%d'%(i%2)),rot=(R(90),0,0),bev=0)
    v=S['v']=folk((.05,2.0,.12),0,'#FFFFFF','#23201F','#B97A50','ven','flat',cap='#EE0000'); rest(v)
    u=S['u']=Doll((.52,.15,0),R(-12),False,skin='#E8B48E',top='#F35600',hair='#8E8A86',tag='unc',mouth='open',shades=True); u.stand('#33405C'); tube([(.13*sn(a),-.10-.105*cs(a),1.20-.16*max(0,cs(a))) for a in [i*.35-1.75 for i in range(11)]],.012,mat('gch','#F2B632',.2,metal=1),u.body)
    C=S['cn']=empty((-.04,-.05,.15),u.hand[1]); C.scale=(.92,)*3; box((0,0,0),(.36,.05,.44),mat('gbk','#FFD23F',.5,coat=.4),C,r=.012); box((.012,.0,0),(.35,.036,.42),mat('pg','#FFFDF6',.7),C,r=.004); text('GET',.17,K_(),(0,-.028,.095),parent=C,font=FT,ext=.0005); text('RICH',.19,mat('rdt','#E00000',.8),(0,-.028,-.085),parent=C,font=FT,ext=.0005)
    D=S['cd']=empty((0,-.06,.07),u.hand[-1]); box((0,0,0),(.26,.008,.165),mat('crd','#F2B632',.25,metal=.7),D,r=.01); text('GOLD',.095,K_(),(0,-.006,.03),parent=D,font=FT,ext=.0004)
    n=S['n']=nx((-.58,-.12,0),16); S['ph']=ph(n.hand[-1],s=1.1)
    T=S['tm']=empty((-.02,.78,1.42)); T.rotation_euler=(R(-8),0,R(-3)); T.scale=(1.12,)*3; box((0,0,0),(.36,.07,.56),mat('trm','#23252C',.4,coat=.4),T,r=.03); box((0,-.037,.135),(.31,.006,.22),mat('tms','#EE0000',.5,emit=.8),T,r=.005); text('DECLINED',.105,WT(),(0,-.043,.135),parent=T,font=FT,ext=.0004); [box((-.095+.095*i,-.037,-.04-.075*j),(.07,.012,.05),mat('tmk','#E9EAEE',.6),T,r=.008) for i in range(3) for j in range(3)]
    world('#FFE3EA',.6); area((-2.6,-3.2,4),(0,0,1.2),230,1.2,'#FFF3DC'); area((2.4,-2.0,2.2),(0,0,1.2),55,1.2,'#FFD9C0'); area((0,.2,4.5),(0,1.5,1.2),110,2,'#FFF6E8'); S['cam']=camera(42,3.6); return S
def icA(S,t):
    [_h(o) for o in S['tm'].children]; [_h(o) for o in S['cd'].children]; [_h(o,False) for o in S['cn'].children]; k=ease(t/2.5); aim(S['cam'],(.10,-4.5+.30*k,1.70),(.10,.2,1.56),(.1,0,1.45)); u,n=S['u'],S['n']; u.reach(-1,(-.34,-.28,1.40+.10*sn(t*5)),bend=(.16,.03,-.08)); u.reach(1,(.33,-.34,1.02+.03*abs(sn(t*6))),bend=(.16,.03,-.08)); u.head(yaw=-14+7*sn(t*2.1),pitch=-4+4*sn(t*8),roll=5*sn(t*2.7)); mv(u,t,.04); u.body.location=(0,0,.02*abs(sn(t*6))); n.reach(-1,(-.25,-.34,1.0),bend=(.13,.05,-.10)); n.reach(1,(.25,-.16,.93),bend=(.13,.05,-.07)); n.head(yaw=24,pitch=2,roll=2*sn(t*2)); n.eyes_mix('flat','flat',0,shift=(5,2),blink=blink(t,.7,1.9)); S['v'].head(yaw=10,pitch=2)
def icB(S,t):
    icA(S,2.4); [_h(o) for o in S['cn'].children]; [_h(o,False) for o in S['tm'].children]; [_h(o,False) for o in S['cd'].children]; k=ease(t/1.6); aim(S['cam'],(-.06,-3.85+.25*k,1.66),(-.06,.2,1.56),(0,.3,1.45)); u,n=S['u'],S['n']; q=back(seg(t,.0,.22)); S['tm'].location=(-.02+.010*sn(t*60)*math.exp(-5*t),.78,lerp(.85,1.17,q)); [S['v'].reach(sd,(sd*.24,-1.0,.98),bend=(.16,0,-.10)) for sd in(-1,1)]; u.root.rotation_euler=(0,0,R(-4)); u.reach(-1,(-.24,-.30,1.02),bend=(.17,.05,-.10)); u.head(yaw=-26,pitch=4,roll=-6); u.mouth.scale=(.045,.02,.045); u.body.location=(0,0,0); z=seg(t,.55,.8); n.head(yaw=lerp(24,-2,z),pitch=lerp(6,3,z),roll=-7*z); n.eyes_mix('flat','happy',z,shift=(lerp(5,0,z),3)); S['cam'].data.dof.aperture_fstop=5.6
# ---- domingo: la credencial
def bdg_b():
    S=reset(); fl('#5B6B8A'); box((0,2.6,2.3),(8,.1,4.8),mat('bdw','#8C3FB0',.9),r=0); window(-.80,2.53,2.30,1.15,1.15,'#FFB36B',1.05,city='#9C5A6E',frame='#FFFFFF'); box((.95,2.5,1.75),(.95,.25,1.5),mat('bcs','#7A4A2A',.6),r=.02); [box((.62+.10*i,2.36,1.38+.48*j),(.085,.10,.34+.05*((i*3+j)%3)),mat('bo%d'%((i+j)%4),('#EE0000','#1556D6','#F2B632','#1FA39A')[(i+j)%4],.6),r=.005) for i in range(7) for j in range(3)]
    b=S['b']=folk((.50,.42,0),-12,'#2B3042','#8E8A86','#EDBE9B','bos','open'); ball((0,-.055,1.07),(.085,.150,.17),mat('shw','#FFFFFF',.7),b.body); ball((0,-.190,1.19),(.030,.022,.026),mat('tie','#EE0000',.6),b.body); ball((0,-.185,1.06),(.030,.036,.12),mat('tie'),b.body)
    d=mat('dsk','#A9724A',.4,coat=.4); box((.18,-.42,.76),(2.0,.62,.07),d,r=.02); box((.18,-.42,.38),(1.85,.5,.70),mat('dsk2','#7A4A2A',.5,coat=.3),r=.02); S['np']=box((.50,-.68,.85),(.50,.06,.13),mat('npl','#F2B632',.25,metal=.8),r=.01); S['nt']=text('THE BOSS',.115,K_(),(.50,-.715,.85),font=FT,ext=.0004); cyl((.0,-.50,.87),.055,.06,.15,mat('mug','#FFFFFF',.35,coat=.5))
    n=S['n']=nx((-.50,-.02,0),12); G=S['bd']=empty((0,-.05,-.02),n.hand[1]); box((0,0,0),(.25,.012,.34),mat('bgc','#FFFFFF',.4,coat=.5),G,r=.015); box((0,-.008,.125),(.25,.004,.09),mat('bgh','#F35600',.6),G,r=0); text('EMPLOYEE',.066,WT(),(0,-.012,.125),parent=G,font=FT,ext=.0003); ball((0,-.010,.015),(.055,.008,.060),mat('helmet'),G); [box((sd*.022,-.020,.02),(.026,.004,.008),mat('glow'),G,r=0) for sd in(-1,1)]; text('NOX',.090,K_(),(0,-.010,-.105),parent=G,font=FT,ext=.0003); tube([(-.05,0,.17),(-.10,0,.30),(.0,.02,.40),(.10,0,.30),(.05,0,.17)],.010,mat('lny','#1556D6',.7),G)
    S['ph']=ph(n.hand[-1],s=1.15); warm(1.05); area((0,1.0,3.5),(0,2.4,1.6),60,1.6,'#FFF6E8'); S['cam']=camera(42,3.2); return S
def bdA(S,t):
    _h(S['np']); _h(S['nt']); k=ease(t/3.4); aim(S['cam'],(-.05,-3.75+.4*k,1.70),(-.05,0,1.42),(-.5,-.2,1.4)); n,b=S['n'],S['b']; [_h(o) for o in S['bd'].children]; n.reach(-1,(-.24,-.40,1.14),bend=(.16,.05,-.10),rot=(R(6),0,R(8))); n.reach(1,(.25,-.16,.93),bend=(.13,.05,-.07)); n.head(yaw=-12+3*sn(t*2.2),pitch=6,roll=-5+2*sn(t*2)); n.eyes_mix('line','happy',seg(t,.5,.7),shift=(-2,2),blink=blink(t,.25)); rest(b); b.head(yaw=-14,pitch=2); b.mouth.scale=(.05,.02,.012)
def bdB(S,t):
    _h(S['np'],False); _h(S['nt'],False); k=ease(t/1.7); aim(S['cam'],(0,-3.95+.25*k,1.72),(0,.1,1.42),(0,-.1,1.35)); n,b=S['n'],S['b']; [_h(o,False) for o in S['bd'].children]; u=back(seg(t,.05,.35)); n.reach(1,(lerp(.25,.26,u),lerp(-.2,-.46,u),lerp(.95,1.28,u)),bend=(.15,.05,-.10),rot=(0,0,R(-12))); S['bd'].rotation_euler=(0,R(9*sn(t*9)*math.exp(-2*t)),0); n.reach(-1,(-.25,-.28,1.0),bend=(.13,.05,-.10)); n.head(yaw=8,pitch=2,roll=-7); n.eyes_mix('happy','happy',0,shift=(1,4)); q=back(seg(t,.35,.6)); b.reach(1,(lerp(.25,.20,q),lerp(-.16,-.17,q),lerp(.93,1.60,q)),bend=(.24,.02,-.04),rot=(0,R(-40),0)); b.reach(-1,(lerp(-.25,-.20,q),lerp(-.16,-.17,q),lerp(.93,1.60,q)),bend=(.24,.02,-.04),rot=(0,R(40),0)); b.head(yaw=-16,pitch=-3*q,roll=4*q); b.mouth.scale=(.05,.02,lerp(.012,.06,q))
def ctaQ_b():
    S=ctaD_b(); S['tx'].data.size*=.88
    return S
def ctaQ(S,t): ctaD(S,t); S['tx'].data.body='PLANNER'[:max(0,min(7,int((t-.22)/.055)))]
P3={'ctaQ':(ctaQ_b,ctaQ),'mkA':(mkt_b,mkA),'mnA':(lambda:mkt_b('mon'),mnA),'mnB':(lambda:mkt_b('mon'),mnB),'cfA':(caf_b,cfA),'scP':(scP_b,dscr),'cfB':(caf_b,cfB),'hwA':(hou_b,hwA),'hwB':(hou_b,hwB),'hmA':(ham_b,hmA),'gmA':(gma_b,gmA),'gmB':(gma_b,gmB),'icA':(ice_b,icA),'icB':(ice_b,icB),'bdA':(bdg_b,bdA),'bdB':(bdg_b,bdB),'j3A':(jan3_b,j3A)}
P3={k:(_gl(b),p) for k,(b,p) in P3.items()}
def _nl(b):
    def g():
        S=b()
        for o in bpy.data.objects:
            if o.type=='LIGHT': o.visible_camera=False
        return S
    return g
P3={k:(_nl(b),p) for k,(b,p) in P3.items()}

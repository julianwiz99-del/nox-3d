"""Escenas del reel 'gym ADS' (lunes 28): fiesta de fin de año. Cada toma = (build, pose)."""
from scenes import *
from nox3d import _bm
import bmesh
FT=FONT; sn=math.sin; cs=math.cos
def glass(P,loc=(0,0,0),drink='#FFC24A'):
    G=empty(loc,P); cyl((0,0,.0),.030,.030,.006,mat('gl','#DDEBF5',.08,alpha=.5,coat=.8),G,bev=0); tube([(0,0,0),(0,0,.09)],.005,mat('gl'),G); cyl((0,0,.155),.024,.036,.13,mat('dr'+drink,drink,.15,coat=.8,emit=.18),G,bev=.004); return G
def bell(P,loc=(0,0,0),rot=(0,0,0),s=1,c='#17181C'):
    D=empty(loc,P); D.rotation_euler=rot; D.scale=(s,)*3; cyl((0,0,0),.017,.017,.16,mat('chr','#DADDE2',.18,metal=1),D,rot=(0,R(90),0),bev=.002)
    for sd in(-1,1): cyl((sd*.115,0,0),.070,.070,.075,mat('bell'+c,c,.45,coat=.4),D,rot=(0,R(90),0),bev=.012,n=6); cyl((sd*.155,0,0),.034,.034,.008,mat('bor','#FF8A1F',.4,coat=.3),D,rot=(0,R(90),0),bev=.002)
    return D
def gymguy(loc,rot,mouth='flat'):
    g=Doll(loc,rot,False,skin='#D99A6C',top='#EE0000',hair='#1F1510',tag='gym',mouth=mouth); g.torso.scale=(.315,.205,.30); g.torso.location=(0,0,1.03); [setattr(o,'scale',(.215,.165,.17)) for o in g.body.children if o.type=='MESH' and abs(o.location.z-.80)<.001]; g.stand('#23252C','#F2F2F2')
    for sd in(-1,1): g.arm[sd].data.materials[0]=g.K; g.arm[sd].data.bevel_depth=.092; g.hand[sd].scale=(1.15,)*3; ball((sd*.23,0,1.17),(.105,.10,.10),g.K,g.body)
    text('GYM',.13,mat('wtx','#FFFFFF',.6,emit=.3),(0,-.214,1.0),(R(84),0,0),g.body,FT); ball((0,-.10,.075),(.17,.13,.09),mat('hairgym','#1F1510',.7),g.headp) if False else None; return g
def lights_(y,z,n=11,w=3.6,sag=.22,seed=1):
    pts=[(-w/2+w*i/(n-1),y,z-sag*(1-(2*i/(n-1)-1)**2)) for i in range(n)]; tube(pts,.006,mat('wire','#1B1B22',.7))
    cols=['#FFB347','#FF7A10','#FFD98A','#FF5A5A']
    for i,p in enumerate(pts): ball((p[0],p[1]-.01,p[2]-.05),(.034,.034,.046),mat('bulb%d'%(i%4),cols[(i+seed)%4],.5,emit=1.25),seg_=20)
def confetti(n=60,box_=(1.8,2.6,2.6),c=(0,.6,1.7),seed=5):
    random.seed(seed); out=[]; cols=['#FF8A1F','#FFD23F','#EE0000','#F7F4EE','#57B8FF']
    for i in range(n):
        o=box((c[0]+random.uniform(-.5,.5)*box_[0],c[1]+random.uniform(-.5,.5)*box_[1],c[2]+random.uniform(-.5,.5)*box_[2]),(.028,.004,.018),mat('cf%d'%(i%5),cols[i%5],.5,emit=.35),r=0,rot=[random.uniform(0,6.28) for _ in range(3)]); out.append((o,random.random()*6.28,o.location.copy()))
    return out
def fall(C,t,v=.35,H=2.6,z0=.4):
    for o,p,l in C: o.location=(l.x+.05*sn(t*1.7+p),l.y,z0+((l.z-z0-v*t*(.8+.4*sn(p)))%H)); o.rotation_euler=(p+t*3,p*2+t*2,p)
def clock(x,y,z,r=.30,mn=58.7):
    C=empty((x,y,z)); cyl((0,0,0),r,r,.06,mat('ckf','#FF8A1F',.35,coat=.6),C,rot=(R(90),0,0)); cyl((0,-.034,0),r*.87,r*.87,.012,mat('ckw','#FFF8EC',.5,emit=.35),C,rot=(R(90),0,0),bev=0)
    for i in range(12): a=R(30*i); box((r*.74*sn(a),-.043,r*.74*cs(a)),(.012,.004,.045 if i%3==0 else .022),mat('blk2','#15161A',.6),C,r=0,rot=(0,a,0))
    def hand_(l,w,a,m): H=empty((0,-.048,0),C); box((0,0,l/2),(w,.006,l),m,H,r=.002); H.rotation_euler=(0,a,0); return H
    h=hand_(r*.45,.022,R(-1),mat('blk2')); m=hand_(r*.68,.015,R(mn*6),mat('blk2')); s=hand_(r*.70,.007,0,mat('red','#EE0000',.5,emit=.3)); return m,s
def room(S,door=False):
    W=mat('pw','#3B2A5E',.85); box((0,3.0,2.3),(9,.1,5),W,r=0); box((0,0,-.05),(10,10,.1),mat('pf','#8A5230',.32,coat=.35),r=0); box((0,2.94,.09),(9,.04,.18),mat('pz','#F0E4D2',.5),r=.01)
    lights_(2.6,3.05,13,4.6,.30,1); lights_(1.7,3.35,13,4.4,.26,2)
def plight(S):
    world('#6B5AA8',.38); area((-2.0,-2.4,2.9),(0,0,1.2),95,1.2,'#FFE0B8'); area((2.1,-1.8,2.0),(0,0,1.2),48,1.1,'#FF8A3A'); area((1.5,1.9,2.9),(0,.1,1.4),110,.7,'#FF9A4A'); area((-1.6,1.9,2.9),(0,.1,1.4),110,.7,'#7E8BFF'); area((0,1.2,3.6),(0,2.9,1.8),90,1.6,'#FFB463')
def table(x,y,h=.98,r=.36):
    cyl((x,y,h),r,r,.045,mat('tb','#F7EBD8',.4,coat=.3),n=64); cyl((x,y,h/2),.045,.045,h,mat('brass','#B98A46',.3,metal=.8)); cyl((x,y,.02),.20,.20,.03,mat('brass'))
def friend(loc,rot,top,hair,skin,tag,mouth='open',bun=False,cap=None,drink='#FFC24A',hold=1):
    d=Doll(loc,R(rot),False,skin=skin,top=top,hair=hair,tag=tag,mouth=mouth,bun=bun,cap=cap); d.stand('#33405C' if bun else '#2C2F3A'); d.hs=hold; glass(d.hand[hold],(0,-.03,.02),drink); return d
def chat(d,t,p=0):
    b=sn(t*3+p); d.reach(d.hs,(d.hs*.20,-.30,1.12+.02*b),bend=(.15,.05,-.12)); d.reach(-d.hs,(-d.hs*.30,-.22,1.10+.10*sn(t*4+p)),bend=(.14,.04,-.10)); d.head(yaw=8*sn(t*1.3+p),pitch=-3+3*sn(t*5+p),roll=5*b); d.body.location=(0,0,.015*abs(sn(t*5+p)))
    if d.mouth: d.mouth.scale=(.05,.02,.025+.028*abs(sn(t*8+p)))
# 1. gancho
def party_b():
    S=reset(); room(S); S['ck']=clock(-.62,2.90,2.42,.34); S['ckp']=S['ck'][0].parent; window(.85,2.93,2.0,1.15,1.35,'#1B2B66',1.0,stars=22,city='#121B40')
    n=S['n']=Doll(font=FT,tag='nox'); n.stand('#4C5670'); S['ph']=phone(n.hand[-1],(0,-.055,.06),(R(-18),0,0)); S['gl']=glass(n.hand[1],(0,-.03,.02),'#FF9A2A')
    S['fr']=[friend((-.86,.95,0),42,'#1FA39A','#4A2C1C','#F0C3A0','a',bun=True,hold=-1),friend((-.36,1.75,0),24,'#3D7BE0','#23201F','#B97A50','b'),friend((.88,1.05,0),-40,'#F2B632','#7A4A22','#E8B48E','c'),friend((.42,1.95,0),-20,'#D9486E','#2A1A14','#F0C3A0','d',bun=True,hold=-1)]
    S['cf']=confetti(46); plight(S); S['pl']=area((-.26,-.62,1.0),(-.05,-.1,1.5),4,.25,'#FF8A1F'); S['cam']=camera(44,2.0); return S
def party(S,t):
    S['ckp'].location=(-.62,2.90 if S.get('bp') else 9,2.42)
    k=ease(t/4); aim(S['cam'],(.05-.05*k,-3.85+.45*k,1.60),(0,0,1.56),(0,-.25,1.5)); n=S['n']; br=sn(t*2.6); S['ck'][1].rotation_euler=(0,R(t*6),0)
    n.reach(1,(.36,-.24,1.30+.02*br),bend=(.17,.05,-.14),rot=(0,R(-6),0)); n.reach(-1,(-.20,-.37,1.06+.006*br),bend=(.13,.05,-.12),rot=(R(12),0,R(14))); n.head(yaw=4*sn(t*1.5),pitch=4,roll=-6+2*br); w=seg(t,2.3,2.4)-seg(t,2.6,2.7); n.eyes_mix('happy','closed',w,shift=(0,4)); n.body.rotation_euler=(0,R(1.5*br),0)
    for i,d in enumerate(S['fr']): chat(d,t,i*1.9)
    fall(S['cf'],t); S['pl'].data.energy=4+4*max(0,sn(t*5))
# 2. el tipo de la puerta
def door_b():
    S=reset(); room(S); box((.12,2.93,1.12),(1.18,.09,2.30),mat('df','#F4E7D3',.45,coat=.2),r=.03); box((.12,2.88,1.08),(.98,.05,2.12),mat('dr','#C8551B',.45,coat=.3),r=.03)
    for z in(.62,1.55): box((.12,2.85,z),(.66,.03,.62),mat('dr2','#A84312',.5),r=.03)
    ball((.50,2.80,1.05),.04,mat('brass','#B98A46',.3,metal=.8)); S['g']=g=gymguy((.12,1.75,0),R(-4)); S['bl']=bell(g.hand[1],(0,-.03,0),(0,0,0),1.15); S['ph']=phone(g.hand[-1],(0,-.06,.05),(R(-18),0,0),.35,'scrg')
    n=S['n']=Doll((-.50,-.35,0),R(150),font=FT,tag='nox'); n.stand('#4C5670'); S['fr']=[friend((1.05,2.0,0),-60,'#1FA39A','#4A2C1C','#F0C3A0','a',bun=True,hold=-1)]
    S['cf']=confetti(26,c=(0,1.4,1.8)); plight(S); area((.1,.2,2.6),(.12,1.75,1.3),70,.6,'#FFE8C8'); S['cam']=camera(50,2.2); return S
def door(S,t):
    k=ease(t/4); aim(S['cam'],(.05+.05*k,-2.35+.75*k,1.58),(.08,1.75,1.34),(.12,1.6,1.5)); g=S['g']; br=sn(t*2.3); g.reach(1,(.36,-.20,.93+.10*max(0,sn(t*2.2))),bend=(.14,.05,-.05)); g.reach(-1,(-.20,-.38,1.12),bend=(.17,.05,-.14),rot=(R(12),0,R(12))); g.head(yaw=-10+3*br,pitch=15,roll=4+2*br)
    n=S['n']; n.reach(1,(.24,-.18,.95),bend=(.13,.05,-.08)); n.reach(-1,(-.24,-.18,.95),bend=(.13,.05,-.08)); n.head(yaw=6,pitch=0); chat(S['fr'][0],t); fall(S['cf'],t)
# 3. ella se filma
def film_b():
    S=reset(); box((0,2.2,2.3),(7,.1,5),mat('fw','#F3B61F',.9),r=0); box((0,0,-.05),(9,9,.1),mat('ff','#D99A1C',.7),r=0); k=S['k']=Doll((.12,.55,0),R(-6),False,skin='#F2C6A4',top='#8E3B2B',hair='#6B4528',tag='kel',mouth='open'); k.stand('#3A4A6B'); hh=mat('hairkel'); [tube([(sd*.20,.02,.42),(sd*.265,.02,.22),(sd*.25,-.02,.02),(sd*.20,-.06,-.12)],.062,hh,k.headp,radii=[.9,1.1,1.1,.5]) for sd in(-1,1)]; box((0,-.03,.02),(.10,.08,.15),mat('pbx','#F7F4EE',.5),k.hand[-1],r=.01); box((0,-.072,.02),(.07,.004,.05),mat('pbo','#FF8A1F',.5),k.hand[-1],r=0)
    for a in(0,120,240): tube([(-.42+.26*cs(R(a)),-.62+.26*sn(R(a)),0),(-.42,-.62,1.05)],.014,mat('blk','#15161A',.5))
    C=empty((-.42,-.62,1.18)); C.rotation_euler=(0,0,R(-22)); box((0,0,0),(.24,.16,.17),mat('cam','#1B1C21',.4,coat=.3),C,r=.02); cyl((0,.13,0),.062,.070,.13,mat('lens','#0D0E12',.2,coat=.8),C,rot=(R(-90),0,0)); box((0,-.084,.0),(.17,.006,.11),mat('cscr','#FFD9A0',.4,emit=.7),C,r=0); ball((.09,0,.10),.014,mat('red','#EE0000',.5,emit=1.2),C)
    for x,y in((-.98,1.15),(1.02,1.0)): tube([(x,y,0),(x,y,1.75)],.018,mat('blk')); box((x,y-.05,1.95),(.52,.10,.66),mat('sbx','#22242B',.6),r=.03,rot=(0,0,R(20 if x<0 else -20))); box((x+(.035 if x<0 else -.035),y-.115,1.95),(.45,.02,.58),mat('sbl','#FFF7EA',.5,emit=1.1),r=0,rot=(0,0,R(20 if x<0 else -20)))
    world('#FFF0CF',.55); area((-2,-2,2.8),(0,.4,1.2),85,1.2,'#FFF4E2'); area((2,-1.2,2.2),(0,.4,1.2),45,1,'#FFD9A0'); area((0,1.6,3),(.1,.5,1.5),50,.7,'#FFFFFF'); S['cam']=camera(44,3); return S
def film(S,t):
    q=ease(t/3); aim(S['cam'],(-.10+.1*q,-3.35+.2*q,1.62),(-.02,.3,1.28),(.1,.4,1.5)); k=S['k']; b=sn(t*4); k.reach(-1,(-.26,-.36,1.22+.03*b),bend=(.15,.04,-.10)); k.reach(1,(.34,-.24,1.24+.07*sn(t*5)),bend=(.14,.04,-.10)); k.head(yaw=-8+4*sn(t*2),pitch=2*b,roll=5*sn(t*2.4)); k.mouth.scale=(.05,.02,.02+.03*abs(sn(t*9)))
# 4. laptop en la barra
def lap_b():
    S=reset(); room(S); cyl((0,-.10,.98),.62,.62,.05,mat('tb','#F7EBD8',.4,coat=.3),n=72); cyl((0,-.1,.5),.05,.05,.95,mat('brass','#B98A46',.3,metal=.8)); S['L'],S['H'],S['sc']=laptop((0,-.12,1.005),0,108,.9); glass(None,(.36,-.05,1.008),'#FF9A2A'); glass(None,(-.38,.10,1.008))
    S['fr']=[friend((-.70,1.5,0),30,'#1FA39A','#4A2C1C','#F0C3A0','a',bun=True,hold=-1),friend((.72,1.6,0),-30,'#F2B632','#7A4A22','#E8B48E','c')]; S['cf']=confetti(26,c=(0,1.5,1.7)); plight(S); S['cam']=camera(48,2.6); return S
def lap(S,t):
    k=ease(t/4); aim(S['cam'],(.01,-1.06+.08*k,1.27),(0,.0,1.150),(0,.02,1.14)); [chat(d,t,i*2) for i,d in enumerate(S['fr'])]; fall(S['cf'],t)
# 5. el anuncio (la mancuerna, también es el contenido del celular)
def ad_b():
    S=reset(); box((0,2.4,2),(8,.1,5),mat('gw','#1B1D24',.9),r=0); box((0,0,-.05),(8,8,.1),mat('gf','#101116',.35,coat=.4),r=0); box((0,0,.40),(1.3,.46,.13),mat('bn','#23252D',.5,coat=.4),r=.05); box((0,0,.17),(.9,.10,.34),mat('bnl','#8A8F96',.3,metal=.8),r=.02); S['b']=bell(None,(0,-.02,.60),(0,0,R(24)),1.9)
    for i in range(5): box((-1.0+i*.5,2.30,1.75),(.06,.03,1.2),mat('neo','#FF6A00',.5,emit=1.1),r=0,rot=(0,R(24),0))
    world('#2A3050',.25); area((-1.3,-1.2,1.9),(0,0,.6),55,.5,'#FFD2A0'); area((1.4,.8,1.3),(0,0,.6),70,.5,'#FF6A1A'); area((-1.2,1.0,1.2),(0,0,.6),40,.5,'#5C7DFF'); S['cam']=camera(52,2.0); return S
def ad(S,t): k=ease(t/3); aim(S['cam'],(-.35+.5*k,-2.0+.25*k,1.02),(0,0,.62),(0,-.15,.62)); S['b'].rotation_euler=(0,0,R(24+20*t))
def ph_b():
    S=party_b(); n=S['n']; S['ph'].hide_render=True
    for c in S['ph'].children: c.hide_render=True
    P=S['bp']=empty((0,0,0),n.hand[-1]); box((0,0,0),(.236,.018,.488),mat('ph','#101114',.25,metal=.4,coat=.5),P,r=.022); S['sc']=box((0,-.0100,0),(.218,.001,.470),mat('scrb','#22242B',.4,emit=.5),P,r=0); P.location=(.02,-.075,.10); return S
def phv(S,t):
    party(S,t); n=S['n']; b=sn(t*2.2); n.reach(-1,(-.05,-.62,.90+.006*b),bend=(.20,.06,-.14)); n.hand[-1].rotation_euler=(0,0,0); aim(S['cam'],(.02,-2.25+.08*ease(t/3),1.50),(.0,-.2,1.33),(0,-.60,1.15)); n.head(yaw=-3,pitch=12,roll=-7); n.eyes_mix('happy','happy',0,shift=(0,2))
# 6. le llega el mensaje
def yes_b():
    S=door_b(); S['n'].root.location=(-.66,2.05,0); S['n'].root.rotation_euler=(0,0,R(26)); m=mat('mouthg','#3B1418',.6); g=S['g']; g.root.location=(.20,1.35,0); S['o']=ball(g.surf(0,-30,.98),(.055,.02,.05),m,g.headp); S['pl']=area((.02,.75,1.05),(.18,1.2,1.5),2.5,.2,'#FFC98A'); mat('scrg').node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=.7; return S
def yes(S,t):
    k=ease(t/3); aim(S['cam'],(-.08,-1.55+.2*k,1.62),(-.06,1.4,1.40),(.18,1.2,1.5)); g=S['g']; b=sn(t*3); g.reach(-1,(-.14,-.42,1.10),bend=(.20,.05,-.14),rot=(R(12),0,R(6))); g.reach(1,(.38,-.16,1.02),bend=(.16,.05,-.06)); g.head(yaw=-6,pitch=15,roll=3+2*b); n=S['n']; n.reach(1,(.30,-.26,1.36),bend=(.16,.05,-.14)); n.reach(-1,(-.24,-.18,.95),bend=(.13,.05,-.08)); n.head(yaw=8,pitch=3,roll=-6+2*b); n.eyes_mix('happy','happy',0,shift=(5,4)); S['fr'][0].root.location=(60,0,0); fall(S['cf'],t)
# 7. la casa de los viejos
def home_b():
    S=reset(); box((0,0,-.05),(40,40,.1),mat('gr','#7DBB57',.95),r=0); box((0,1.2,.004),(1.1,7,.02),mat('pth','#E6D8C0',.9),r=0); box((0,4.0,2.4),(9,1.6,4.8),mat('hw','#FFF1DC',.8),r=.03)
    o=_bm(lambda b:bmesh.ops.create_cone(b,cap_ends=True,segments=4,radius1=3.75,radius2=.4,depth=1.5),'rf'); o.location=(0,4.0,6.2); o.rotation_euler=(0,0,R(45)); link(o,mat('rf','#C8551B',.7),smooth=False)
    box((0,3.17,1.10),(.95,.08,2.10),mat('hd','#2F6E66',.45,coat=.3),r=.03); ball((.34,3.10,1.05),.04,mat('brass','#B98A46',.3,metal=.8))
    for x in(-1.35,1.35): window(x,3.18,1.65,.85,1.0,'#BFE3FF',.7,frame='#FFFFFF')
    for x in(-1.9,-1.0,1.0,1.9): ball((x,2.95,.28),(.42,.32,.36),mat('bsh','#4E9A45',.9))
    n=S['n']=Doll((-.62,.25,0),R(34),font=FT,tag='nox'); n.stand('#4C5670'); S['m']=m=Doll((.26,.62,0),R(-22),False,skin='#F0C3A0',top='#D9486E',hair='#CFCBC6',tag='mom',mouth='open',bun=True); m.stand('#6B5A86','#F2F2F2'); S['d']=d=Doll((.92,.95,0),R(-34),False,skin='#E8B48E',top='#3D7BE0',hair='#B9B4AE',tag='dad',mouth='smile'); d.stand('#4A4238','#5A3A24')
    K=S['key']=empty((0,-.05,-.07),n.hand[1]); g=mat('gold','#FFC21A',.25,metal=.8,emit=.15); tube([(.045*cs(R(a)),0,.045*sn(R(a))) for a in range(0,361,40)],.010,g,K); box((0,0,-.115),(.018,.012,.15),g,K,r=.003); box((.022,0,-.17),(.03,.012,.018),g,K,r=.002); box((.022,0,-.135),(.03,.012,.018),g,K,r=.002)
    world('#BFE3FF',.8); area((-3,-3,5),(0,.5,1),420,1.2,'#FFF0D2'); area((3,-2.5,2.6),(0,.5,1),70,2,'#FFD9A8'); area((0,2.6,4),(0,.5,1.4),90,1,'#FFFFFF'); S['cam']=camera(42,3.2); return S
def home(S,t):
    k=ease(t/3); aim(S['cam'],(.10,-3.75+.3*k,1.72),(.10,.6,1.44),(-.1,.3,1.5)); b=sn(t*2.4); n=S['n']; n.reach(1,(.30,-.44,1.20+.02*b),bend=(.14,.05,-.10)); n.reach(-1,(-.24,-.18,.95),bend=(.13,.05,-.08)); n.head(yaw=22,pitch=2,roll=-5+2*b); n.eyes_mix('happy','happy',0,shift=(4,4)); m=S['m']; m.reach(1,(.12,-.30,1.42),bend=(.20,.04,-.10)); m.reach(-1,(-.12,-.30,1.42),bend=(.20,.04,-.10)); m.head(yaw=-14,pitch=-4,roll=4*b); d=S['d']; d.reach(-1,(-.34,-.12,1.16),bend=(.10,.04,-.08)); d.reach(1,(.26,-.12,.95),bend=(.12,.05,-.08)); d.head(yaw=-10,pitch=0,roll=-4)
# 8. febrero: otro cobró
def feb_b():
    S=reset(); box((0,3.2,2.3),(9,.1,5),mat('gw2','#5E6B7D',.9),r=0); box((0,0,-.05),(10,10,.1),mat('gf2','#3A404B',.5,coat=.2),r=0); text('GYM',.62,mat('neo2','#EE0000',.5,emit=1.0),(0,3.08,2.62),font=FT,ext=.03)
    S['r']=[]; cols=['#8E939C','#6F7A88','#A3A7AE','#7B8089']
    for i,x in enumerate((-1.25,-.42,.42,1.25)):
        box((x,2.0,.10),(.52,1.1,.14),mat('tm','#1D1F25',.5),r=.03); 
        for sd in(-1,1): tube([(x+sd*.24,1.55,.1),(x+sd*.24,1.45,1.02)],.02,mat('chr','#DADDE2',.18,metal=1))
        box((x,1.44,1.06),(.54,.07,.22),mat('tmc','#22252D',.4),r=.02); d=Doll((x,2.05,.12),0,False,skin='#C9CCD1',top=cols[i],hair='#4C5058',tag='rn%d'%i,mouth='open'); d.stand('#4A4F5A','#C9CCD1'); S['r'].append(d)
    S['g']=gymguy((.42,.25,0),R(-26),'smile'); s=S['s']=Doll((-.44,.15,0),R(30),False,skin='#F0C3A0',top='#2B2F3A',hair='#8A5A2B',tag='riv',mouth='smile',shades=True); s.stand('#23262F','#15161A'); C=S['ck']=empty((0,-.05,.02),S['g'].hand[-1]); box((-.06,0,0),(.46,.008,.22),mat('chk','#EAF7E4',.6,emit=.15),C,r=.004); text('$1,000',.105,mat('cht','#1E8A3E',.6),(-.10,-.008,.035),parent=C,font=FT,ext=.001)
    world('#A9BBD6',.60); area((-2,-2.2,3),(0,.2,1.2),70,1.2,'#DCE8FF'); area((2,-1.5,2.2),(0,.2,1.2),35,1,'#BFD0F0'); area((0,2.4,3.4),(0,.3,1.4),90,1,'#9DB8E8'); S['cam']=camera(42,2.6); return S
def feb(S,t):
    k=ease(t/3); aim(S['cam'],(0,-3.35+.25*k,1.66),(0,.4,1.42),(0,.1,1.4)); b=sn(t*2.4); g=S['g']; g.reach(-1,(-.24,-.42,1.13+.01*b),bend=(.16,.05,-.10)); g.reach(1,(.36,-.14,.95),bend=(.14,.05,-.06)); g.head(yaw=-12,pitch=5,roll=2*b); s=S['s']; s.reach(1,(.30,-.40,1.10+.01*b),bend=(.14,.05,-.10)); s.reach(-1,(-.24,-.16,.95),bend=(.13,.05,-.08)); s.head(yaw=14,pitch=2,roll=-4)
    for i,d in enumerate(S['r']): w=t*11+i*1.7+.01; d.stand('#4A4F5A','#C9CCD1',walk=w,amp=.16); d.reach(1,(.26,-.16+.12*sn(w),1.08),bend=(.10,.05,-.04)); d.reach(-1,(-.26,-.16-.12*sn(w),1.08),bend=(.10,.05,-.04)); d.body.location=(0,0,.03*abs(sn(w)))
# 9. medianoche en la terraza
def burst(c,r,col,seed,n=26):
    random.seed(seed); B=empty(c); m=mat('fw'+col,col,.5,emit=1.4)
    for i in range(n):
        a=6.283*i/n+random.uniform(-.1,.1); q=r*random.uniform(.72,1.0); tube([(q*.35*cs(a),0,q*.35*sn(a)),(q*.7*cs(a),0,q*.7*sn(a)),(q*cs(a),0,q*sn(a)-.06*r)],.016*r,m,B,radii=[.3,.8,1.3]); ball((q*cs(a),0,q*sn(a)-.06*r),.036*r,m,B,seg_=12)
    return B
def mid_b():
    S=reset(); box((0,9,4),(30,.1,14),mat('ns','#141B4A',.95,emit=.85),r=0); box((0,0,-.05),(12,5,.1),mat('tf','#7A4A34',.5,coat=.2),r=0); random.seed(8)
    for i in range(16):
        h=1.0+2.0*random.random(); x=-5+i*.66; box((x,7.2,h/2),(.58,.5,h),mat('cty','#0E1433',.9),r=0)
        for j in range(int(h/.28)):
            for q in(-.15,.02,.18):
                if random.random()<.55: box((x+q,6.94,.2+j*.27),(.08,.01,.12),mat('cw','#FFC46B',.5,emit=1.0),r=0)
    for x in(-2,-1,0,1,2): tube([(x,1.9,0),(x,1.9,.95)],.02,mat('chr','#DADDE2',.18,metal=1))
    tube([(-2.6,1.9,.96),(0,1.9,.96),(2.6,1.9,.96)],.028,mat('chr')); lights_(1.6,2.75,13,4.2,.34,1)
    S['bu']=[burst((-1.25,6.5,4.35),1.35,'#FFB020',1),burst((1.2,6.4,4.75),1.1,'#FF4A3A',2),burst((.05,6.6,3.45),.75,'#6FC4FF',3)]
    n=S['n']=Doll((-.34,0,0),R(8),font=FT,tag='nox'); n.stand('#4C5670'); S['ph']=phone(n.hand[-1],(0,-.055,.06),(R(-10),0,0)); g=S['g']=gymguy((.62,.40,0),R(-16),'smile'); T=ball((0,-.01,.085),(.026,.026,.052),g.K,g.hand[1]); S['cf']=confetti(50,c=(0,.7,1.8))
    world('#5A66B8',.40); area((-2,-2.4,2.8),(0,0,1.2),85,1.2,'#FFDDB0'); area((2.2,-1.6,2),(0,0,1.2),45,1,'#FF8A3A'); area((1.2,1.6,3),(0,0,1.4),110,.7,'#FFB040'); area((-1.4,1.6,3),(0,0,1.4),110,.7,'#7E9BFF'); S['pl']=area((-.62,-.6,1.0),(-.36,-.1,1.5),4,.25,'#FF8A1F'); S['cam']=camera(40,3.2); return S
def mid(S,t):
    k=ease(t/4); aim(S['cam'],(.02,-3.85+.3*k,1.42),(.10,0,1.66),(0,-.1,1.5)); b=sn(t*2.6); n=S['n']; n.reach(-1,(-.22,-.40,1.20+.01*b),bend=(.15,.05,-.13),rot=(R(6),0,R(6))); n.reach(1,(.28,-.16,.96),bend=(.13,.05,-.08)); n.head(yaw=4*sn(t),pitch=1,roll=-6+2*b); n.eyes_mix('happy','happy',0,shift=(0,4)); g=S['g']; g.reach(1,(.34,-.34,1.34+.02*b),bend=(.18,.05,-.14)); g.reach(-1,(-.30,-.14,.95),bend=(.13,.05,-.06)); g.head(yaw=-6,pitch=0,roll=5+2*b); fall(S['cf'],t)
    for i,o in enumerate(S['bu']): u=min(1,((t+.9+i*.5)%1.8)/.9); s=.25+.75*(1-(1-u)**3); o.scale=(s,)*3

# ---- tomas para la version con voz (4 x $250)
def owner(loc,rot,top,skin,hair,tag,mouth='smile',word='GYM'):
    g=Doll(loc,R(rot),False,skin=skin,top=top,hair=hair,tag=tag,mouth=mouth); g.torso.scale=(.315,.205,.30); g.torso.location=(0,0,1.03); [setattr(o,'scale',(.215,.165,.17)) for o in g.body.children if o.type=='MESH' and abs(o.location.z-.80)<.001]
    g.stand('#23252C','#F2F2F2')
    for sd in(-1,1): g.arm[sd].data.materials[0]=g.K; g.arm[sd].data.bevel_depth=.088; ball((sd*.23,0,1.17),(.10,.095,.095),g.K,g.body)
    text(word,.13 if len(word)<4 else .10,mat('wtx','#FFFFFF',.6,emit=.3),(0,-.214,1.0),(R(84),0,0),g.body,FT); g.p=phone(g.hand[-1],(0,-.06,.05),(R(-18),0,0),.6,'scro'+tag); return g
def four_b():
    S=reset(); room(S); S['o']=[owner((-.40,.35,0),14,'#EE0000','#D99A6C','#1F1510','o0'),owner((.42,.30,0),-14,'#3D7BE0','#F0C3A0','#8A5A2B','o1',word='YOGA'),owner((-1.02,1.75,0),24,'#1FA39A','#8A5A3C','#17110E','o2',word='BOX'),owner((1.04,1.70,0),-24,'#F2B632','#E8B48E','#4A2C1C','o3',word='SPA')]
    S['cf']=confetti(40,c=(0,1.0,1.8)); plight(S); area((0,-1.2,3.2),(0,1.0,1.1),70,1.2,'#FFE2BE'); S['cam']=camera(37,3.6); return S
def four(S,t):
    k=ease(t/2.4); aim(S['cam'],(0,-3.55+.35*k,1.98),(0,.9,1.38),(0,.6,1.5)); fall(S['cf'],t)
    for i,g in enumerate(S['o']):
        u=seg(t,.12+.42*i,.34+.42*i); b=sn(t*3+i); g.reach(-1,(lerp(-.24,-.17,u),lerp(-.16,-.36,u),lerp(.92,1.14,u)),bend=(.15,.05,-.12),rot=(R(12),0,R(10))); g.reach(1,(lerp(.28,.33,u),lerp(-.12,-.22,u),lerp(.92,1.44,u)+.02*b),bend=(.15,.05,-.10)); g.head(yaw=-g.root.rotation_euler[2]*40,pitch=lerp(2,-3,u),roll=4*b*u); g.body.location=(0,0,.06*math.exp(-4*max(0,t-.2-.42*i))*abs(sn(max(0,t-.2-.42*i)*13)))
def cal_b():
    S=reset(); room(S); C=empty((.34,2.75,1.70)); box((0,0,0),(2.05,.06,1.98),mat('cb','#FFF8EC',.6,coat=.1),C,r=.04); box((0,-.035,.84),(2.05,.03,.30),mat('ch','#EE0000',.45,coat=.3),C,r=.02); text('JANUARY',.24,mat('wtx','#FFFFFF',.6,emit=.3),(0,-.06,.83),parent=C,font=FT); S['d']=[]
    for i in range(31):
        c,r=(i+4)%7,(i+4)//7; x,z=-.84+.28*c,.52-.262*r; box((x,-.034,z),(.245,.012,.225),mat('cc','#EFE4D2',.7),C,r=.012); q=box((x,-.048,z),(.245,.022,.225),mat('cg','#FF8A1F',.4,coat=.4,emit=.12),C,r=.02); y=text('$',.17,mat('blk2','#15161A',.6),(x,-.064,z),parent=C,font=FT,ext=.002); S['d'].append((q,y))
    n=S['n']=Doll((-.44,.75,0),R(18),font=FT,tag='nox'); n.stand('#4C5670'); S['cf']=confetti(24,c=(0,1.2,1.8)); plight(S); area((.3,.4,2.9),(.3,2.7,1.7),75,1.4,'#FFF1DC'); S['cam']=camera(42,3.4); return S
def cal(S,t):
    k=ease(t/3.3); aim(S['cam'],(-.10+.16*k,-3.0+.40*k,1.66),(.06,1.4,1.52),(.1,1.6,1.6)); f=31*ease((t-.10)/2.3)
    for i,(q,y) in enumerate(S['d']): u=back((f-i)/2.2) if f>i else 0; q.scale=y.scale=(max(.001,u),)*3
    n=S['n']; b=sn(t*2.6); n.reach(1,(.36,-.10+.04*b,1.48),bend=(.16,.05,-.12),rot=(0,R(20),0)); n.reach(-1,(-.24,-.18,.95),bend=(.13,.05,-.08)); n.head(yaw=lerp(46,2,seg(t,1.9,2.2)),pitch=-2,roll=-5+2*b); n.eyes_mix('line','happy',seg(t,1.9,2.2),shift=(4,4)); fall(S['cf'],t)
def film2(S,t):
    film(S,t); q=ease(t/1.6); aim(S['cam'],(.26,-1.85+.18*q,1.62),(.06,.4,1.46),(.1,.3,1.5))
def nope(S,t):
    party(S,t); aim(S['cam'],(.02,-2.15+.12*ease(t/.6),1.60),(0,-.1,1.60),(0,-.3,1.55)); n=S['n']; w=sn(t*15)*(1-seg(t,.42,.55)); n.reach(1,(.31+.07*w,-.34,1.33),bend=(.17,.04,-.16),rot=(0,R(10*w),0)); n.head(yaw=12*w,pitch=3,roll=-4); n.eyes_mix('line','happy',seg(t,.30,.45),shift=(0,3)); [setattr(c,'hide_render',True) for c in S['gl'].children]
def door2(S,t):
    door(S,t+1); k=ease(t/1.6); aim(S['cam'],(.16,-.55+.18*k,1.56),(.12,1.75,1.40),(.12,1.5,1.5)); g=S['g']; g.head(yaw=-10+9*sn(t*5)*(1-seg(t,.9,1.1)),pitch=12,roll=5)
def nofx_b():
    S=party_b(); S['ckp'].location=(-.62,9,2.42); n=S['n']; n.root.location=(0,.45,0); [setattr(c,'hide_render',True) for c in list(S['ph'].children)+list(S['gl'].children)]
    box((0,-.42,.90),(2.4,.62,.07),mat('tb','#F7EBD8',.4,coat=.3),r=.03); box((0,-.40,.43),(2.2,.42,.88),mat('bar','#5B3A7A',.6),r=.03); I=S['it']=[]
    a=empty((-.38,-.50,.935)); box((0,0,.13),(.30,.17,.21),mat('cam','#1B1C21',.4,coat=.3),a,r=.025); cyl((0,-.13,.13),.082,.074,.13,mat('lens','#0D0E12',.2,coat=.8),a,rot=(R(90),0,0)); cyl((0,-.198,.13),.052,.052,.008,mat('lg2','#4B7BC8',.1,coat=1,emit=.2),a,rot=(R(90),0,0)); box((-.06,0,.255),(.10,.10,.05),mat('cam'),a,r=.012); I.append(a)
    a=empty((0,-.50,.935)); a.rotation_euler=(R(-14),0,0); box((0,.04,.17),(.27,.05,.34),mat('fol','#3D7BE0',.55,coat=.2),a,r=.012); box((0,.012,.21),(.19,.008,.11),mat('cb','#FFF8EC',.6),a,r=.004); text('PORTFOLIO',.038,mat('blk2','#15161A',.6),(0,-.004,.21),parent=a,font=FT,ext=.001); I.append(a)
    a=empty((.38,-.50,.935)); box((0,0,.06),(.27,.20,.12),mat('tel','#EE0000',.35,coat=.6),a,r=.04); cyl((0,-.06,.125),.060,.060,.02,mat('cb','#FFF8EC',.5),a,rot=(R(18),0,0)); tube([(-.15,.02,.155),(-.09,.02,.19),(.09,.02,.19),(.15,.02,.155)],.026,mat('tel'),a); [ball((sd*.145,.0,.15),(.045,.05,.038),mat('tel'),a) for sd in(-1,1)]; I.append(a); S['io']=[o.location.copy() for o in I]; S['cam'].data.lens=42; return S
def nofx(S,t):
    party(S,t); aim(S['cam'],(0,-2.95+.12*ease(t/2.8),1.58),(0,-.1,1.30),(0,-.3,1.3)); n=S['n']; T=(.23,1.05,2.23); y=0; r=(0,0); h=[Vector((-.24,-.42,1.02)),Vector((.24,-.42,1.02))]
    for i,(o,l,T0) in enumerate(zip(S['it'],S['io'],T)):
        v=max(0,t-T0-.10); sd=-1 if i==0 else 1; o.location=(l.x+sd*2.6*v,l.y-.5*v,l.z+2.0*v-6.5*v*v); o.rotation_euler=((R(-14) if i==1 else 0)+v*3,sd*v*9,sd*v*5); w=seg(t,T0-.14,T0+.08)-seg(t,T0+.22,T0+.42); y+=w*(-26,0,26)[i]; j=0 if i==0 else 1; h[j]=h[j].lerp(Vector(((-.44,.18,.50)[i],-.72,1.10)),w)
    n.reach(-1,h[0],bend=(.16,.06,-.08)); n.reach(1,h[1],bend=(.16,.06,-.08)); n.head(yaw=y,pitch=8-6*seg(t,2.4,2.6),roll=-3); n.eyes_mix('flat','happy',seg(t,2.5,2.7),shift=(y*.12,2))
def phsend(S,t): phv(S,t+3)
def cash(S,t):
    phv(S,t+5); n=S['n']; b=max(math.exp(-7*(t-q))*abs(sn((t-q)*16)) if t>q else 0 for q in(.06,.9,1.5,2.1)); n.body.location=(0,0,.03*b); n.head(yaw=-3,pitch=8,roll=-7+5*b)
GYM={'g1':(party_b,party),'g2':(door_b,door),'g3':(film_b,film),'g4':(lap_b,lap),'g5a':(ad_b,ad),'g5':(ph_b,phv),'g6':(yes_b,yes),'g7':(home_b,home),'g8':(feb_b,feb),'g9':(mid_b,mid),'four':(four_b,four),'cal':(cal_b,cal),'film2':(film_b,film2),'nope':(party_b,nope),'door2':(door_b,door2),'nofx':(nofx_b,nofx),'phsend':(ph_b,phsend),'cash':(ph_b,cash)}

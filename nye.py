"""Escenas del reel 'Nobody knows, un año' (31 dic). Cada toma = (build, pose)."""
from planner import *
from planner import _gl
import scenes as Z, shots as SH
def sign(loc,w,h,txt,size,c='#1556D6',tc='#FFFFFF',y=-.05):
    B=empty(loc); box((0,0,0),(w,.08,h),mat('sg'+c,c,.8),B,r=.05); text(txt,size,mat('st'+tc,tc,.6,emit=.5),(0,y,0),parent=B,font=FT); return B
# ---- 1. gancho: el sillon en Nochevieja, la familia con gorritos atras
def hat(d,c):
    cyl((0,.02,.62),.13,.005,.26,mat('ph'+c,c,.5,coat=.3),d.headp,bev=0); ball((0,.02,.76),.034,mat('pom','#FFF3C4',.8),d.headp)
def nyA_b():
    S=din_b(); [hat(d,c) for d,c in zip(S['f'],('#FFD23F','#EE0000','#1FA39A','#FF8A1F'))]
    for o in bpy.data.objects:
        if o.type=='MESH' and o.data.materials and o.data.materials[0] and o.data.materials[0].name=='trk': o.hide_render=True
    B=empty((-.78,3.46,2.52)); [text(k,.44,mat('gold2','#FFC21A',.3,metal=.5,emit=.5),(-.36+.24*i,0,0),parent=B,font=FT,ext=.02) for i,k in enumerate('2027')]
    S['cf']=confetti(44,c=(0,1.3,1.8)); return S
def nyA(S,t): dinA(S,t); fall(S['cf'],t)
def nyB(S,t): dinB(S,t); fall(S['cf'],2.4+t)
# ---- 2. enero: fila del DMV
def dmv_b():
    S=reset(); box((0,3.6,2.3),(9,.1,5),mat('dvw','#DCE5E8',.9),r=0); box((0,3.54,.55),(9,.04,1.1),mat('dvz','#6FA3B8',.8),r=0); box((0,0,-.05),(10,10,.1),mat('dvf','#C2B8A6',.35,coat=.3),r=0); sign((-.55,3.0,2.92),1.5,.62,'DMV',.46)
    N=empty((.95,3.0,2.92)); box((0,0,0),(1.25,.08,.62),mat('blk','#17181B',.5),N,r=.04); text('NOW 12',.30,mat('led','#FF3B1A',.6,emit=1.0),(0,-.05,0),parent=N,font=FT)
    for x in(-1.6,0,1.6): box((x,2.9,.55),(1.35,.5,1.1),mat('cnt','#F4F1EA',.5,coat=.2),r=.03); box((x,2.9,1.13),(1.45,.62,.06),mat('tw','#A9724A',.5,coat=.2),r=.02)
    q=(( -.02,.95,-6,'#1FA39A','#23201F','#B97A50','a','flat',{}),(.20,1.75,-4,'#D96F8A','#B9B4B0','#EDBE9B','b','flat',{'bun':True}),(-.98,1.15,14,'#F2B632','#7A4A22','#E8B48E','c','flat',{}),(1.02,.75,-22,'#7F56BE','#4A2C1C','#F0C3A0','d','flat',{'bun':True}))
    S['q']=[folk((x,y,0),r,t,h,s,g,m,**k) for x,y,r,t,h,s,g,m,k in q]
    for x in(-1.35,-.62,.62,1.35): cyl((x,-.05 if abs(x)<1 else .1,.45),.03,.03,.9,mat('chr','#DADDE2',.18,metal=1)); cyl((x,-.05 if abs(x)<1 else .1,.02),.14,.14,.03,mat('chr'))
    for sd in(-1,1): tube([(sd*.62,-.05,.86),(sd*1.0,.02,.74),(sd*1.35,.1,.86)],.026,mat('rope','#EE0000',.8))
    n=S['n']=nx((-.10,-.15,0),6); S['ph']=phone(n.hand[-1],(0,-.055,.06),(R(-18),0,0)); T=empty((0,-.05,.06),n.hand[1]); box((0,0,.05),(.15,.005,.20),mat('tkt','#FFFFFF',.7,emit=.12),T,r=.004); text('97',.12,mat('rdt','#E00000',.8),(0,-.006,.05),parent=T,font=FT,ext=.001)
    warm(); area((0,1.0,3.8),(0,2.8,1.4),90,2,'#F2F8FF'); S['pl']=area((-.42,-.80,1.05),(-.15,-.3,1.5),.01,.2,'#FF8A1F'); S['cam']=camera(44,2.4); return S
TB=[2.6]
def _q(S,t):
    for i,d in enumerate(S['q']): rest(d,t,i); d.head(yaw=9*sn(t*.9+i*2),pitch=6+3*sn(t*.7+i),roll=6*sn(t*.8+i)); d.body.rotation_euler=(0,R(2*sn(t*1.1+i)),0)
def dmvA(S,t):
    k=ease(t/3); aim(S['cam'],(.04,-4.05+.50*k,1.70),(.0,-.1,1.52),(-.1,-.35,1.5)); n=S['n']; br=sn(t*2.4); q=math.exp(-3*(t-TB[0])) if t>TB[0] else 0; u=seg(t,TB[0]-.05,TB[0]+.25); _q(S,t)
    n.reach(1,(.27,-.34,1.06+.006*br),bend=(.14,.05,-.10)); n.reach(-1,(-.23,lerp(-.24,-.44,u),lerp(.95,1.12,u)),bend=(.14,.05,-.12),rot=(R(12),0,R(12))); n.hand[-1].location.x+=.006*sn(t*95)*q; n.head(yaw=lerp(8*sn(t*1.3),-13,u),pitch=lerp(3,12,u),roll=lerp(-3,-6,u)+br)
    n.eyes_mix('flat','flat',0,shift=(lerp(4,-3,u),2),blink=max(0,1-abs(t-.9)/.09)); bpy.data.materials['scr'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=.03+1.2*u; S['pl'].data.energy=.01+4*u*(.6+q)
def dmvB(S,t):
    dmvA(S,TB[0]+.6+t); k=ease(t/1.1); aim(S['cam'],(-.42,-2.0+.16*k,1.46),(-.10,-.2,1.56),(-.1,-.4,1.5)); n=S['n']; n.head(yaw=-12,pitch=10,roll=-7); n.body.location=(0,0,.03*math.exp(-4*t)*abs(sn(t*16))); n.eyes_mix('line','happy',seg(t,0,.12),shift=(0,6))
def dmvC(S,t):
    # la fila avanza y él se queda en su lugar: guiño
    dmvA(S,4+t); k=ease(t/1.3); aim(S['cam'],(.05,-3.55+.18*k,1.66),(.02,-.1,1.50),(-.1,-.35,1.5)); n=S['n']; u=seg(t,.05,.35); n.reach(1,(lerp(.27,.30,u),lerp(-.34,-.44,u),lerp(1.06,1.44,u)),bend=(.16,.05,-.12)); n.reach(-1,(-.24,-.18,.93),bend=(.13,.05,-.07)); n.head(yaw=4,pitch=2,roll=-6); w=seg(t,.60,.68)-seg(t,.86,.94); n.eyes_mix('happy','closed',w,shift=(0,4)); S['pl'].data.energy=.01
# ---- 3. mayo: mamá y el crucero
def ship(loc,rot,s=1):
    P=empty(loc); P.rotation_euler=(0,0,rot); P.scale=(s,)*3; w=mat('hul','#FFFFFF',.2,coat=1); b=mat('nav','#16307A',.3,coat=.8); g=mat('gls','#1B2A3A',.08,coat=1)
    loft([(-3.2,.62,.45,1.5),(-1.5,.80,0,1.35),(1.5,.80,0,1.35),(2.7,.70,.1,1.4)],b,P); box((-.2,0,1.62),(4.9,1.42,.46),w,P,r=.06); box((.05,0,2.05),(4.1,1.30,.42),w,P,r=.06); box((.25,0,2.46),(3.1,1.14,.40),w,P,r=.06)
    for z,L_,y in((1.64,4.5,-.715),(2.07,3.7,-.655),(2.48,2.7,-.575)): [box((-.2-L_/2+L_*(i+.5)/11,y,z),(.24,.02,.20),g,P,r=.01) for i in range(11)]
    for x in(.35,1.15): cyl((x,0,2.98),.26,.22,.70,mat('fun','#EE0000',.4,coat=.5),P,bev=.02); cyl((x,0,3.25),.235,.225,.12,mat('fun2','#17181B',.5),P)
    return P
def dock_b():
    S=reset(); box((0,0,-.05),(30,7,.1),mat('dkw','#C08A55',.7),r=0); [box((0,-3.2+.42*i,.002),(30,.02,.004),mat('dkl','#8A5A34',.9),r=0) for i in range(16)]; box((0,30,-.4),(90,53,.1),mat('sea2','#2C8FC4',.25,coat=.6),r=0); box((0,55,14),(130,.1,44),mat('skd','#A9DBF7',.95,emit=.75),r=0); random.seed(6)
    for x,z in((-6,9.5),(4.5,11),(10,8.5)): [ball((x+random.uniform(-1.6,1.6),40,z+random.uniform(-.3,.5)),(1.5,.5,.8),mat('cld','#FFFFFF',.95,emit=.5)) for _ in range(5)]
    S['sh']=ship((1.0,9.5,-.35),R(0),1.55)
    for x in(-2.4,-.8,.8,2.4): cyl((x,3.0,.45),.05,.05,.9,mat('pst','#F4F1EA',.5)); 
    for z in(.5,.82): tube([(-4,3.0,z),(0,3.0,z),(4,3.0,z)],.020,mat('chr','#DADDE2',.18,metal=1))
    m=S['m']=folk((.28,.15,0),-10,'#D96F8A','#CFCBC6','#EDBE9B','mom','open'); ball((0,.02,.47),(.42,.40,.022),mat('hat','#F0D9A8',.8),m.headp); cyl((0,.02,.53),.22,.18,.15,mat('hat'),m.headp,bev=.03); cyl((0,.02,.485),.223,.223,.04,mat('hrb','#EE0000',.6),m.headp)
    n=S['n']=nx((-.62,-.05,0),16); L=S['l']=empty((0,-.05,.06),m.hand[-1]); box((0,0,.09),(.62,.008,.34),mat('tkt2','#FFD23F',.6,emit=.12),L,r=.01); text('YOU WON!',.165,mat('rdt','#E00000',.8),(0,-.006,.135),parent=L,font=FT,ext=.0005); text('FREE CRUISE',.085,mat('blk2','#15161A',.6),(0,-.006,.005),parent=L,font=FT,ext=.0005)
    s=mat('suit','#1FA39A',.5,coat=.3); box((.98,.05,.36),(.46,.26,.60),s,r=.05); [box((.98+d,-.085,.36),(.03,.012,.52),mat('suit2','#17857E',.5),r=.004) for d in(-.13,0,.13)]; tube([(.86,.08,.64),(.86,.08,.92),(1.10,.08,.92),(1.10,.08,.64)],.012,mat('chr'))
    world('#BFE3FF',.80); area((-3.5,-3.2,5.2),(0,.5,.8),430,1.0,'#FFF0D2'); area((3.2,-2.5,2.5),(0,.5,1),70,2,'#FFD9A8'); area((0,1.6,3.8),(0,0,1.5),100,1,'#FFFFFF'); area((-4,1,9),(1,9,2),900,3,'#FFF4E0'); S['cf']=confetti(36,c=(.2,.8,1.8)); [setattr(o,'hide_render',True) for o,_,_ in S['cf']]; S['cam']=camera(38,4); return S
def dockA(S,t):
    k=ease(t/2.2); aim(S['cam'],(.02,-4.25+.40*k,1.66),(.02,.1,1.50),(.2,0,1.5)); n,m=S['n'],S['m']; m.reach(-1,(-.12,-.44,.95+.01*sn(t*5)),bend=(.14,.06,-.12)); m.reach(1,(.36,-.14,1.50+.05*sn(t*8)),bend=(.18,.02,-.10)); m.head(yaw=-6+6*sn(t*2.1),pitch=3+4*sn(t*3),roll=6*sn(t*2.6)); mv(m,t); m.body.location=(0,0,.05*abs(sn(t*6)))
    rest(n,t); n.head(yaw=20,pitch=3,roll=-5+2*sn(t*2)); n.eyes_mix('line','happy',seg(t,.3,.5),shift=(5,4))
def dockB(S,t):
    dockA(S,2.2+t); k=ease(t/2.0); aim(S['cam'],(.02,-3.05+.18*k,1.66),(-.02,.05,1.60),(-.2,0,1.5)); [setattr(o,'hide_render',False) for o,_,_ in S['cf']]; fall(S['cf'],t,.6); n,m=S['n'],S['m']; [m.reach(sd,(sd*.36,-.10,1.62+.06*sn(t*9+sd)),bend=(.18,.02,-.06)) for sd in(-1,1)]; m.head(yaw=8*sn(t*3),pitch=-9,roll=7*sn(t*4)); m.body.location=(0,0,.09*abs(sn(t*7)))
    f=seg(t,.55,.80); n.reach(1,(lerp(.25,.045,f),lerp(-.16,-.335,f),lerp(.93,1.40,f)),bend=(lerp(.13,.20,f),.04,lerp(-.07,-.12,f)),rot=(R(-8*f),0,0)); n.head(yaw=lerp(22,-12,seg(t,.40,.65)),pitch=4,roll=-6); w=seg(t,1.15,1.23)-seg(t,1.40,1.48); n.eyes_mix('happy','closed',w,shift=(0,4))
# ---- 4. julio: el lago
def lake_b():
    S=reset(); box((0,24,-.30),(80,52,.1),mat('lk','#2F93B8',.18,coat=.8),r=0); box((0,46,12),(110,.1,40),mat('skl','#BFE6FF',.95,emit=.8),r=0); box((0,-2.2,-.05),(30,8,.12),mat('gr','#6FB64C',.95),r=0); random.seed(9)
    for x,h,s in((-15,8,9),(-5,11,11),(7,9,10),(17,7,9)): ball((x,40,0),(s,2,h),mat('mt%d'%int(h),('#5E8FA8' if h>9 else '#6FA18E'),.95))
    for i in range(17): x=-13+i*1.6+random.uniform(-.4,.4); y=27+random.uniform(-1,1); [cyl((x,y,1.0+.85*j),(1.0-.25*j),.05,1.4,mat('pin','#2F7A4A',.9),bev=0,n=18) for j in range(3)]
    box((0,1.6,.02),(1.7,6.4,.10),mat('dkw','#C08A55',.7),r=.01); [box((0,-1.4+.34*i,.074),(1.7,.015,.004),mat('dkl','#8A5A34',.9),r=0) for i in range(18)]; [cyl((sd*.82,y,-.05),.07,.07,.7,mat('trn','#7A5230',.9)) for sd in(-1,1) for y in(1.0,2.8,4.6)]
    w=mat('adk','#EE0000',.5,coat=.3); C=empty((-.12,.35,.07)); box((0,.0,.40),(.86,.80,.07),w,C,r=.02,rot=(R(8),0,0)); [box((-.34+.17*i,.42,.86),(.15,.06,.92),w,C,r=.02,rot=(R(-16),0,0)) for i in range(5)]
    for sd in(-1,1): box((sd*.48,-.02,.62),(.17,.86,.05),w,C,r=.02); box((sd*.44,-.34,.30),(.07,.08,.62),w,C,r=.01); box((sd*.44,.34,.28),(.07,.08,.56),w,C,r=.01)
    n=S['n']=nx((-.12,.30,-.10)); n.stand('#F2B632','#FFFFFF',sit=True); ball((0,.02,.47),(.42,.40,.022),mat('hat','#F0D9A8',.8),n.headp); cyl((0,.02,.54),.22,.17,.15,mat('hat'),n.headp,bev=.03); cyl((0,.02,.495),.224,.224,.04,mat('hrb','#FF8A1F',.6),n.headp)
    G=S['g']=empty((0,-.04,.02),n.hand[1]); cyl((0,0,.06),.055,.045,.17,mat('lem','#FFD23F',.15,coat=.8,emit=.15),G); tube([(.01,0,.10),(.03,0,.26)],.007,mat('rd','#EE0000',.5),G); cyl((.05,0,.15),.05,.05,.012,mat('lms','#FFE98A',.4),G,rot=(0,R(90),0))
    r=mat('rod','#6E4630',.4,coat=.4); tube([(.60,.1,.62),(.95,.9,1.25),(1.25,1.9,1.85)],.014,r,radii=[1.6,1,.5]); tube([(1.25,1.9,1.85),(1.32,3.0,.9),(1.35,4.0,-.2)],.004,mat('ln','#FFFFFF',.6)); S['bb']=ball((1.35,4.0,-.20),.09,mat('bob','#EE0000',.35,coat=.6)); box((.86,.10,.24),(.42,.32,.34),mat('col','#3D7BE0',.4,coat=.4),r=.05); box((.86,.10,.43),(.44,.34,.07),mat('colw','#FFFFFF',.4,coat=.4),r=.03)
    world('#CFEBFF',.80); area((-3.5,-3.2,5.2),(0,.5,.8),420,1.0,'#FFF0D2'); area((3.2,-2.5,2.5),(0,.5,1),70,2,'#FFD9A8'); area((0,1.9,3.6),(0,.2,1.3),90,1,'#FFFFFF'); area((0,15,16),(0,34,3),2600,8,'#FFF4DC'); S['cam']=camera(38,4); return S
def lakeA(S,t):
    k=ease(t/2.0); aim(S['cam'],(.34-.12*k,-3.75+.40*k,1.72),(.10,.4,1.22),(-.1,0,1.3)); n=S['n']; b=sn(t*1.8); sip=seg(t,.75,1.05)-seg(t,1.7,1.95); n.reach(1,(lerp(.40,.06,sip),lerp(-.26,-.375,sip),lerp(.90,1.30,sip)),bend=(.17,.05,-.10),rot=(R(lerp(0,-14,sip)),0,0)); n.reach(-1,(-.44,-.16,.86),bend=(.12,.04,-.06)); n.head(yaw=6*sn(t),pitch=-5+3*sip,roll=-6+3*b); n.eyes_mix('happy','closed',seg(t,.55,.7)*0,shift=(0,4)); S['bb'].location.z=-.20+.035*sn(t*2.6)
def lph_b():
    S=lake_b(); S['n'].root.location=(0,60,0); P=S['ph']=empty((.86,-.02,.60)); P.rotation_euler=(R(-14),0,R(-4)); box((0,0,0),(.118,.012,.232),mat('ph','#101114',.25,metal=.4,coat=.5),P,r=.010); box((0,-.0068,0),(.107,.001,.221),mat('scr','#FFF6EA',.4,emit=.9),P,r=0); box((.86,.02,.480),(.13,.10,.03),mat('dk','#2A2C33',.4),r=.008); cyl((1.03,.12,.55),.05,.042,.16,mat('lem','#FFD23F',.15,coat=.8)); S['pl']=area((.86,-.3,.62),(.8,-.8,.8),.5,.12,'#FFE2C4'); S['cam'].data.lens=46; S['cam'].data.dof.aperture_fstop=2.8; return S
BZ=[.17,1.30,2.50]
def lph(S,t):
    k=ease(t/3.2); aim(S['cam'],(.92-.04*k,-.70+.10*k,.745-.02*k),(.86,-.02,.575),(.86,-.02,.60)); q=max([math.exp(-6*(t-b)) for b in BZ if t>b] or [0]); S['ph'].location=(.86+.0035*sn(t*92)*q,-.02,.60+.003*q); S['bb'].location.z=-.20+.035*sn(t*2.6)
# ---- 5. septiembre: el primo y su moneda
def coin(P,loc,r=.16,s='?'):
    C=empty(loc,P); g=mat('gold','#F2B632',.22,metal=.85,coat=.4); cyl((0,0,0),r,r,.035,g,C,rot=(R(90),0,0),bev=.008,n=56); cyl((0,-.018,0),r*.80,r*.80,.006,mat('gold3','#FFD86B',.3,metal=.6),C,rot=(R(90),0,0),bev=0,n=56); text(s,r*1.05,mat('blk2','#15161A',.6),(0,-.024,0),parent=C,font=FT,ext=.002); return C
def coin_b():
    S=Z.saturday(); hide=['$$$']
    for o in bpy.data.objects:
        if o.type=='FONT' and o.data.body in hide: o.hide_render=True
        if o.type=='CURVE' and o.data.materials and o.data.materials[0] and o.data.materials[0].name=='grn': o.hide_render=True
        if o.type=='MESH' and o.data.materials and o.data.materials[0] and o.data.materials[0].name=='grn': o.hide_render=True
        if o.type=='MESH' and o.data.materials and o.data.materials[0] and o.data.materials[0].name in('meg','meg2'): o.hide_render=True
    text('COUSIN COIN',.29,mat('rdt','#D00000',.8),(.55,1.9935,2.24),font=FT,ext=.0005); text('TO THE MOON',.17,mat('blk2','#15161A',.6),(.55,1.9935,2.00),font=FT,ext=.0005)
    f=bpy.data.materials['sf'].node_tree.nodes['Principled BSDF'].inputs; f['Roughness'].default_value=.95; f['Coat Weight'].default_value=0
    S['cl']=tube([(.02+.0*i,1.98,1.74) for i in range(4)],.018,mat('dwn','#EE0000',.5,emit=.8)); settube(S['cl'],[(-.12,1.985,1.84),(.05,1.985,1.88),(.25,1.985,1.70),(.55,1.985,1.56)])
    S['cam'].data.dof.aperture_fstop=9
    c=S['c']; S['cn']=coin(c.hand[1],(0,-.09,.13),.17); S['co']=[coin(None,(x,y,z),.11) for x,y,z in((-.05,1.0,2.35),(.95,.9,2.55),(-.75,1.3,2.55))]; return S
def coinA(S,t):
    p_saturday(S,t); k=ease(t/2.8); aim(S['cam'],(-.02+.04*k,-3.85+.45*k,1.68),(.02,0,1.48),(.3,0,1.5)); c,n=S['c'],S['n']; c.root.rotation_euler=(0,0,R(-18+5*sn(t*3))); c.root.location=(.50,.35,.05*abs(sn(t*6))); c.reach(1,(.34,-.32,1.52+.05*sn(t*7)),bend=(.16,.02,-.08)); c.reach(-1,(-.38,-.16,1.40+.09*sn(t*6)),bend=(.13,.02,-.08)); c.head(yaw=-8+8*sn(t*2.4),pitch=-5+4*sn(t*9),roll=4*sn(t*3)); mv(c,t); S['cn'].rotation_euler=(0,0,R(16*sn(t*4)))
    for i,o in enumerate(S['co']): o.rotation_euler=(0,0,t*3+i*2); o.location.z=(2.35,2.55,2.55)[i]+.05*sn(t*2.5+i)
    n.head(yaw=26+4*sn(t*1.2),pitch=3,roll=0)
def coinB_b():
    S=coin_b(); n=S['n']; n.root.location=(-.44,-.05,0); c=S['c']; I=S['iou']=empty((0,-.05,.05),n.hand[1]); I.rotation_euler=(0,R(6),0); box((0,0,.10),(.36,.006,.30),mat('iou','#FFF3C4',.7,emit=.12),I,r=.006); text('YOU OWE ME',.060,mat('blk2','#15161A',.6),(0,-.007,.19),parent=I,font=FT,ext=.001); text('$40',.155,mat('rdt','#EE0000',.6,emit=.3),(0,-.007,.075),parent=I,font=FT,ext=.001); return S
def coinB(S,t):
    coinA(S,2.8+t); k=ease(t/1.7); aim(S['cam'],(.0,-3.15+.2*k,1.66),(.0,0,1.52),(-.2,-.2,1.5)); c,n=S['c'],S['n']; u=seg(t,.12,.36); f=seg(t,.45,.75); n.root.rotation_euler=(0,0,R(10)); n.reach(1,(lerp(.22,.28,u),lerp(-.20,-.46,u),lerp(.94,1.20,u)),bend=(.15,.05,-.12)); n.reach(-1,(-.24,-.18,.93),bend=(.13,.05,-.07)); n.head(yaw=lerp(24,-6,seg(t,.9,1.15)),pitch=4,roll=-3); n.eyes_mix('flat','flat',0,shift=(lerp(5,0,u),2),blink=max(0,1-abs(t-.5)/.08,1-abs(t-1.35)/.09))
    c.root.location=(.50+.06*f,.35,0); c.root.rotation_euler=(0,0,R(lerp(-18,-40,f))); c.head(yaw=lerp(-10,34,f),pitch=-9*f,roll=8*f); c.reach(-1,(-.30,-.16,.95),bend=(.13,.05,-.07)); c.reach(1,(.40,-.16,1.24),bend=(.14,.04,-.08)); c.body.location=(0,0,0); c.mouth.scale=(.030,.02,.030)
# ---- 6. noviembre: el jefe
def off_b():
    S=reset(); box((0,3.0,2.3),(9,.1,5),mat('ofw','#E7DCC8',.9),r=0); box((0,0,-.05),(10,10,.1),mat('off','#5E6B7D',.7),r=0); window(-1.05,2.93,2.05,1.2,1.35,'#F7C08A',1.0,city='#8A7A90')
    box((.78,2.93,2.15),(1.35,.05,.95),mat('wb','#F7F7FA',.35,coat=.4),r=.03); text('5-YEAR PLAN',.165,mat('blk2','#15161A',.6),(.78,2.89,2.42),font=FT); [box((.36+.0*i,2.89,2.20-.17*i),(.045,.01,.045),mat('orb','#FF8A1F',.5),r=.005) for i in range(3)]; [box((.86,2.89,2.20-.17*i),(.72-.12*i,.008,.028),mat('ink','#8A8F96'),r=0) for i in range(3)]
    box((0,-.42,.74),(2.3,.80,.06),mat('tw','#8C5A34',.4,coat=.4),r=.02); box((0,-.10,.36),(2.1,.05,.70),mat('tw'),r=.01); box((-.86,-.42,.84),(.26,.34,.13),mat('trym','#23252C',.5),r=.01); box((-.86,-.42,.915),(.22,.30,.02),mat('pap','#FFFFFF',.8,emit=.1),r=0)
    b=S['b']=Doll((.46,.12,0),R(-14),False,skin='#F0C3A0',top='#2F4C86',hair='#6B6460',tag='boss',mouth='open'); b.stand('#3B3F4A','#5A3A24'); box((0,-.182,1.02),(.05,.02,.26),mat('tie','#EE0000',.6),b.body,r=.008); box((0,-.170,1.18),(.16,.03,.06),mat('col','#F4F1EA'),b.body,r=.01)
    n=S['n']=nx((-.46,.08,0),14); L=S['l']=empty((0,-.06,.06),n.hand[1]); box((0,0,.10),(.34,.006,.42),mat('pap','#FFFFFF',.8,emit=.12),L,r=0); text('I QUIT',.125,mat('rdt','#EE0000',.6,emit=.3),(0,-.006,.20),parent=L,font=FT,ext=.001); [box((0,-.005,.09-.05*i),(.24-.05*(i==2),.002,.012),mat('ink','#8A8F96'),L,r=0) for i in range(3)]
    warm(1.0); area((0,1.5,3.5),(0,2.9,1.7),80,1.6,'#FFF2DC'); S['cam']=camera(43,2.6); [setattr(o,'hide_render',True) for o in L.children]; return S
def offA(S,t):
    k=ease(t/2.4); aim(S['cam'],(.0,-3.85+.4*k,1.68),(.02,0,1.50),(.3,0,1.5)); b,n=S['b'],S['n']; b.reach(1,(.36,-.24,1.36+.07*sn(t*5)),bend=(.16,.03,-.10)); b.reach(-1,(-.20,-.42,1.02),bend=(.14,.05,-.10)); b.head(yaw=-14+5*sn(t*2),pitch=-2+4*sn(t*7),roll=5*sn(t*2.6)); mv(b,t); rest(n,t); n.head(yaw=20,pitch=3,roll=2*sn(t*2)); n.eyes_mix('flat','flat',0,shift=(5,2),blink=max(0,1-abs(t-.8)/.08,1-abs(t-1.7)/.08))
def offB(S,t):
    offA(S,2.4+t); k=ease(t/1.8); aim(S['cam'],(-.02,-3.10+.2*k,1.66),(.0,0,1.52),(-.2,-.2,1.5)); [setattr(o,'hide_render',False) for o in S['l'].children]; b,n=S['b'],S['n']; u=back(seg(t,.05,.40)); n.reach(1,(lerp(.22,.24,u),lerp(-.20,-.48,u),lerp(.86,1.14,u)),bend=(.15,.05,-.12)); n.head(yaw=lerp(20,-4,seg(t,.75,1.0)),pitch=3,roll=-6); n.eyes_mix('flat','happy',seg(t,.35,.55),shift=(lerp(5,0,u),3)); s=seg(t,.45,.6); b.head(yaw=-16,pitch=10,roll=3); b.mouth.scale=(.05+.02*s,.02,.03+.05*s); b.reach(1,(lerp(.36,.26,s),-.20,lerp(1.36,1.62,s)),bend=(.18,.02,-.08)); b.reach(-1,(lerp(-.20,-.26,s),-.20,lerp(1.02,1.62,s)),bend=(.18,.02,-.08)); b.body.location=(0,0,.03*math.exp(-4*max(0,t-.45))*abs(sn(max(0,t-.45)*15)))
# ---- 7. 31 de diciembre: el sillón con papá
def couch_b():
    S=reset(); box((0,2.4,2.3),(8,.1,4.8),mat('cw7','#B23A2E',.9),r=0); box((0,0,-.05),(9,9,.1),mat('df','#7A5236',.5),r=0); window(1.02,2.33,2.12,1.1,1.25,'#141B4A',1.0,stars=16,city='#0E1433'); B=empty((-.72,2.28,2.42)); [text(q,.42,mat('gold2','#FFC21A',.3,metal=.5,emit=.5),(-.36+.24*i,0,0),parent=B,font=FT,ext=.02) for i,q in enumerate('2028')]; lights_(2.2,3.15,13,4.4,.26,1)
    s=mat('sofa','#2F6E66',.9,sheen=.6); box((0,.42,.36),(2.5,.95,.36),s,r=.10); box((0,.82,.74),(2.5,.28,.76),s,r=.13); [box((sd*1.22,.36,.50),(.26,.95,.52),s,r=.12) for sd in(-1,1)]
    n=S['n']=nx((-.46,.24,-.20),6); n.stand('#4C5670',sit=True); d=S['d']=Doll((.46,.24,-.20),R(-10),False,skin='#E8B48E',top='#3D7BE0',hair='#CFCBC6',tag='dad',mouth='open'); d.stand('#4A4238','#5A3A24',sit=True); hat(d,'#FFD23F'); M=empty((0,-.05,0),d.hand[1]); cyl((0,0,.02),.052,.052,.13,mat('mug','#FF8A1F',.4,coat=.4),M); S['ph']=phone(n.hand[-1],(0,-.055,.06),(R(-18),0,0))
    warm(1.0); area((0,1.2,3.4),(0,2.3,1.9),70,1.4,'#FFC27A'); S['pl']=area((-.75,-.45,.95),(-.5,0,1.3),3,.25,'#FF8A1F'); S['cf']=confetti(30,c=(0,1.2,1.8)); S['cam']=camera(43,2.6); return S
def couA7(S,t):
    k=ease(t/4.6); aim(S['cam'],(-.02,-3.75+.45*k,1.60),(-.02,.1,1.30),(-.3,.0,1.35)); n,d=S['n'],S['d']; fall(S['cf'],t); u=seg(t,4.75,5.0); n.reach(-1,(-.20,-.42,lerp(1.06,.88,u)),bend=(.14,.05,-.12),rot=(R(12),0,R(12))); n.reach(1,(.22,-.40,.88),bend=(.13,.05,-.06)); n.head(yaw=lerp(-10,24,u),pitch=lerp(11,2,u),roll=-4); n.eyes_mix('line','happy',max(0,seg(t,1.5,1.7)-seg(t,4.6,4.8)),shift=(lerp(-2,5,u),4)); v=seg(t,4.35,4.65)
    d.reach(1,(.30,-.38,1.02+.01*sn(t*4)),bend=(.14,.05,-.08)); d.reach(-1,(lerp(-.22,-.36,v),lerp(-.38,-.28,v),lerp(.88,1.20,v)+.05*v*sn(t*6)),bend=(.14,.04,-.08)); d.head(yaw=lerp(14,-22,v),pitch=2,roll=4*sn(t*2.2)); mv(d,t) if t>4.4 else setattr(d.mouth,'scale',(.03,.02,.012)); S['pl'].data.energy=3*(1-u)
def couB7(S,t):
    couA7(S,6.1+t); k=ease(t/1.6); aim(S['cam'],(-.42,-2.15+.18*k,1.50),(-.44,.1,1.40),(-.46,.0,1.35)); n=S['n']; f=seg(t,.02,.25); n.reach(1,(lerp(.22,.045,f),lerp(-.40,-.335,f),lerp(.88,1.40,f)),bend=(.20,.02,-.12),rot=(R(-8),0,0)); n.head(yaw=lerp(20,-2,seg(t,.35,.6)),pitch=4,roll=-7); w=seg(t,.80,.88)-seg(t,1.05,1.13); n.eyes_mix('happy','closed',w,shift=(0,4)); S['d'].mouth.scale=(.03,.02,.012)
NYE={'nyA':(nyA_b,nyA),'nyB':(nyA_b,nyB),'dmvA':(dmv_b,dmvA),'dmvB':(dmv_b,dmvB),'dmvC':(dmv_b,dmvC),'dockA':(dock_b,dockA),'dockB':(dock_b,dockB),'lakeA':(lake_b,lakeA),'lph':(lph_b,lph),'coinA':(coin_b,coinA),'coinB':(coinB_b,coinB),'offA':(off_b,offA),'offB':(off_b,offB),'couA7':(couch_b,couA7),'couB7':(couch_b,couB7)}
NYE={k:(_gl(b),p) for k,(b,p) in NYE.items()}
# ---- arreglos y tomas que faltaban
def nyA2_b():
    S=nyA_b()
    for o in bpy.data.objects:
        m=o.data.materials[0].name if getattr(o,'data',None) and getattr(o.data,'materials',None) and o.data.materials and o.data.materials[0] else ''
        if m=='gold2' or (m=='frm' or m.startswith('pic')) : o.hide_render=True
    return S
def heart(loc,s,c='#EE0000'):
    H=empty(loc); H.scale=(s,)*3; m=mat('hrt'+c,c,.4,coat=.5); [ball((sd*.17,0,.12),(.24,.09,.24),m,H) for sd in(-1,1)]; o=cyl((0,0,-.10),.36,.0,.10,m,H,rot=(R(90),0,0)); o.hide_render=True; b=box((0,0,.0),(.34,.16,.34),m,H,r=.05,rot=(0,R(45),0)); return H
def febD_b():
    S=desk_b(); f=bpy.data.materials['dk1'].node_tree.nodes['Principled BSDF'].inputs; f['Base Color'].default_value=hexc('#C23A6B')
    [heart((x,1.92,z),s,c) for x,z,s,c in((.45,2.45,.50,'#EE0000'),(.95,2.15,.36,'#FFD1DC'),(1.32,2.55,.42,'#EE0000'))]
    for o in bpy.data.objects:
        if o.type=='FONT' and o.data.body=='PLANNER': o.data.body='BUDGET'
    return S
def shopN_b():
    S=shop_b()
    for o in bpy.data.objects:
        if o.type=='FONT' and o.data.body=='2027 PLANNERS': o.data.body='2027 BUDGETS'
        elif o.type=='FONT' and o.data.body=='PLANNER': o.data.body='BUDGET'
    return S
def dockB2(S,t): dockB(S,t); k=ease(t/2.0); aim(S['cam'],(-.14,-3.35+.18*k,1.66),(-.16,.05,1.58),(-.2,0,1.5))
def deskA2(S,t): deskA(S,t)
def dscrN_b():
    S=febD_b(); S['n'].root.location=(0,3,-3); S['L'].rotation_euler=(0,0,0); return S
def ctaN(S,t): Z.p_cta(S,t)
NYE.update({k:(_gl(b),p) for k,(b,p) in {'nyA':(nyA2_b,nyA),'nyB':(nyA2_b,nyB),'dockB':(dock_b,dockB2),'febA':(febD_b,deskA2),'febS':(dscrN_b,dscr),'febB':(febD_b,deskB),'shopN':(shopN_b,shopW),'ctaN':(Z.cta,ctaN)}.items()})

def couD(S,t):
    couA7(S,4.38+t); k=ease(t/1.7); aim(S['cam'],(.16,-3.0+.18*k,1.56),(.06,.1,1.36),(.46,.0,1.35)); d=S['d']; d.reach(-1,(-.40,-.30,1.22+.05*sn(t*6)),bend=(.14,.04,-.08)); d.head(yaw=-24,pitch=2,roll=5*sn(t*3)); S['n'].head(yaw=lerp(-10,26,seg(t,.35,.6)),pitch=lerp(11,2,seg(t,.35,.6)),roll=-4)
NYE['couD']=(_gl(couch_b),couD)

def feet(d,dz):
    # pies apoyados aunque el muñeco sentado este mas abajo
    for sd in(-1,1):
        L,F=d.legs[sd]; settube(L,[(sd*.10,-.02,.72),(sd*.12,-.30,.75),(sd*.125,-.46,.64),(sd*.125,-.47,.13+dz)]); F.location=(sd*.125,-.53,.055+dz)
def lakeN_b(): S=lake_b(); feet(S['n'],.17); return S
def couN_b(): S=couch_b(); feet(S['n'],.20); feet(S['d'],.20); return S
def dockN(S,t):
    dockB2(S,t); m=S['m']; b=.05*abs(sn(t*7)); m.reach(-1,(-.05,-.46,.97+b),bend=(.20,.05,-.12)); m.reach(1,(.40,-.10,1.62+.06*sn(t*9)),bend=(.18,.02,-.06)); S['l'].location=(-.02,-.06,.03)
NYE.update({k:(_gl(b),p) for k,(b,p) in {'lakeA':(lakeN_b,lakeA),'couA7':(couN_b,couA7),'couD':(couN_b,couD),'dockB':(dock_b,dockN)}.items()})
def dockR_b():
    S=dock_b(); n=S['n']; C=S['rc']=empty((0,-.06,.05),n.hand[-1]); C.rotation_euler=(0,R(-5),0); box((0,0,.12),(.36,.006,.40),mat('pap','#FFFFFF',.8,emit=.12),C,r=0); text('CRUISE',.095,mat('blk2','#15161A',.6),(0,-.005,.245),parent=C,font=FT,ext=.0005); text('PAID',.185,mat('red','#EE0000',.6,emit=.3),(0,-.006,.095),(R(90),R(-8),0),C,FT,.0005); [setattr(o,'hide_render',True) for o in C.children]; return S
def dockP(S,t):
    dockN(S,t); n=S['n']; u=back(seg(t,.40,.70)); show=t>.40; [setattr(o,'hide_render',not show) for o in S['rc'].children]; k=ease(t/2); aim(S['cam'],(-.16,-3.75+.18*k,1.62),(-.18,.05,1.52),(-.3,0,1.5))
    n.reach(-1,(lerp(-.24,-.20,u),lerp(-.18,-.46,u),lerp(.90,1.00,u)),bend=(.17,.05,-.10)); m=S['m']; m.root.location=(.36,.15,0)
NYE['dockB']=(_gl(dockR_b),dockP)

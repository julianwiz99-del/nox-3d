"""Las 9 escenas del reel 'Nobody knows' (el lunes está en monday.py)."""
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from nox3d import *
def bedroom(S,sky='#24407A'):
    W=mat('bw','#33416B',.9); box((0,2.2,2.3),(6,.1,4.8),W,r=0); box((0,0,-.05),(8,8,.1),mat('bf','#4A3A44',.7),r=0); box((0,2.14,.06),(6,.04,.14),mat('bz','#E9E4DA',.5),r=.01)
    window(-.62,2.13,1.95,1.15,1.45,sky,1.0,stars=26,city='#16264F')
    cyl((-.05,-.1,.008),1.15,1.15,.02,mat('rug','#D9713A',.95,sheen=.5),bev=0,n=64)
def bed(x,y,rot=0,cover='#2B6F8C'):
    B=empty((x,y,0)); B.rotation_euler=(0,0,rot); box((0,0,.20),(1.25,2.0,.26),mat('bedw','#8C5A34',.5,coat=.2),B,r=.04); box((0,1.02,.62),(1.32,.09,.85),mat('bedw'),B,r=.05); box((0,0,.42),(1.18,1.92,.22),mat('mat','#F4F1EA',.8),B,r=.09); box((0,-.28,.50),(1.27,1.42,.20),mat('cov'+cover,cover,.9,sheen=.6),B,r=.09); return B
def night(S):
    world('#3A56A0',.32); area((-.7,1.6,2.3),(0,0,1),30,1.0,'#7FA8FF'); area((-2.2,-1.8,2.6),(0,0,1.1),55,1.4,'#8FB0FF'); area((2.0,-1.6,1.9),(0,0,1.2),48,1.0,'#FF9A4A'); area((1.2,1.2,2.6),(0,0,1.4),70,.6,'#FFB067'); area((-1.4,1.2,2.6),(0,0,1.4),60,.6,'#7DA6FF')
# ---- 1. gancho
def hook():
    S=reset(); bedroom(S); bed(1.35,1.05); box((.42,1.75,.28),(.42,.40,.5),mat('ns','#A86C3E',.5,coat=.2),r=.03); lamp(.42,1.72,.53,14); plant(-1.45,1.55,.95)
    n=S['n']=Doll(font=FONT,tag='nox'); n.stand('#4C5670'); S['ph']=phone(n.hand[-1],(.0,-.055,.06),(R(-18),0,0)); night(S); l=S['pl']=area((-.26,-.62,1.0),(-.05,-.1,1.5),5,.25,'#FF8A1F'); S['cam']=camera(44); return S
def p_hook(S,t,D=3.65):
    k=ease(t/D); aim(S['cam'],(.0,-3.95+.45*k,1.62),(0,0,1.52),(0,-.25,1.5)); n=S['n']; br=math.sin(t*2.6); sh=1
    sh=seg(t,2.35,2.72); n.reach(1,(lerp(.22,.045,sh),lerp(-.26,-.335,sh),lerp(.98,1.40,sh)),bend=(.20,.02,-.12),rot=(R(-8),R(-4),0)); n.reach(-1,(-.20,-.36,1.04+.004*br),bend=(.13,.05,-.12),rot=(R(12),0,R(14)))
    n.head(yaw=5*math.sin(t*1.5),pitch=5,roll=-5+2*br); a=seg(t,2.70,2.95); n.eyes_mix('line','happy',a,shift=(0,4),blink=max(0,1-abs(t-.9)/.07,1-abs(t-2.0)/.07)); n.body.rotation_euler=(0,R(1.2*br),0); n.body.location=(0,0,.004*br); n.stand()
# ---- 2. martes: cocina 6 AM
def tuesday():
    S=reset(); box((0,2.0,2.3),(6,.1,4.8),mat('kw','#BFD9D2',.9),r=0); box((0,0,-.05),(8,8,.1),mat('kf','#B98C62',.6),r=0); window(-.35,1.93,1.86,1.7,1.35,'#FFC58A',1.1,city='#C98A8F')
    box((1.45,1.75,1.0),(.75,.5,2.0),mat('fr','#E8E3D8',.35,coat=.4),r=.07); box((1.17,1.48,1.2),(.03,.03,.5),mat('steel','#C9CDD2',.28,metal=.9),r=.01); plant(-1.45,1.45,.9)
    cyl((0,-.45,.735),.98,.98,.055,mat('tw','#A9724A',.55,coat=.12),n=72); cyl((0,-.45,.36),.07,.10,.72,mat('tw'))
    n=S['n']=Doll((-.12,.08,0),font=FONT,tag='nox'); L,H,sc=laptop((.02,-.50,.765),R(180),112,1.0); S['L']=L; cyl((0,.0128,.137),.022,.022,.002,mat('lg','#E9EAEE',.3,emit=.35),H,rot=(R(90),0,0),bev=0)
    cyl((-.56,-.62,.83),.050,.058,.135,mat('mug','#FF8A1F',.4,coat=.4)); tube([(-.61,-.62,.87),(-.67,-.62,.86),(-.67,-.62,.80),(-.605,-.62,.79)],.011,mat('mug')); cyl((-.56,-.62,.893),.049,.049,.004,mat('coffee','#3A2014',.2,coat=.5),bev=0)
    S['st']=[tube([(0,0,0)]*4,.010,mat('steam','#FFFFFF',.9,alpha=.28)) for _ in range(3)]
    box((.62,-.72,.775),(.26,.19,.022),mat('nb','#2F6E66',.6),r=.008,rot=(0,0,.3))
    world('#DCE9F2',.42); area((-.4,1.6,2.4),(0,0,1.1),75,1.0,'#FFC68A'); area((-2.3,-1.8,2.6),(0,0,1.1),75,1.4,'#FFF1DE'); area((2.3,-1.5,2.0),(0,0,1.1),30,1.4,'#A9C4FF'); area((.05,-.38,.98),(-.12,.0,1.45),3.2,.32,'#FFE1B8'); area((1.3,1.0,2.6),(0,0,1.4),60,.6,'#FFA860'); S['cam']=camera(46); return S
def p_tuesday(S,t,D=1.85):
    k=ease(t/D); aim(S['cam'],(.34-.12*k,-3.15+.25*k,1.60),(-.03,-.1,1.36),(-.1,-.2,1.5)); n=S['n']; q=lambda f,p:max(0,math.sin(t*f+p))
    n.reach(1,(.20,-.43,.815+.022*q(17,0)),bend=(.15,.10,-.12),rot=(R(75),0,R(-10))); n.reach(-1,(-.06,-.43,.815+.022*q(17,2.4)),bend=(.15,.10,-.12),rot=(R(75),0,R(10)))
    n.head(yaw=6+4*math.sin(t*2),pitch=11+1.5*math.sin(t*5)); n.eyes_mix('line','happy',0,shift=(2*math.sin(t*4),1),blink=max(0,1-abs(t-.6)/.07)); n.body.rotation_euler=(R(3),0,0)
    for i,o in enumerate(S['st']):
        u=(t*.55+i/3)%1; z=.92+.26*u; settube(o,[(-.56+(i-1)*.022+.022*math.sin(t*3+i*2+j*1.3),-.62,z+j*.045) for j in range(4)],[.35,.9,.8,.15])
# ---- 2b. pantalla de la laptop (el contenido se pone después sobre S['scr'])
def p_tuesdayb(S,t,D=1.2):
    p_tuesday(S,t+3); k=ease(t/D); aim(S['cam'],(.12,-2.55+.15*k,1.62),(-.06,-.1,1.42),(-.1,-.2,1.5)); n=S['n']; u=back(t/.35); z=.42*u
    n.reach(1,(.36,-.22,.93+.22*u),bend=(.14,.04,-.10),rot=(0,R(50),0)); n.reach(-1,(-.36,-.22,.93+.22*u),bend=(.14,.04,-.10),rot=(0,R(-50),0)); n.head(yaw=0,pitch=2,roll=-9*u); n.eyes_mix('line','happy',seg(t,.05,.25),shift=(0,4)); n.body.location=(0,0,.02*u)
def screen():
    S=tuesday(); S['n'].root.location=(0,3,-3); S['L'].rotation_euler=(0,0,R(0)); return S
def p_screen(S,t,D=2.6):
    k=ease(t/D); aim(S['cam'],(.02+.02*k,-1.52+.16*k,1.09),(.02,-.36,.945),(.02,-.36,.92))
    for i,o in enumerate(S['st']):
        u=(t*.55+i/3)%1; settube(o,[(-.56+(i-1)*.022+.022*math.sin(t*3+i*2+j*1.3),-.62,.92+j*.05) for j in range(4)],[.35,.9,.8,.15])
# ---- 3. miércoles
def wheel(x,y,r,P,w=.2):
    cyl((x,y,r),r,r,w,mat('tire','#17181B',.8),P,rot=(R(90),0,0),bev=.04); cyl((x,y-(w/2+.004)*(1 if y<0 else -1),r),r*.58,r*.58,.02,mat('rim','#D5D9DE',.25,metal=.9),P,rot=(R(90),0,0)); cyl((x,y-(w/2+.012)*(1 if y<0 else -1),r),r*.18,r*.18,.02,mat('hub','#8A8F96',.3,metal=.8),P,rot=(R(90),0,0))
def truck(loc,rot):
    P=empty(loc); P.rotation_euler=(0,0,rot); c=mat('tk','#C81E1E',.22,coat=1); g=mat('gls','#1B2A3A',.08,coat=1); s=mat('chr','#DADDE2',.18,metal=1)
    box((0,0,.80),(4.3,1.65,.52),c,P,r=.10); box((-1.25,0,1.08),(1.55,1.58,.34),c,P,r=.10); box((.25,0,1.42),(1.55,1.46,.80),c,P,r=.16); box((.25,0,1.46),(1.33,1.50,.46),g,P,r=.08); box((-.50,0,1.46),(.12,1.24,.44),g,P,r=.03,rot=(0,R(-20),0)); box((.25,0,1.46),(.08,1.515,.5),c,P,r=.01)
    box((1.55,0,1.09),(1.15,1.62,.22),c,P,r=.04); box((1.55,0,1.21),(1.0,1.30,.03),mat('bed0','#111215',.8),P,r=0); box((-2.17,0,.86),(.06,1.05,.36),s,P,r=.03)
    for i in range(4): box((-2.205,0,.74+.08*i),(.03,.98,.035),mat('grl','#1A1B1F',.4),P,r=.004)
    for sd in(-1,1): box((-2.15,sd*.66,.92),(.08,.24,.18),mat('hl','#FFF6DC',.2,emit=1.0),P,r=.03)
    box((-2.17,0,.56),(.16,1.7,.17),s,P,r=.05); box((0,0,.52),(4.0,1.5,.12),mat('und','#17181B'),P,r=.02)
    for x in(-1.35,1.32):
        for y in(-.78,.78): wheel(x,y,.41,P,.26)
    return P
def oldcar(loc,rot):
    P=empty(loc); P.rotation_euler=(0,0,rot); c=mat('oc','#8FB4B8',.6); g=mat('gls','#1B2A3A',.08,coat=1); ru=mat('rust','#9A5A34',.9); s=mat('chr2','#B9BCC0',.4,metal=.8)
    box((0,0,.55),(3.1,1.35,.46),c,P,r=.12); box((.22,0,.98),(1.75,1.20,.52),c,P,r=.15); box((.22,0,1.0),(1.5,1.24,.32),g,P,r=.07); box((-.64,0,1.0),(.10,1.02,.34),g,P,r=.03,rot=(0,R(-24),0)); box((.2,0,1.0),(.07,1.255,.36),c,P,r=.01)
    box((.60,-.68,.58),(.72,.02,.38),mat('door','#C9B27A',.7),P,r=.02)
    for x,z,q in((-.9,.45,.10),(-.62,.40,.07),(1.2,.46,.11),(1.35,.62,.06),(-1.3,.66,.05)): ball((x,-.672,z),(q,.012,q*.7),ru,P)
    for sd in(-1,1): cyl((-1.55,sd*.46,.62),.12,.12,.05,mat('hl2','#FFF2C8',.25,emit=.7),P,rot=(0,R(90),0))
    box((-1.55,0,.40),(.12,1.42,.10),s,P,r=.04); box((-1.56,0,.60),(.03,.55,.14),mat('grl2','#33363B',.6),P,r=.02)
    for x in(-.98,1.0):
        for y in(-.62,.62): wheel(x,y,.30,P,.17)
    return P
def wednesday():
    S=reset(); box((0,0,-.05),(30,30,.1),mat('asp','#7D8087',.9),r=0); box((0,7.2,1.9),(18,.3,4.2),mat('ofc','#D8C9B4',.8),r=0)
    for i in range(6):
        for j in range(2): box((-3.6+i*1.45,7.02,1.35+j*1.6),(1.05,.05,1.05),mat('ow','#6FB1DA',.12,coat=.8,emit=.18),r=.02)
    box((0,6.2,.06),(16,1.3,.14),mat('curb','#CFCBC2',.9),r=.02); box((0,5.7,.15),(16,.5,.12),mat('grass','#5FA84F',.95),r=.04)
    for x in(-2.0,.45,2.9): box((x,.9,.003),(.10,4.4,.008),mat('ln','#F4F1EA',.8),r=0)
    S['tk']=truck((1.45,3.3,0),R(16)); oldcar((-1.30,2.0,0),R(74)); plant(2.6,5.4,1.7)
    n=S['n']=Doll((-.30,-.55,0),R(14),font=FONT,tag='nox'); n.stand()
    b=S['b']=Doll((.66,.15,0),R(-16),False,skin='#F0C3A0',top='#2F4C86',hair='#6B6460',tag='boss',mouth='open'); b.stand('#3B3F4A','#5A3A24'); box((0,-.182,1.02),(.05,.02,.26),mat('tie','#E03A2F',.6),b.body,r=.008); box((0,-.170,1.18),(.16,.03,.06),mat('col','#F4F1EA'),b.body,r=.01)
    K=empty((0,-.03,-.06),b.hand[1]); cyl((0,0,0),.028,.028,.008,mat('chr'),K,rot=(R(90),0,0)); box((0,0,-.055),(.035,.012,.065),mat('key','#17181B',.4),K,r=.008)
    world('#BFE0FF',.75); area((-3.5,-3.2,5.2),(0,.5,.8),420,1.0,'#FFF0D2'); area((3.2,-2.5,2.5),(0,.5,1),70,2,'#BFD8FF'); area((.2,1.8,3.6),(-.2,0,1.4),90,.8,'#FFE0B0'); S['cam']=camera(40,2.2); return S
def p_wednesday(S,t,D=5.0):
    k=ease(t/D); aim(S['cam'],(-.05-.10*seg(t,3.2,4.0),-4.95+.35*k,2.0),(.05-.32*seg(t,3.2,4.0),0,1.27),(-.3,-.7,1.5)); n,b=S['n'],S['b']; br=math.sin(t*2.4)
    b.reach(1,(.30,-.30,1.36+.03*math.sin(t*7)),bend=(.18,.04,-.10),rot=(0,R(12*math.sin(t*14)),0)); b.reach(-1,(-.52,.12,1.28+.05*math.sin(t*3)),bend=(.10,.02,-.02)); b.head(yaw=-8+7*math.sin(t*2.2),pitch=-6+4*math.sin(t*8),roll=3*br); b.mouth.scale=(.05,.02,.025+.03*abs(math.sin(t*9))); b.stand()
    nod=seg(t,2.55,2.75); n.reach(1,(.17,-.24,.92),bend=(.12,.05,-.10),rot=(R(20),0,0)); n.reach(-1,(-.17,-.24,.92),bend=(.12,.05,-.10),rot=(R(20),0,0)); n.head(yaw=lerp(24,-2,seg(t,3.55,3.85)),pitch=3+8*max(0,math.sin((t-2.6)*8.5))*nod*(1-seg(t,3.4,3.6)),roll=2*br); n.eyes_mix('flat','happy',seg(t,3.9,4.15),shift=(lerp(5,0,seg(t,3.55,3.85)),2),blink=max(0,1-abs(t-1.1)/.07)); n.stand()
# ---- 4. jueves: dormido y celular en la mesa de luz
def thursday():
    S=reset(); bedroom(S); B=bed(-.18,.35); box((0,.70,.62),(.80,.42,.20),mat('pil','#F4F1EA',.85),B,r=.09,rot=(R(14),0,0)); n=S['n']=Doll(font=FONT,tag='nox'); n.root.location=(-.18,-.62,.47); n.root.rotation_euler=(R(-79),0,0)
    # el cuerpo queda bajo la manta
    S['blk']=ball((-.18,-.12,.60),(.52,.95,.15),mat('cov#2B6F8C'))
    box((.86,.95,.30),(.52,.46,.58),mat('ns','#A86C3E',.5,coat=.2),r=.03); box((.86,.715,.40),(.42,.02,.18),mat('ns2','#BE7F4C',.5),r=.02); ball((.86,.70,.40),.018,mat('brass','#B98A46',.3,metal=.8)); lamp(.98,1.08,.59,3,'#C9A27A')
    S['ph']=phone(None,(.80,.86,.62),(R(-72),0,R(16)),.02); S['pl']=area((.80,.78,.74),(.6,.5,1.2),.02,.15,'#FF8A1F'); night(S); area((-1.0,-1.6,2.4),(-.2,1.2,.8),45,.9,'#9DB8FF'); S['cam']=camera(44); return S
def p_thursday(S,t,D=1.4):
    k=ease(t/D); aim(S['cam'],(.34,-1.95+.22*k,2.25),(.10,.80,.92),(-.1,.9,.9)); n=S['n']; br=math.sin(t*1.9); n.eyes_mix('closed'); n.head(yaw=10,pitch=30+1.2*br,roll=4); S['blk'].scale=(.52,.95,.15+.010*br)
    n.reach(1,(.13,-.20,.86),bend=(.10,-.02,-.10)); n.reach(-1,(-.13,-.20,.86),bend=(.10,-.02,-.10))
def p_nightstand(S,t,D=3.45):
    p_thursday(S,t); k=ease(t/D); aim(S['cam'],(.62+.05*k,-.55+.12*k,1.42),(.80,.86,.70),(.80,.86,.64)); q=0
    for b in(.97,1.77,2.60): q=max(q,math.exp(-5*(t-b)) if t>b else 0)
    bpy.data.materials['scr'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=.05+1.1*max(q,.55 if t>.97 else 0); S['pl'].data.energy=.02+3.2*q+(.8 if t>.97 else 0); S['ph'].location=(.80+.006*math.sin(t*90)*q,.86,.62+.006*q)
# ---- 5. viernes: mamá
def friday():
    S=reset(); box((0,2.0,2.3),(6,.1,4.8),mat('mw','#9DBFC4',.9),r=0); box((0,1.94,.45),(6,.05,.95),mat('mw2','#F3E6D3',.8),r=0); box((0,0,-.05),(8,8,.1),mat('mf','#9A6B48',.6),r=0)
    for x,z,w,h,c in((-.95,2.05,.42,.52,'#7FA7D9'),(-.38,2.22,.34,.34,'#F0B94A'),(1.05,2.1,.5,.62,'#5E8C86')): box((x,1.93,z),(w,.04,h),mat('frm','#7A4B2A',.5,coat=.2),r=.02); box((x,1.905,z),(w-.09,.01,h-.09),mat('pic'+c,c,.8),r=0)
    ball((-.95,1.90,2.0),(.09,.01,.12),mat('pf','#E8B48E')); lamp(1.35,1.45,.86,16); box((1.35,1.5,.42),(.75,.45,.84),mat('cr','#8C5A34',.5,coat=.2),r=.03); plant(-1.55,1.5,1.0)
    box((0,-.45,.735),(1.9,.85,.055),mat('mt','#A9724A',.55,coat=.12),r=.025)
    m=S['m']=Doll((.36,.10,0),R(-10),False,skin='#EDBE9B',top='#D96F8A',hair='#B9B4B0',tag='mom',bun=True,mouth='open'); n=S['n']=Doll((-.42,.10,0),R(12),font=FONT,tag='nox')
    for sd in(-1,1): tube([m.surf(sd*20+6*math.cos(a),2+7*math.sin(a),1.02) for a in [i*math.pi/4 for i in range(9)]],.0045,mat('gl','#7A4B2A',.3),m.headp)
    S['pp']=empty((0,-.05,.06),m.hand[-1]); box((.06,0,.05),(.25,.004,.33),mat('pap','#FFFFFF',.8,emit=.12),S['pp'],r=0); 
    for i in range(3): box((.06,-.004,.10-.035*i),(.17-.03*i,.002,.010),mat('ink','#8A8F96'),S['pp'],r=0)
    text('PAID',.105,mat('red','#EE0000',.6,emit=.3),(.085,-.007,-.055),(R(90),R(-10),0),S['pp'],FONT)
    cyl((0,-.055,0),.045,.052,.10,mat('mug2','#F4F1EA',.4,coat=.4),n.hand[1]); cyl((.70,-.62,.79),.16,.10,.03,mat('pl','#F4F1EA',.3,coat=.4)); 
    for i in range(5): ball((.70+.07*math.cos(i*1.26),-.62+.07*math.sin(i*1.26),.825),(.042,.042,.018),mat('ck','#B9783F',.8))
    world('#E6EEF5',.4); area((-2.2,-1.9,2.9),(0,0,1.1),95,1.3,'#FFF0DA'); area((2.4,-1.7,2.1),(0,0,1.1),40,1.5,'#FFC9A0'); area((-1.5,1.2,2.8),(0,0,1.4),70,.7,'#FFC48A'); area((1.5,1.2,2.8),(0,0,1.4),60,.7,'#FFC48A'); S['cam']=camera(43); return S
def p_friday(S,t,D=3.7):
    k=ease(t/D); aim(S['cam'],(-.06*k,-3.35+.28*k,1.60),(-.02-.04*k,-.1,1.36),(-.2,-.2,1.5)); m,n=S['m'],S['n']; br=math.sin(t*2.5)
    m.reach(-1,(-.10,-.42,1.02+.008*br),bend=(.12,.06,-.13),rot=(R(-6),0,R(6))); m.reach(1,(.27+.012*math.sin(t*12),-.10,1.50),bend=(.22,-.02,-.10),rot=(R(10),R(-30),0)); m.head(yaw=-7+3*math.sin(t*1.7),pitch=12-4*seg(t,2,2.3),roll=-7+2*br); m.mouth.scale=(.035,.02,.035+.012*abs(math.sin(t*6)))
    sip=seg(t,.15,.55)-seg(t,1.35,1.7); n.reach(1,(lerp(.14,.05,sip),lerp(-.42,-.385,sip),lerp(.86,1.36,sip)),bend=(.16,.05,-.14),rot=(R(lerp(0,-14,sip)),0,0)); sh=seg(t,2.45,2.75); n.reach(-1,(lerp(-.16,-.04,sh),lerp(-.40,-.335,sh),lerp(.80,1.40,sh)),bend=(.18,.05,-.12),rot=(R(lerp(70,-8,sh)),0,0))
    n.head(yaw=lerp(16,-10,seg(t,2.15,2.45)),pitch=4,roll=lerp(0,6,sh)); n.eyes_mix('line','happy',seg(t,2.6,2.85),shift=(lerp(6,0,seg(t,2.15,2.45)),4),blink=max(0,1-abs(t-1.3)/.07))
# ---- 6. sábado: el primo
def saturday():
    S=reset(); box((0,2.1,2.3),(6,.1,4.8),mat('sw','#7F56BE',.9),r=0); box((0,0,-.05),(8,8,.1),mat('sf','#3B2E52',.5,coat=.3),r=0)
    box((.55,2.02,1.95),(1.55,.05,.95),mat('wb','#F7F7FA',.35,coat=.4),r=.03); g=mat('grn','#19A05A',.5,emit=.35); tube([(-.05,1.985,1.65),(.25,1.985,1.80),(.45,1.985,1.72),(.75,1.985,2.05),(1.1,1.985,2.28)],.022,g); cyl((1.12,1.985,2.30),.075,.0,.14,g,rot=(0,R(45),0),bev=0); text('$$$',.20,g,(.15,1.98,2.20),font=FONT)
    for i,c in enumerate(('#FF3FA4','#3FD0FF')): box((-1.75+i*.16,1.6,1.4),(.06,.06,2.4),mat('neon'+c,c,.4,emit=1.0),r=.02)
    c=S['c']=Doll((.50,.35,0),R(-14),False,skin='#D79A74',top='#F0B429',hair='#201713',tag='cous',cap='#E02A1A',shades=True,mouth='open'); c.stand('#2B3A67','#F4F1EA'); tube([(.09*math.cos(a),-.165-.03*math.sin(a),1.12+.10*math.sin(a)) for a in [R(180+i*22.5) for i in range(9)]],.012,mat('gold','#F2B632',.2,metal=1),c.body); text('$',.12,mat('gold'),(0,-.215,1.0),parent=c.body,font=FONT)
    mg=empty((0,-.05,.03),c.hand[1]); cyl((-.02,-.13,.02),.035,.12,.24,mat('meg','#F4F1EA',.4,coat=.3),mg,rot=(R(90),0,0)); cyl((-.02,-.255,.02),.128,.128,.02,mat('meg2','#E02A1A',.4),mg,rot=(R(90),0,0))
    R_=empty((-.62,1.25,.12)); 
    for a in range(3): tube([(0,0,.95),(.20*math.cos(a*2.1),.20*math.sin(a*2.1),0)],.012,mat('blk','#17181B',.5),R_)
    tube([(0,0,.9),(0,0,1.75)],.014,mat('blk'),R_); o=tube([(.30*math.sin(R(i*30)),-.03,2.05+.30*math.cos(R(i*30))) for i in range(-1,14)],.030,mat('ring','#FFF7EA',.4,emit=1.0),R_); phone(R_,(0,-.04,2.05),glow=.9)
    n=S['n']=Doll((-.52,-.40,0),R(16),font=FONT,tag='nox'); n.stand()
    world('#8A6AD0',.42); area((-2.2,-2.0,2.8),(0,0,1.1),85,1.3,'#FFE9D2'); area((2.4,-1.4,2.2),(0,0,1.1),65,1.0,'#FF6FC0'); area((-1.4,1.3,2.8),(-.3,0,1.4),70,.6,'#5FD0FF'); area((1.4,1.4,2.8),(.3,0,1.4),70,.6,'#FFB067'); S['cam']=camera(42); return S
def p_saturday(S,t,D=4.35):
    k=ease(t/D); aim(S['cam'],(-.04,-4.35+.40*k,1.66),(-.02,0,1.32),(-.40,-.6,1.5)); c,n=S['c'],S['n']; br=math.sin(t*2.5)
    c.reach(1,(-.10,-.43,1.24+.01*math.sin(t*10)),bend=(.24,.04,-.12)); c.reach(-1,(-.42,-.10+.06*math.sin(t*4),1.52+.06*math.sin(t*6)),bend=(.12,.02,-.08)); c.head(yaw=-10+10*math.sin(t*2.4),pitch=-7+5*math.sin(t*9),roll=4*math.sin(t*3)); c.mouth.scale=(.055,.02,.03+.035*abs(math.sin(t*10))); c.body.location=(0,0,.02*abs(math.sin(t*6))); c.stand()
    n.reach(1,(-.10,-.24,.98),bend=(.24,.0,-.10),rot=(0,0,R(60))); n.reach(-1,(.10,-.26,1.02),bend=(.24,.0,-.10),rot=(0,0,R(-60))); u=seg(t,2.65,2.95); n.head(yaw=lerp(26,-14,u),pitch=4,roll=2*br); n.eyes_mix('flat','flat',0,shift=(lerp(5,0,u),2),blink=max(0,1-abs(t-1.0)/.08,1-abs(t-3.45)/.08)); n.stand()
# ---- 7. domingo: renuncia
def sunday():
    S=reset(); box((0,2.0,2.3),(6,.1,4.8),mat('dw','#F3E3CC',.9),r=0); box((0,0,-.05),(8,8,.1),mat('df','#C79A6B',.55),r=0); window(-1.0,1.93,1.95,1.0,1.2,'#A9D8F5',1.1,city='#7FB2D6'); box((.85,1.93,2.05),(.62,.05,.78),mat('frm','#FF8A1F',.5),r=.02); box((.85,1.895,2.05),(.52,.01,.68),mat('p7','#1C1D22',.7),r=0); text('NOX',.22,mat('p7t','#FF8A1F',.6,emit=.4),(.85,1.885,2.05),font=FONT)
    s=mat('sofa','#2F6E66',.9,sheen=.6); box((0,.42,.36),(2.1,.90,.36),s,r=.10); box((0,.80,.72),(2.1,.28,.72),s,r=.13); 
    for sd in(-1,1): box((sd*1.02,.36,.50),(.26,.92,.52),s,r=.12); box((sd*.70,.60,.72),(.42,.16,.42),mat('cu'+str(sd),'#FF8A1F' if sd>0 else '#F0D9A8',.9),r=.09,rot=(R(-14),0,R(sd*-12)))
    plant(1.72,1.4,1.15); lamp(-1.62,1.35,.62,14); cyl((-1.62,1.35,.31),.22,.22,.60,mat('tw','#A9683A',.42,coat=.3))
    n=S['n']=Doll((0,.26,-.20),font=FONT,tag='nox'); n.stand(sit=True)
    box((0,-.42,.60),(1.25,.62,.05),mat('tw'),r=.03); 
    for x in(-.52,.52): cyl((x,-.40,.29),.025,.03,.58,mat('blk','#17181B',.5))
    P=S['pap']=empty((.05,-.40,.628)); box((0,0,.002),(.30,.40,.004),mat('pap','#FFFFFF',.8,emit=.10),P,r=0,rot=(0,0,R(-6))); text('TWO WEEKS',.050,mat('ink2','#15161A',.6),(-.005,.13,.006),(0,0,R(-6)),P,FONT,.0005); text('NOTICE',.050,mat('ink2'),(.0,.07,.006),(0,0,R(-6)),P,FONT,.0005)
    S['ln']=[box((0,-.02-.045*i,.006),(.22,.008,.002),mat('ink','#6A6F78'),P,r=0,rot=(0,0,R(-6))) for i in range(4)]
    pe=S['pen']=empty((0,-.045,-.01),n.hand[1]); tube([(-.03,-.02,-.085),(.0,.0,.0),(.03,.02,.09)],.0085,mat('pen','#FF8A1F',.3,coat=.5),pe); L,H,sc=laptop((-.42,-.38,.628),R(20),108,.9); phone(None,(.45,-.46,.632),(R(-90),0,R(-18)),1.0); cyl((.47,-.24,.69),.045,.052,.12,mat('mug2','#F4F1EA',.4,coat=.4))
    world('#FFF0DC',.45); area((-2.2,-2.0,2.9),(0,0,1),115,1.3,'#FFEBCB'); area((2.4,-1.6,2.1),(0,0,1.1),40,1.5,'#BFD8FF'); area((1.4,1.3,2.8),(0,0,1.3),65,.7,'#FFB36B'); area((-1.4,1.3,2.8),(0,0,1.3),65,.7,'#FFD9A8'); S['cam']=camera(44); return S
def p_sunday(S,t,D=5.35):
    k=ease(t/D); aim(S['cam'],(.05,-3.45+.28*k,1.72-.04*k),(0,-.1,1.14),(0,0,1.35)); n=S['n']; br=math.sin(t*2.5); w=1-seg(t,4.35,4.6); u=(t*.42)%1; row=int(t/ .75)%4
    x=.10+.10*math.sin(t*9)*.35*w; n.reach(1,(x+.02,-.64+.02*math.sin(t*17)*w,.905),bend=(.17,.10,-.08),rot=(R(35),0,R(-10))); n.reach(-1,(-.16,-.60,.875),bend=(.16,.10,-.08),rot=(R(75),0,R(10)))
    for i,o in enumerate(S['ln']): f=max(.001,min(1,(t-.5-i*.95)/.9)); o.scale=(f,1,1)
    n.head(yaw=3*math.sin(t*1.5),pitch=lerp(2,19,w),roll=lerp(-5,0,w)+br); n.eyes_mix('line','happy',seg(t,4.45,4.7),shift=(0,3),blink=max(0,1-abs(t-1.4)/.07)); n.body.rotation_euler=(R(lerp(0,6,w)),0,0)
# ---- 8. los que gritan y el que cobra
def quiet():
    S=reset(); box((0,0,-.05),(30,30,.1),mat('st','#C9C3BA',.9),r=0); random.seed(5)
    for i,(x,h,c) in enumerate(((-3.6,6,'#C98B6A'),(-1.9,7.5,'#B9A98F'),(1.9,6.6,'#8FA3B8'),(3.7,7.6,'#C9A06A'))):
        box((x,6.0+.4*(i%2),h/2),(1.75,1.2,h),mat('b%d'%i,c,.85),r=.02)
        for a in range(3):
            for b in range(6): box((x-.52+a*.52,5.38+.4*(i%2),1.2+b*.9),(.32,.04,.52),mat('bw2','#5C7D9A',.2,coat=.6),r=.01)
    cols=['#8E939C','#A3A7AE','#7B8089','#9A9EA6','#888C95','#ABAFB6']; S['cr']=[]
    for i,(x,y) in enumerate(((-1.05,.9),(1.05,1.0),(-.62,1.9),(.70,2.0),(-1.55,2.2),(1.62,2.3),(.05,2.9))):
        d=Doll((x,y,0),math.atan2(x,y+3.0)*-1*.6,False,skin='#C9CCD1',top=cols[i%6],hair='#5C6068',tag='cr%d'%i,mouth='open'); d.stand('#6A6E77','#8A8E96'); phone(d.hand[1],(0,-.05,.08),(0,0,R(180)),.9,'scr2'); S['cr'].append((d,i*1.7))
    n=S['n']=Doll((0,-.2,0),font=FONT,tag='nox'); n.stand(); world('#D6E6F5',.8); area((-3.0,-3.2,4.6),(0,0,1),300,1.0,'#FFEFD2'); area((3.0,-2.2,2.4),(0,0,1.1),60,1.6,'#BFD8FF'); area((1.0,1.0,3.1),(0,-.2,1.4),95,.6,'#FFB067'); S['cam']=camera(44,1.4); return S
def p_quiet(S,t,D=3.5):
    y=-.2-.42*t/D; n=S['n']; n.root.location=(0,y,0); aim(S['cam'],(0,-4.55,1.50),(0,0,1.28),(0,y-.25,1.5)); w=t*6.2; br=math.sin(w*2)
    n.stand(walk=w+.01); n.body.location=(0,0,.018*abs(math.cos(w))); n.body.rotation_euler=(0,R(1.8*math.sin(w)),0); n.reach(1,(.27,-.10+.16*math.sin(w+math.pi),.86),bend=(.07,.05,-.02)); n.reach(-1,(-.27,-.10+.16*math.sin(w),.86),bend=(.07,.05,-.02)); n.head(yaw=3*math.sin(t*1.6),pitch=2,roll=2*math.sin(w)); n.eyes_mix('line','happy',seg(t,.5,.8),shift=(0,4))
    for d,p in S['cr']:
        d.reach(1,(.16,-.42,1.42+.03*math.sin(t*5+p)),bend=(.20,.05,-.10)); d.reach(-1,(-.34,-.12,1.50+.12*math.sin(t*7+p)),bend=(.14,.02,-.08)); d.head(yaw=10*math.sin(t*2.6+p),pitch=-5+5*math.sin(t*8+p),roll=5*math.sin(t*3+p)); d.mouth.scale=(.05,.02,.02+.035*abs(math.sin(t*9+p))); d.body.location=(0,0,.03*abs(math.sin(t*6+p)))
# ---- 9. CTA
def cta():
    S=reset(); box((0,2.0,2.0),(9,.1,5),mat('cw','#F3E2C6',.9),r=0); box((0,0,-.05),(9,9,.1),mat('cw'),r=0); box((0,1.6,.30),(9,1.0,.9),mat('cw'),r=.44,segs=12)
    B=S['B']=empty((0,.50,2.24)); text('COMMENT',.17,mat('tb2','#E06A00',.7),(0,-.054,.200),parent=B,font=FONT,ext=.0005); box((0,0,0),(1.50,.10,.62),mat('brd','#FFFFFF',.45,coat=.3),B,r=.09); box((0,.012,0),(1.61,.09,.73),mat('brd2','#FF8A1F',.45,coat=.3),B,r=.11); S['tx']=text('BUDGET',.47,mat('tb','#15161A',.5),(0,-.058,-.075),parent=B,font=FONT,ext=.008)
    n=S['n']=Doll((0,0,0),font=FONT,tag='nox'); n.stand(); world('#FFEBD0',.5); area((-2.4,-2.4,3.2),(0,0,1.3),150,1.3,'#FFEFD8'); area((2.4,-1.8,2.2),(0,0,1.2),50,1.5,'#FFC48A'); area((1.3,1.2,3.0),(0,0,1.5),60,.6,'#FFB067'); area((-1.3,1.2,3.0),(0,0,1.5),60,.6,'#FFFFFF'); S['cam']=camera(42,2.8); return S
def p_cta(S,t,D=2.65):
    k=ease(t/D); aim(S['cam'],(0,-4.05+.25*k,1.55),(0,0,1.50),(0,-.2,1.5)); n=S['n']; br=math.sin(t*2.6); a=back(t/.4); S['B'].scale=(max(.01,a),)*3; S['B'].rotation_euler=(R(3),0,R(1.2*br)); S['tx'].data.body='BUDGET'[:max(0,min(6,int((t-.22)/.06)))] or ' '
    b=.03*abs(math.sin(t*5)); n.reach(1,(.40,-.14,1.70+b),bend=(.16,.02,-.10),rot=(0,R(8),0)); n.reach(-1,(-.24,-.18,.90),bend=(.16,.05,-.06)); n.head(yaw=-3+3*br,pitch=-3,roll=-5); n.eyes_mix('line','happy',seg(t,.5,.75),shift=(0,4),blink=0); n.body.location=(0,0,b*.6); n.stand()
import os as _o; FONT=_o.path.join(_o.path.dirname(_o.path.abspath(__file__)),"anton.ttf")
SC={'hook':(hook,p_hook),'tuesday':(tuesday,p_tuesday),'tuesdayb':(tuesday,p_tuesdayb),'screen':(screen,p_screen),'wednesday':(wednesday,p_wednesday),'thursday':(thursday,p_thursday),'nightstand':(thursday,p_nightstand),'friday':(friday,p_friday),'saturday':(saturday,p_saturday),'sunday':(sunday,p_sunday),'quiet':(quiet,p_quiet),'cta':(cta,p_cta)}

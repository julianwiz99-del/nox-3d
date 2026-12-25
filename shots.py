"""Version 2: tomas y primeros planos. Cada toma = (build, pose); t = segundos desde el inicio de la toma."""
import scenes as Z
from scenes import *
import monday as MO
FT=Z.FONT
sn=math.sin
# ---- gancho A: mira que no haya nadie, dedo en la boca desde el cuadro 0
def hookA(S,t):
    k=ease(t/2.8); aim(S['cam'],(.10-.16*k,-3.95+.75*k,1.60),(0,0,1.50),(0,-.25,1.5)); n=S['n']; br=sn(t*2.6)
    a=seg(t,.45,.65)-seg(t,.95,1.15); b=seg(t,1.0,1.2)-seg(t,1.6,1.8); y=-30*a+32*b
    n.reach(1,(.045-.004*y*.3,-.335,1.40),bend=(.20,.02,-.12),rot=(R(-8),R(-4),0)); bz=max(math.exp(-6*(t-q)) if t>q else 0 for q in(.3,1.0,1.7,2.3))
    n.reach(-1,(-.20+.004*sn(t*90)*bz,-.38,1.06+.03*seg(t,.2,.5)+.006*br),bend=(.13,.05,-.12),rot=(R(12),0,R(14))); n.head(yaw=y,pitch=5+4*seg(t,1.8,2.0),roll=-4+2*br-4*b)
    n.eyes_mix('line','happy',seg(t,1.95,2.15),shift=(y*.18,4),blink=max(0,1-abs(t-1.85)/.07)); n.body.rotation_euler=(R(1.5*br),R(1.2*br),R(-6*a+6*b)); n.body.location=(0,0,.006*br); n.stand(); S['pl'].data.energy=4+5*bz
def hookB(S,t):
    hookA(S,2.3+t*.5); k=ease(t/.9); aim(S['cam'],(.02,-2.05+.22*k,1.60),(0,-.1,1.66),(0,-.3,1.55)); n=S['n']; n.head(yaw=3,pitch=4,roll=-7+3*k); w=seg(t,.35,.45)-seg(t,.60,.70); n.eyes_mix('happy','closed',w,shift=(0,4))
# ---- lunes
def monA(S,t): MO.pose(S,t)
def monB(S,t):
    MO.pose(S,3.66+t); k=ease(t/1.1); aim(S['cam'],(-.42,-1.75+.16*k,1.30),(-.10,-.15,1.46),(-.08,-.3,1.5)); n=S['nox']; n.head(yaw=-12,pitch=10,roll=-7); q=max(0,t); n.body.location=(0,0,.03*math.exp(-4*q)*abs(sn(q*16))); n.eyes_mix('line','happy',seg(t,.0,.12),shift=(0,6))
def monC(S,t): MO.pose(S,4.80+t)
# ---- miercoles A: la camioneta entera
def wedA_b():
    S=reset(); box((0,0,-.05),(40,40,.1),mat('asp','#7D8087',.9),r=0); box((0,9.4,2.6),(22,.3,5.6),mat('ofc','#D8C9B4',.8),r=0)
    for i in range(9):
        for j in range(3): box((-5.8+i*1.45,9.22,1.35+j*1.6),(1.05,.05,1.05),mat('ow','#6FB1DA',.12,coat=.8,emit=.18),r=.02)
    box((0,8.4,.06),(22,1.3,.14),mat('curb','#CFCBC2',.9),r=.02); box((0,7.9,.15),(22,.5,.12),mat('grass','#5FA84F',.95),r=.04)
    S['tk']=truck((.62,3.05,0),R(58)); tb=mat('bow','#FFC21A',.45,coat=.3)
    for sd in(-1,1): ball((-.62,.0,1.26),(.01,.01,.01),tb,S['tk'])
    n=S['n']=Doll((-.60,-.35,0),R(26),font=FT,tag='nox'); n.stand(); b=S['b']=Doll((.50,.25,0),R(-20),False,skin='#F0C3A0',top='#2F4C86',hair='#6B6460',tag='boss',mouth='open'); b.stand('#3B3F4A','#5A3A24'); box((0,-.182,1.02),(.05,.02,.26),mat('tie','#EE0000',.6),b.body,r=.008); box((0,-.170,1.18),(.16,.03,.06),mat('col','#F4F1EA'),b.body,r=.01)
    K=empty((0,-.03,-.06),b.hand[-1]); cyl((0,0,0),.03,.03,.008,mat('chr'),K,rot=(R(90),0,0)); box((0,0,-.06),(.04,.012,.07),mat('key','#17181B',.4),K,r=.008)
    world('#BFE0FF',.75); area((-3.5,-3.2,5.2),(0,.5,.8),420,1.0,'#FFF0D2'); area((3.2,-2.5,2.5),(0,.5,1),70,2,'#BFD8FF'); area((-2.6,.6,3.8),(.4,2.4,1.2),260,1.6,'#FFFFFF'); area((.2,1.8,3.6),(-.2,0,1.4),60,.8,'#FFE0B0'); S['cam']=camera(36,3.2); return S
def wedA(S,t):
    k=ease(t/3.3); aim(S['cam'],(-.22+.22*k,-4.65+.55*k,2.15-.12*k),(.10,.3,1.30),(-.2,.1,1.5)); n,b=S['n'],S['b']; br=sn(t*2.4)
    pt=seg(t,.9,1.2); b.root.rotation_euler=(0,0,R(-20-34*pt+3*sn(t*3))); b.root.location=(.50,.25,.035*abs(sn(t*6.5))*(1-seg(t,2.4,2.6))); b.reach(1,(lerp(.30,.34,pt),lerp(-.30,.10,pt),lerp(1.1,1.52,pt)+.04*sn(t*7)),bend=(.14,.04,-.08)); b.reach(-1,(-.30,-.28,1.38+.03*sn(t*9)),bend=(.18,.04,-.10),rot=(0,R(18*sn(t*13)),0)); b.head(yaw=lerp(-4,18,pt)+6*sn(t*2.2),pitch=-7+4*sn(t*8),roll=4*br); b.mouth.scale=(.05,.02,.025+.03*abs(sn(t*9))); b.stand()
    nod=seg(t,2.50,2.65); n.reach(1,(.17,-.24,.92),bend=(.12,.05,-.10),rot=(R(20),0,0)); n.reach(-1,(-.17,-.24,.92),bend=(.12,.05,-.10),rot=(R(20),0,0)); n.head(yaw=20+6*sn(t*1.4),pitch=2+13*max(0,sn((t-2.55)*9))*nod,roll=2*br); n.eyes_mix('flat','flat',0,shift=(6,2),blink=max(0,1-abs(t-1.3)/.07,1-abs(t-2.2)/.07)); n.stand()
# ---- miercoles B: el auto viejo
def wedB_b():
    S=wedA_b(); 
    S['b'].root.location=(0,60,0); S['tk'].location=(0,70,0); S['oc']=oldcar((-.62,1.15,0),R(62)); S['n'].root.location=(.50,-.10,0); S['n'].root.rotation_euler=(0,0,R(-10)); return S
def wedB(S,t):
    k=ease(t/1.75); aim(S['cam'],(.18-.10*k,-3.15+.25*k,1.62),(-.02,.2,1.10),(.4,-.3,1.5)); n=S['n']; br=sn(t*2.6); p=abs(sn(t*5))*(1-seg(t,1.0,1.2))
    n.reach(-1,(-.42,.10,1.04+.05*p),bend=(.10,.02,-.02),rot=(R(80),0,0)); n.reach(1,(.24,-.18,.90),bend=(.16,.05,-.06)); n.head(yaw=lerp(-26,-2,seg(t,.55,.8)),pitch=5,roll=-5+2*br); n.eyes_mix('line','happy',seg(t,.65,.85),shift=(0,4)); n.body.location=(0,0,.012*abs(sn(t*5))); n.stand(); S['oc'].scale=(1,1,1-.018*p)
# ---- jueves: celular parado en la mesa, con pantalla
def night_b():
    S=reset(); bedroom(S); bed(-.75,.35); box((.55,.95,.30),(.95,.62,.58),mat('ns','#A86C3E',.5,coat=.2),r=.03); box((.55,.635,.38),(.80,.02,.22),mat('ns2','#BE7F4C',.5),r=.02); ball((.55,.62,.38),.02,mat('brass','#B98A46',.3,metal=.8)); lamp(.90,1.12,.59,3,'#C9A27A')
    P=S['ph']=empty((.50,.84,.715)); P.rotation_euler=(R(-14),0,R(4)); box((0,0,0),(.118,.012,.232),mat('ph','#101114',.25,metal=.4,coat=.5),P,r=.010); S['sc']=box((0,-.0068,0),(.107,.001,.221),mat('scr','#FFF6EA',.4,emit=.9),P,r=0); box((.50,.86,.598),(.13,.10,.02),mat('dk','#2A2C33',.4),r=.008); box((.50,.875,.65),(.06,.02,.10),mat('dk'),r=.006,rot=(R(-14),0,0))
    cyl((.24,.92,.635),.035,.038,.09,mat('gls2','#BFD8EA',.08,alpha=.5,coat=.6)); S['pl']=area((.50,.70,.72),(.45,.1,.8),.5,.12,'#FFE2C4'); night(S); S['cam']=camera(46,2.6); return S
def nightA(S,t):
    k=ease(t/3.4); aim(S['cam'],(.44+.04*k,.16+.10*k,.86-.02*k),(.50,.84,.690),(.50,.84,.72)); q=0
    for b in(.95,1.75,2.57): q=max(q,math.exp(-6*(t-b)) if t>b else 0)
    S['ph'].location=(.50+.0035*sn(t*92)*q,.84,.715+.003*q); S['pl'].data.energy=.5+1.6*q
# ---- viernes
def friA(S,t): p_friday(S,t); k=ease(t/2.2); aim(S['cam'],(-.05+.05*k,-3.00+.22*k,1.66),(-.02,-.1,1.47),(-.1,-.2,1.5)); S['m'].head(yaw=-7+5*sn(t*2),pitch=13-6*seg(t,1.0,1.2),roll=-7+3*sn(t*2.5))
def friB(S,t):
    p_friday(S,2.15+t); k=ease(t/1.5); aim(S['cam'],(-.95+.08*k,-2.05+.18*k,1.60),(-.26,-.05,1.55),(-.42,-.2,1.5)); n=S['n']; sh=seg(t,.10,.35); n.reach(-1,(lerp(-.16,-.04,sh),lerp(-.40,-.335,sh),lerp(.80,1.40,sh)),bend=(.18,.05,-.12),rot=(R(lerp(70,-8,sh)),0,0)); n.head(yaw=lerp(10,-38,seg(t,.0,.22)),pitch=4,roll=lerp(0,7,sh)); w=seg(t,1.0,1.08)-seg(t,1.22,1.30); n.eyes_mix('line','happy',seg(t,.2,.38),shift=(0,4)) if w<.01 else n.eyes_mix('happy','closed',w,shift=(0,4))
# ---- sabado
def sat_b():
    S=saturday(); c=S['c']
    for o in list(c.hand[1].children):
        if o.type=='EMPTY':
            for q in o.children: q.hide_render=True
    for o in bpy.data.objects:
        if o.type=='FONT' and o.data.body=='$$$': o.data.size=.36; o.location=(.18,1.98,2.14)
        if o.type=='MESH' and o.data.materials and o.data.materials[0] and o.data.materials[0].name.startswith('sf'): pass
    f=bpy.data.materials['sf'].node_tree.nodes['Principled BSDF'].inputs; f['Roughness'].default_value=.95; f['Coat Weight'].default_value=0
    m=S['mg']=empty((0,0,0),c.body); w=mat('megw','#F7F4EE',.4,coat=.3); e=mat('megr','#EE0000',.4,coat=.3); cyl((-.20,0,0),.135,.035,.30,w,m,rot=(0,R(90),0)); cyl((-.355,0,0),.150,.138,.035,e,m,rot=(0,R(90),0)); cyl((-.375,0,0),.118,.118,.01,mat('megd','#2A1416',.7),m,rot=(0,R(90),0)); cyl((-.02,0,0),.05,.05,.10,e,m,rot=(0,R(90),0)); box((-.08,0,-.09),(.04,.035,.13),e,m,r=.01)
    S['wv']=[tube([(-.46-.09*i,0,(.10+.05*i)*sn(R(a))) if False else (-.44-.10*i-(.03)*math.cos(R(a)),0,(.11+.05*i)*sn(R(a))) for a in(-60,-30,0,30,60)],.011,mat('wav','#FFD23F',.5,emit=1.0),m) for i in range(3)]
    return S
def satA(S,t):
    p_saturday(S,t); k=ease(t/2.65); aim(S['cam'],(-.02+.04*k,-3.75+.45*k,1.66),(.02,0,1.40),(.3,0,1.5)); c,n=S['c'],S['n']; c.root.rotation_euler=(0,0,R(-24+5*sn(t*3))); c.root.location=(.52,.35,.05*abs(sn(t*6)))
    c.reach(-1,(-.27,-.30,1.22),bend=(.16,.04,-.10)); c.reach(1,(.40,-.10+.08*sn(t*5),1.50+.09*sn(t*7)),bend=(.12,.02,-.08)); S['mg'].location=(-.10,-.33,1.40+.01*sn(t*20)); S['mg'].rotation_euler=(0,R(-6+5*sn(t*6)),R(38)); c.head(yaw=-22+6*sn(t*2.4),pitch=-3+4*sn(t*9),roll=4*sn(t*3))
    for i,o in enumerate(S['wv']): u=(t*2.6-i*.28)%1; o.scale=(1,1,1) if u<.62 else (.001,)*3
    n.head(yaw=26+4*sn(t*1.2),pitch=3,roll=0)
def satB(S,t):
    satA(S,2.65+t); k=ease(t/1.65); aim(S['cam'],(-.78+.05*k,-2.25+.22*k,1.62),(-.36,-.3,1.60),(-.50,-.62,1.5)); n=S['n']; u=seg(t,.0,.25); n.head(yaw=lerp(26,-26,u),pitch=3,roll=lerp(0,5,seg(t,.7,.9))); n.eyes_mix('flat','flat',0,shift=(0,3),blink=max(0,1-abs(t-.55)/.09,1-abs(t-1.15)/.09))
# ---- domingo
def sun_b():
    S=sunday()
    for o in bpy.data.objects:
        if o.type=='FONT' and o.data.body=='NOX': o.hide_render=True
        if o.type=='MESH' and o.data.materials and o.data.materials[0] and o.data.materials[0].name in('frm','p7'): o.hide_render=True
        if o.type=='FONT' and o.data.body in('TWO WEEKS','NOTICE'): o.data.size=.062
        if o.type=='EMPTY' and o.parent is None and abs(o.location.x+.42)<.001 and abs(o.location.y+.38)<.001: o.location=(-.36,-.45,.628); o.rotation_euler=(0,0,R(152)); S['lap']=o
    return S
def sunA(S,t):
    p_sunday(S,t); k=ease(t/3.4); aim(S['cam'],(-.18+.14*k,-3.05+.35*k,1.70),(-.10,-.1,1.24),(0,0,1.35)); n=S['n']; look=1-seg(t,2.75,3.0); q=lambda f,p:max(0,sn(t*f+p)); br=sn(t*2.5)
    n.reach(-1,(lerp(-.16,-.40,look),lerp(-.60,-.60,look),lerp(.875,.90,look)+.022*q(17,0)*look),bend=(.14,.10,-.08),rot=(R(75),0,R(10))); n.reach(1,(lerp(.12,-.20,look),lerp(-.64,-.62,look),lerp(.905,.90,look)+.022*q(17,2)*look),bend=(.17,.10,-.08),rot=(R(lerp(35,70,look)),0,R(-10)))
    j=seg(t,1.75,1.9)*(1-seg(t,2.6,2.8)); n.head(yaw=lerp(2,-20,look),pitch=lerp(17,11,look),roll=br-4*j); n.eyes_mix('line','happy',j,shift=(0,3),blink=max(0,1-abs(t-.9)/.07)); n.body.location=(0,0,.035*j*abs(sn((t-1.75)*9))); S['pen'].scale=((1,)*3 if look<.5 else (.001,)*3)
    for o in S['ln']: o.scale=(.001,1,1)
def sunB(S,t):
    p_sunday(S,3.4+t); k=ease(t/1.9); aim(S['cam'],(.10,-2.45+.15*k,1.80-.05*k),(.02,-.20,1.17),(.03,-.35,.9)); n=S['n']; u=1-seg(t,1.35,1.55); x=.02+.10*((t*1.6)%1); n.reach(1,(x+.02,-.66+.015*sn(t*19)*u,.905),bend=(.17,.10,-.08),rot=(R(35),0,R(-10))); n.reach(-1,(-.20,-.58,.875),bend=(.16,.10,-.08),rot=(R(75),0,R(10)))
    for i,o in enumerate(S['ln']): o.scale=(max(.001,min(1,(t-.05-i*.36)/.34)),1,1)
    n.head(yaw=2,pitch=lerp(-2,17,u),roll=lerp(-6,0,u)); n.eyes_mix('line','happy',seg(t,1.3,1.5),shift=(0,3)); n.body.rotation_euler=(R(5*u),0,0)
# ---- caminata real entre la gente
def walk_b():
    S=quiet(); 
    P=[(-.86,2.7),(.90,2.35),(-.95,1.45),(.88,1.05),(-.88,.15),(.94,-.25),(-1.5,3.4),(1.55,3.2),(-1.7,2.0),(1.7,1.7),(-1.6,.8),(1.6,.3)]
    cr=S['cr']; cols=['#8E939C','#A3A7AE','#7B8089','#9A9EA6']
    while len(cr)<len(P):
        i=len(cr); d=Doll((0,0,0),0,False,skin='#C9CCD1',top=cols[i%4],hair='#5C6068',tag='cr%d'%i,mouth='open'); d.stand('#6A6E77','#8A8E96'); phone(d.hand[1],(0,-.05,.08),(0,0,R(180)),.9,'scr2'); cr.append((d,i*1.7))
    for (d,p),(x,y) in zip(cr,P): d.root.location=(x,y,0); d.root.rotation_euler=(0,0,R(22 if x<0 else -22))
    for o in bpy.data.objects:
        if o.type=='MESH' and o.location.y>4.8 and o.parent is None: o.location.y+=2.6
    for i in range(12): box((0,6-i*1.1,.002),(4.6,.035,.006),mat('tile','#B4AEA4',.9),r=0)
    return S
def walk(S,t):
    V=1.42; w=.001+t*V*math.pi/(2*.25); y=3.75-V*t; p_quiet(S,t); n=S['n']; n.root.location=(0,y,0); n.stand(walk=w,amp=.25); n.body.location=(0,0,.030*abs(math.cos(w))-.02); n.body.rotation_euler=(R(3),R(2.4*sn(w)),R(3*sn(w))); n.reach(1,(.27,-.08+.21*sn(w+math.pi),.88),bend=(.07,.05,-.02)); n.reach(-1,(-.27,-.08+.21*sn(w),.88),bend=(.07,.05,-.02)); n.head(yaw=4*sn(t*1.4),pitch=1,roll=2*sn(w)); n.eyes_mix('line','happy',seg(t,.35,.6),shift=(0,4))
    aim(S['cam'],(.06*sn(t*1.1),y-3.75,1.55),(0,y,1.30),(0,y-.25,1.5))
SHOTS={'hookA':(hook,hookA),'hookB':(hook,hookB),'monA':(lambda:MO.build(FT),monA),'monB':(lambda:MO.build(FT),monB),'monC':(lambda:MO.build(FT),monC),'tueA':(tuesday,p_tuesday),'screenL':(screen,lambda S,t:p_screen(S,t,3.4)),'wedA':(wedA_b,wedA),'wedB':(wedB_b,wedB),'nightA':(night_b,nightA),'friA':(friday,friA),'friB':(friday,friB),'satA':(sat_b,satA),'satB':(sat_b,satB),'sunA':(sun_b,sunA),'sunB':(sun_b,sunB),'walk':(walk_b,walk)}

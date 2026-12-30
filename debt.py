"""Escenas del reel 'BUDGET deudas' (2 ene). Cada toma = (build, pose)."""
from nye import *
from planner import _gl
from nox3d import _bm
import scenes as Z
_h=lambda o,v=True: setattr(o,'hide_render',v)
def _mn(o): 
    d=getattr(o,'data',None); return d.materials[0].name if d and getattr(d,'materials',None) and len(d.materials) and d.materials[0] else ''
def recol(name,c):
    m=bpy.data.materials.get(name)
    if m: m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=hexc(c)
def blink(t,*q): return max([0]+[1-abs(t-a)/.08 for a in q])
# ---- 1. gancho: el subte
def sub_b():
    S=reset(); box((0,2.05,1.6),(9,.1,3.4),mat('sbw','#E9E4DA',.5,coat=.2),r=0); box((0,0,-.05),(9,9,.1),mat('sbf','#4B5568',.5,coat=.2),r=0); box((0,.8,3.12),(9,3,.1),mat('sbc','#D8D3C8',.6),r=0)
    for x in(-1.75,0,1.75):
        box((x,1.98,1.92),(1.52,.06,.92),mat('chr','#DADDE2',.18,metal=1),r=.05); box((x,1.94,1.92),(1.40,.03,.80),mat('sbg','#0D1526',.12,coat=1),r=.04)
    S['lt']=[box((i*1.3-3,1.92,1.98+.12*(i%2)),(.34,.01,.05),mat('tun','#FFC46A',.5,emit=1.3),r=0) for i in range(6)]
    box((0,1.60,.42),(8,.62,.10),mat('sts','#F35600',.45,coat=.4),r=.04); box((0,1.86,.80),(8,.12,.66),mat('sts'),r=.05); box((0,1.62,.18),(8,.45,.36),mat('stb','#2A303C',.6),r=.02)
    for x in(-.92,.98): cyl((x,.70,1.55),.026,.026,3.1,mat('chr'),bev=0)
    tube([(-4,.70,2.72),(0,.70,2.72),(4,.70,2.72)],.024,mat('chr'))
    P=((-1.62,'#1FA39A','#23201F','#B97A50','a','flat',{}),(-.62,'#D96F8A','#B9B4B0','#EDBE9B','b','flat',{'bun':True}),(.55,'#F2B632','#7A4A22','#E8B48E','c','flat',{'cap':'#1556D6'}),(1.50,'#7F56BE','#4A2C1C','#F0C3A0','d','flat',{'bun':True}))
    S['f']=[]
    for x,t,h,s,g,m,k in P:
        d=Doll((x,1.46,-.20),R(-6*x),False,skin=s,top=t,hair=h,tag=g,mouth=m,**k); d.stand('#33405C',sit=True); feet(d,.20); S['f'].append(d)
    n=S['n']=nx((0,-.10,0)); S['ph']=phone(n.hand[-1],(0,-.055,.06),(R(-18),0,0)); world('#DDE8F2',.45); area((-1.6,-2.4,2.9),(0,0,1.3),95,1.2,'#FFF4E4'); area((2.1,-1.8,2.0),(0,0,1.2),42,1.1,'#FF9A4A'); area((0,.9,3.0),(0,1.6,1.0),70,2.4,'#F4FAFF'); area((1.4,1.0,2.8),(0,0,1.5),45,.6,'#BFE0FF'); S['pl']=area((-.26,-.72,1.0),(-.05,-.2,1.5),4,.25,'#FF8A1F'); S['cam']=camera(44,2.6); return S
def _ride(S,t):
    for i,o in enumerate(S['lt']): o.location.x=((i*1.3+t*9)%7.8)-3.9
    sw=sn(t*2.1)
    for i,d in enumerate(S['f']): d.reach(1,(.16,-.42,.92),bend=(.14,.05,-.08)); d.reach(-1,(-.16,-.42,.92),bend=(.14,.05,-.08)); d.head(yaw=6*sn(t*.8+i*2),pitch=10+6*sn(t*1.1+i),roll=5*sw+3*sn(i)); d.body.rotation_euler=(0,R(2.2*sw),0)
    S['n'].root.rotation_euler=(0,R(1.6*sw),0)
def subA(S,t):
    k=ease(t/2.7); aim(S['cam'],(.08-.12*k,-3.95+.60*k,1.66),(0,0,1.56),(0,-.35,1.5)); n=S['n']; br=sn(t*2.6); _ride(S,t); y=30*(seg(t,.5,.72)-seg(t,1.35,1.55)); bz=max(math.exp(-6*(t-q)) if t>q else 0 for q in(.3,.95,1.6,2.2))
    n.reach(1,(.25,-.16,.93+.006*br),bend=(.13,.05,-.07)); n.reach(-1,(-.20+.004*sn(t*90)*bz,-.38,1.06+.006*br),bend=(.13,.05,-.12),rot=(R(12),0,R(14))); n.head(yaw=lerp(-6,0,0)+y,pitch=8,roll=-5+2*br); n.eyes_mix('line','happy',max(1-seg(t,.35,.5),seg(t,1.6,1.8)),shift=(y*.18,3),blink=blink(t,1.05)); S['pl'].data.energy=4+5*bz
def subB(S,t):
    subA(S,2.6+t); k=ease(t/.9); aim(S['cam'],(.26,-2.10+.18*k,1.68),(.06,.4,1.62),(0,-.4,1.55)); n=S['n']; f=seg(t,.0,.2); n.reach(1,(lerp(.16,.045,f),-.335,lerp(1.2,1.40,f)),bend=(.20,.02,-.12),rot=(R(-8),R(-4),0)); n.head(yaw=2,pitch=4,roll=-8+3*k); n.eyes_mix('happy','closed',seg(t,.50,.58)-seg(t,.74,.82),shift=(0,4))
# ---- 2. lunes: muestras gratis
def cup(P,loc,full=True,s=1):
    C=empty(loc,P); C.scale=(s,)*3; cyl((0,0,.035),.034,.046,.07,mat('cup','#FFFFFF',.7),C,bev=.003)
    if full: ball((0,0,.080),(.036,.036,.026),mat('meat','#B5562A',.4,coat=.5),C); tube([(0,0,.08),(.004,0,.125),(.008,0,.17)],.0035,mat('tpk','#E9C98A',.7),C); ball((.008,0,.17),.012,mat('rd','#EE0000',.5),C)
    return C
def smp_b():
    S=reset(); box((0,5.2,2.6),(12,.1,6),mat('whw','#BFC6CC',.9),r=0); box((0,0,-.05),(14,14,.1),mat('whf','#A9A69F',.35,coat=.3),r=0); random.seed(8); cl=('#C98B4E','#B87A40','#D9A066','#1556D6','#EE0000','#F2B632','#1FA39A')
    for sx in(-1.95,0,1.95):
        for dx in(-.90,.90): box((sx+dx,3.6,2.4),(.09,.5,5),mat('upr','#F35600',.5,coat=.3),r=.01)
        for j in range(4):
            z=.25+j*1.12; box((sx,3.6,z),(1.82,.7,.09),mat('bm','#2A4C8C',.5,coat=.2),r=.01)
            for i in range(3): h=.62+.26*random.random(); box((sx-.56+.56*i,3.55,z+.05+h/2),(.51,.55,h),mat('pal%d'%((i*3+j*2+int(sx*2))%7),cl[(i*3+j*2+int(sx*2))%7],.75),r=.015)
    sign((.0,1.7,2.92),2.05,.52,'FREE SAMPLES',.35,'#EE0000')
    [tube([(x,1.7,3.1),(x,1.7,5)],.008,mat('chr','#DADDE2',.18,metal=1)) for x in(-.8,.8)]
    box((.12,-.46,.46),(1.75,.66,.92),mat('cloth','#FFFFFF',.85),r=.03); box((.12,-.80,.80),(1.76,.012,.22),mat('rdc','#EE0000',.7),r=0); box((.12,-.46,.93),(1.80,.70,.03),mat('cloth'),r=.01); box((.46,-.44,.955),(.66,.42,.022),mat('stl','#C9CDD2',.25,metal=.9),r=.008)
    S['tc']=[cup(None,(.24+.145*i,-.56+.15*j,.968)) for i in range(4) for j in range(2)]
    for i in range(2): cup(None,(-.30+.012*i,-.62,.945+.050*i),False)
    n=S['n']=nx((-.44,.14,0),12); c=S['c']=folk((.52,.16,0),-14,'#EDEFF2','#CFCBC6','#EDBE9B','clk','smile',bun=True); ball((0,.03,.345),(.262,.252,.235),mat('net','#FFFFFF',.8),c.headp)
    ap=ball((0,-.035,.93),(.225,.165,.27),mat('apr','#EE0000',.7),c.body); box((0,-.198,1.03),(.15,.012,.055),mat('nm','#FFFFFF',.5),c.body,r=.008); c.mouth=None
    S['ph']=phone(n.hand[-1],(0,-.055,.06),(R(-18),0,0)); S['cu']=cup(n.hand[1],(0,-.05,.02),True,1.25)
    warm(); area((0,1.6,4.2),(0,3.4,1.6),190,2.5,'#F6FAFF'); S['pl']=area((-.76,-.6,1.05),(-.45,-.1,1.5),.01,.2,'#FF8A1F'); S['cam']=camera(43,2.4); return S
TB2=[3.28]
def smpA(S,t):
    k=ease(t/3.5); aim(S['cam'],(.04,-4.15+.55*k,1.74),(.04,-.1,1.50),(-.35,-.15,1.5)); n,c=S['n'],S['c']; br=sn(t*2.4); q0=TB2[0]-.28; u=seg(t,q0-.05,q0+.25); q=math.exp(-3*(t-q0)) if t>q0 else 0; e=seg(t,1.5,1.8)-seg(t,2.6,2.9)
    n.reach(1,(lerp(.20,.05,e),lerp(-.40,-.37,e),lerp(1.08,1.36,e)),bend=(.16,.05,-.13),rot=(R(-10*e),0,0)); n.reach(-1,(-.24,lerp(-.24,-.44,u),lerp(.95,1.12,u)),bend=(.14,.05,-.12),rot=(R(12),0,R(12))); n.hand[-1].location.x+=.006*sn(t*95)*q
    n.head(yaw=lerp(-14,-12,u)+5*sn(t*1.4)*(1-u),pitch=lerp(6,12,u)+3*e*sn(t*16),roll=-5+br); n.eyes_mix('line','happy',max(e,1-seg(t,.8,1.0))*(1-u),shift=(-2,3),blink=blink(t,1.2)); bpy.data.materials['scr'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=.03+1.2*u; S['pl'].data.energy=.01+4*u*(.6+q)
    c.reach(1,(.22,-.42,1.04+.01*br),bend=(.14,.05,-.10)); c.reach(-1,(-.24,-.42,1.04),bend=(.14,.05,-.10)); c.head(yaw=-16+3*sn(t*1.7),pitch=5,roll=4*sn(t*1.3))
def smpB(S,t):
    smpA(S,3.5+t); k=ease(t/1.1); [_h(o) for o in bpy.data.objects if _mn(o)=='sg#EE0000' or (o.type=='FONT' and o.data.body=='FREE SAMPLES')]; aim(S['cam'],(-.82,-1.85+.16*k,1.46),(-.42,-.05,1.56),(-.44,-.2,1.5)); n=S['n']; n.head(yaw=-14,pitch=10,roll=-7); n.body.location=(0,0,.03*math.exp(-4*t)*abs(sn(t*16))); n.eyes_mix('line','happy',seg(t,0,.12),shift=(0,6))
def smpC_b():
    S=smp_b(); [_h(o) for o in S['cu'].children]; S['c4']=cup(S['n'].hand[1],(0,-.055,.02),True,1.35); return S
def smpC(S,t):
    smpA(S,4.4+t); k=ease(t/1.3); aim(S['cam'],(.05,-3.65+.20*k,1.70),(.05,-.1,1.48),(-.2,-.35,1.4)); n,c=S['n'],S['c']; g=seg(t,.10,.42); b=seg(t,.52,.85); show=t>.44; [_h(o,not show) for o in S['c4'].children]; _h_(S['tc'][0],show)
    n.reach(1,(lerp(lerp(.24,.62,g),.12,b),lerp(lerp(-.42,-.62,g),-.40,b),lerp(lerp(1.10,1.04,g),1.32,b)),bend=(.12,.05,-.10)); n.reach(-1,(-.25,-.18,.93),bend=(.13,.05,-.07)); n.head(yaw=lerp(14,-6,b),pitch=lerp(12,3,b),roll=-6); n.eyes_mix('line','happy',b,shift=(lerp(4,0,b),3)); S['pl'].data.energy=.01
    c.head(yaw=-22,pitch=8,roll=8); c.reach(1,(.26,-.12,.98),bend=(.24,.04,-.02)); c.reach(-1,(-.26,-.12,.98),bend=(.24,.04,-.02))
def _h_(e,v): [_h(o,v) for o in e.children]
# ---- 3. martes: escritorio (otra pared)
def dkA_b():
    S=desk_b(); recol('dk1','#1F6B66'); [setattr(o.data,'body','BUDGET') for o in bpy.data.objects if o.type=='FONT' and o.data.body=='PLANNER']; return S
def dkS_b(): S=dkA_b(); S['n'].root.location=(0,3,-3); S['L'].rotation_euler=(0,0,0); return S
# ---- 4. miercoles: el celular del compañero
def bigph(P,loc,rot,s,c,crack=False,tag=None):
    B=empty(loc,P); B.rotation_euler=rot; B.scale=(s,)*3; box((0,0,0),(.112,.013,.215),mat('bp'+c,c,.2,metal=.7,coat=.6),B,r=.012); box((0,-.0075,0),(.101,.002,.203),mat('bs'+c,'#2A6BFF' if not crack else '#23252C',.15,emit=.75 if not crack else .12,coat=.6),B,r=0)
    if crack:
        w=mat('crk','#F4F6FA',.4,emit=.7); o=(.018,.045)
        for a,l in((20,.07),(75,.05),(130,.075),(185,.08),(235,.10),(290,.13),(335,.075)):
            p=[(o[0],-.0095,o[1])]+[(o[0]+l*q*cs(R(a+12*sn(q*7+a))),-.0095,o[1]+l*q*sn(R(a+12*sn(q*7+a)))) for q in(.4,.7,1)]; p=[(max(-.05,min(.05,x)),y,max(-.10,min(.10,z))) for x,y,z in p]; tube(p,.0017,w,B)
        tube([(o[0]+.03*cs(R(a)),-.0095,o[1]+.03*sn(R(a))) for a in range(0,361,45)],.0013,w,B)
    else:
        for i,q in enumerate(('#FFD23F','#EE0000','#1FA39A','#FFFFFF','#FF8A1F','#7F56BE')): box((-.030+.030*(i%3),-.0095,.045-.034*(i//3)),(.021,.002,.021),mat('ap%d'%i,q,.4,emit=.7),B,r=0)
        for i in range(3): cyl((.03,.0085,.07-.028*i),.012,.012,.006,mat('cam','#101114',.1,coat=1),B,rot=(R(90),0,0),bev=0)
    return B
def off2_b():
    S=reset(); box((0,2.4,2.3),(8,.1,4.8),mat('brw','#F2C94C',.9),r=0); box((0,0,-.05),(9,9,.1),mat('brf','#6B7C8F',.6),r=0); box((0,2.05,.48),(3.6,.62,.96),mat('cab','#FFFFFF',.5,coat=.3),r=.02); box((0,2.03,.98),(3.7,.70,.05),mat('tw','#8C5A34',.4,coat=.4),r=.01); box((0,2.22,2.42),(3.2,.36,.72),mat('cab'),r=.02); [box((x,1.72,.50),(.02,.02,.8),mat('ln3','#C9CDD2',.6),r=0) for x in(-.9,0,.9)]
    box((-1.05,2.0,1.24),(.40,.36,.46),mat('blk','#17181B',.5),r=.03); cyl((-1.05,1.86,1.12),.08,.09,.14,mat('cof','#3A2014',.15,coat=.8)); box((-1.05,1.81,1.38),(.10,.01,.04),mat('led','#FF3B1A',.6,emit=1),r=0); [cyl((-.55+.14*i,1.92,1.07),.05,.045,.12,mat('mg%d'%i,('#EE0000','#1FA39A','#FFFFFF')[i],.4,coat=.4)) for i in range(3)]; box((1.62,1.95,1.05),(.72,.62,2.1),mat('fr','#DCE1E6',.3,metal=.5,coat=.4),r=.05); plant(-1.75,1.55,1.1)
    c=S['c']=folk((.46,.18,0),-16,'#3D7BE0','#C46A2A','#F0C3A0','cow','open'); box((0,-.178,1.02),(.05,.02,.26),mat('tie','#EE0000',.6),c.body,r=.008); n=S['n']=nx((-.60,-.10,0),18)
    B=S['bp']=bigph(c.hand[-1],(0,-.07,.14),(0,0,0),2.05,'#E9C46A'); G=S['tg']=empty((0,-.012,-.150),B); G.scale=(1.25,)*3; tube([(0,.0,.045),(.004,0,.02),(0,0,-.004)],.0018,mat('blk2','#15161A',.6),G); box((0,0,-.040),(.165,.006,.076),mat('stk','#FFD23F',.5,emit=.15),G,r=.004); text('PAID OFF',.026,mat('blk2'),(0,-.0045,-.021),parent=G,font=FT,ext=.0004); text('IN 2029',.036,mat('rdt','#E00000',.8),(0,-.0045,-.052),parent=G,font=FT,ext=.0004)
    warm(1.05); area((0,1.0,3.5),(0,2.2,1.5),70,1.6,'#FFF6E8'); S['cam']=camera(42,2.8); return S
def phA(S,t):
    k=ease(t/3.9); aim(S['cam'],(.0,-4.10+.55*k,1.70),(-.02,0,1.52),(.2,0,1.5)); c,n=S['c'],S['n']; u=back(seg(t,.55,.90)); wv=sn(t*3.2)
    c.reach(-1,(lerp(-.24,-.40,u)+.03*wv*u,lerp(-.30,-.40,u),lerp(1.0,1.36,u)+.02*sn(t*6)),bend=(.18,.04,-.12)); c.reach(1,(.32,-.26,1.22+.08*sn(t*5)),bend=(.15,.04,-.10)); c.head(yaw=-14+6*sn(t*2.1),pitch=-5+4*sn(t*8),roll=5*sn(t*2.6)); mv(c,t); c.body.location=(0,0,.025*abs(sn(t*6))); S['tg'].rotation_euler=(0,.22*sn(t*4.2),0)
    rest(n,t); n.head(yaw=26,pitch=2,roll=2*sn(t*2)); n.eyes_mix('flat','flat',0,shift=(6,2),blink=blink(t,1.0,2.4,3.5))
def phB_b():
    S=off2_b(); n=S['n']; S['cp']=bigph(n.hand[1],(0,-.06,.10),(0,0,0),1.5,'#5A5F69',True); [_h(o) for o in S['cp'].children]; G=S['ck']=empty((.30,-.62,1.60)); return S
def phB(S,t):
    phA(S,3.9+t); k=ease(t/2.4); aim(S['cam'],(-.16,-3.75+.20*k,1.66),(-.14,0,1.48),(-.50,-.3,1.5)); n,c=S['n'],S['c']; n.root.rotation_euler=(0,0,R(8)); nod=seg(t,.12,.25)*(1-seg(t,.80,.95)); u=back(seg(t,.88,1.20)); show=t>.92; [_h(o,not show) for o in S['cp'].children]
    n.reach(1,(lerp(.24,.23,u),lerp(-.18,-.52,u),lerp(.93,1.26,u)),bend=(.15,.05,-.12)); n.head(yaw=lerp(22,-3,seg(t,1.0,1.3)),pitch=3+10*max(0,sn((t-.15)*12))*nod,roll=lerp(0,-7,u)); n.eyes_mix('flat','happy',seg(t,1.25,1.45),shift=(lerp(5,0,u),3)); c.root.location=(.54,.18,0); c.reach(-1,(-.26,-.40,.98),bend=(.16,.04,-.08)); c.head(yaw=-24,pitch=6,roll=5)
def hs_b():
    S=yard(); n=S['n']=nx((-1.86,4.3,0),-6); B=S['sg']=empty((-3.05,4.6,0)); [box((x,0,.55),(.07,.07,1.1),mat('pstw','#FFFFFF',.6),B,r=.01) for x in(-.42,.42)]; box((0,-.05,1.22),(1.22,.07,.78),mat('sgr','#00994D',.8),B,r=.04); text('MORTGAGE',.215,mat('wtx','#FFFFFF',.6,emit=.5),(0,-.095,1.42),parent=B,font=FT); text('PAID OFF',.31,mat('ylw','#FFD23F',.6,emit=.5),(0,-.095,1.12),parent=B,font=FT)
    box((-2.6,8.86,.95),(.8,.06,1.8),mat('hd','#EE0000',.45,coat=.3),r=.03); [_h(o) for o in bpy.data.objects if _mn(o)=='fnc' and -3.4<o.location.x<-1.7]; S['cf']=confetti(34,c=(-2.4,4.2,1.9)); S['cam']=camera(36,4); return S
def hsA(S,t):
    k=ease(t/.9); aim(S['cam'],(-2.45,-1.15+.35*k,1.85),(-2.45,5,2.02),(-1.9,4.2,1.5)); n=S['n']; fall(S['cf'],t,.6); u=back(seg(t,.0,.25)); n.reach(1,(.36,-.10,lerp(1.0,1.62,u)+.05*sn(t*9)),bend=(.18,.02,-.06)); n.reach(-1,(lerp(-.25,-.40,u),-.24,lerp(.95,1.26,u)),bend=(.13,.05,-.08)); n.head(yaw=-4,pitch=-2,roll=6*sn(t*4)); n.eyes_mix('happy','happy',0,shift=(0,4)); n.body.location=(0,0,.05*abs(sn(t*8)))
# ---- 5. jueves
def slA_b(): S=Z.thursday(); recol('cov#2B6F8C','#B5342A'); recol('bw','#25305C'); return S
def slA(S,t): Z.p_thursday(S,t); S['blk'].location=(-.18,-.10,.60); S['blk'].scale=(.56,.97,.235+.010*sn(t*1.9))
def awk_b():
    S=reset(); box((0,2.0,2.3),(6,.1,4.8),mat('nw','#2C3A63',.9),r=0); box((0,0,-.05),(8,8,.1),mat('nf','#3A3340',.7),r=0); window(-.85,1.93,2.02,1.0,1.2,'#0F1A3E',1.0,stars=20,city='#0A1130');
    box((0,-.40,.735),(1.9,.90,.055),mat('tw','#A9724A',.55,coat=.12),r=.025); d=S['d']=folk((0,.30,0),0,'#7D8796','#5A3A24','#F0C3A0','awk','flat'); lamp(.78,-.28,.765,16)
    for sd in(-1,1): ball(d.surf(sd*20,3,1.0),(.045,.012,.052),mat('ew','#FFFFFF',.3,emit=.35),d.headp); ball(d.surf(sd*20,1,1.035),(.019,.010,.022),mat('eye','#15151A',.2),d.headp); ball(d.surf(sd*20,-9,1.015),(.040,.008,.010),mat('bag2','#A06A7A',.8),d.headp)
    L=S['l']=empty((0,-.50,1.10)); w=mat('pap','#FFFFFF',.8,emit=.16); box((0,0,-.10),(.44,.005,.62),w,L,r=0); text('CREDIT CARD BILL',.052,mat('blk2','#15161A',.6),(0,-.006,.165),parent=L,font=FT,ext=.0004); text('$4,218',.150,mat('rdt','#E00000',.8),(0,-.006,.050),parent=L,font=FT,ext=.0004); [box((-.03,-.004,-.06-.045*i),(.30-.04*(i%3),.002,.012),mat('ink','#8A8F96'),L,r=0) for i in range(6)]
    S['L2']=box((0,-.88,.42),(.44,.005,.70),w,r=0); box((0,-.69,.766),(.44,.38,.004),w,r=0); [box((0,-.885,.68-.05*i),(.32-.05*(i%3),.002,.012),mat('ink'),r=0) for i in range(11)]
    cyl((-.66,-.55,.83),.05,.045,.13,mat('mug','#F2B632',.4,coat=.4))
    world('#3A56A0',.34); area((-2.2,-1.8,2.6),(0,0,1.1),48,1.4,'#8FB0FF'); area((1.8,-1.5,1.9),(0,0,1.2),46,1.0,'#FFB463'); area((1.2,1.2,2.6),(0,0,1.4),60,.6,'#FFB067'); area((-1.4,1.2,2.6),(0,0,1.4),60,.6,'#7DA6FF'); S['cam']=camera(44,2.8); return S
def awkA(S,t):
    k=ease(t/1.8); aim(S['cam'],(.10-.06*k,-3.35+.35*k,1.58),(0,-.1,1.32),(0,-.3,1.4)); d=S['d']; tr=.006*sn(t*46); S['l'].location=(tr,-.50,1.10)
    d.reach(1,(.23+tr,-.76,1.10),bend=(.18,.05,-.12)); d.reach(-1,(-.23+tr,-.76,1.10),bend=(.18,.05,-.12)); d.head(yaw=6*sn(t*5),pitch=9,roll=3*sn(t*2)); d.body.location=(0,0,.008*sn(t*20))
NB=[.09,.90,1.78]
def nsA(S,t):
    Z.p_nightstand(S,t); k=ease(t/2.6); aim(S['cam'],(.62+.05*k,-.55+.12*k,1.42),(.80,.86,.70),(.80,.86,.64)); q=max([math.exp(-5*(t-b)) for b in NB if t>b] or [0]); bpy.data.materials['scr'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=.6+.6*q; S['pl'].data.energy=.8+3.2*q; S['ph'].location=(.80+.006*sn(t*90)*q,.86,.62+.006*q)
# ---- 6. viernes: la abuela
def gra_b():
    S=yard(); [_h(o) for o in S['tf'] if o['p'][0]>.2 and o['p'][1]>.6]; Z.oldcar((.75,3.3,0),R(18)); recol('oc','#F2B632')
    b=mat('bow','#EE0000',.4,coat=.6)
    m=S['m']=folk((.36,.20,0),-12,'#7F56BE','#F1EEEA','#EDBE9B','gma','smile',bun=True); m.root.scale=(.90,)*3; [tube([m.surf(sd*20+11*cs(a),1+12*sn(a),1.03) for a in [i*math.pi/4 for i in range(9)]],.0065,mat('glk','#15161A',.3),m.headp) for sd in(-1,1)]; [ball((.21*cs(R(a)),-.02+.18*sn(R(a)),1.215+.01*sn(R(a*2))),.026,mat('prl','#FFFFFF',.2,coat=.8),m.body) for a in range(0,360,24)]
    L=S['l']=empty((0,-.05,.06),m.hand[-1]); L.scale=(1.3,)*3; box((0,0,.06),(.27,.005,.34),mat('pap','#FFFFFF',.8,emit=.12),L,r=0); text('CAR LOAN',.056,mat('blk2','#15161A',.6),(0,-.005,.185),parent=L,font=FT,ext=.0004); text('$0',.165,mat('grt','#00893F',.7),(0,-.006,.065),parent=L,font=FT,ext=.0004); [box((0,-.004,-.03-.03*i),(.18,.002,.010),mat('ink','#8A8F96'),L,r=0) for i in range(2)]
    n=S['n']=nx((-.56,-.05,0),16); S['cam']=camera(38,3.4); return S
def graA(S,t):
    k=ease(t/2.0); aim(S['cam'],(-.02,-4.25+.45*k,1.72),(-.02,.2,1.46),(.2,0,1.4)); m,n=S['m'],S['n']; m.reach(-1,(-.16,-.44,.94+.008*sn(t*5)),bend=(.15,.06,-.12)); m.reach(1,(.30,-.16,1.44+.04*sn(t*8)),bend=(.18,.02,-.10)); m.head(yaw=-8+5*sn(t*2),pitch=6+4*sn(t*3),roll=6*sn(t*2.6)); m.body.location=(0,0,.03*abs(sn(t*6)))
    rest(n,t); n.head(yaw=22,pitch=4,roll=-5+2*sn(t*2)); n.eyes_mix('line','happy',seg(t,.5,.7),shift=(5,3))
def graB(S,t):
    graA(S,2+t); k=ease(t/2.7); n_=S['n'].root; n_.location=(-.46,.10,0); aim(S['cam'],(-.02,-3.45+.25*k,1.60),(-.04,.1,1.45),(.2,-.1,1.4)); m,n=S['m'],S['n']; f=seg(t,1.0,1.25); y=26*(seg(t,.15,.35)-seg(t,.50,.70))-30*(seg(t,.55,.75)-seg(t,.95,1.15)); m.head(yaw=y-4,pitch=4,roll=-6*f); m.reach(1,(lerp(.28,.045,f),lerp(-.18,-.335,f),lerp(1.05,1.32,f)),bend=(.20,.03,-.12)); m.body.location=(0,0,0)
    m.reach(-1,(-.18,-.42,lerp(.94,.88,f)),bend=(.15,.06,-.12)); n.head(yaw=lerp(22,-4,seg(t,1.5,1.75)),pitch=3,roll=-7); n.eyes_mix('happy','closed',seg(t,1.95,2.03)-seg(t,2.22,2.30),shift=(lerp(4,0,seg(t,1.5,1.75)),4))
# ---- 7. sabado: la cena
def res_b(B=False):
    S=reset(); box((0,3.0,2.3),(9,.1,5),mat('rsw','#5E1420',.9),r=0); box((0,2.94,.55),(9,.05,1.1),mat('rsz','#3A1A12',.5,coat=.3),r=0); box((0,0,-.05),(10,10,.1),mat('rsf','#6E4630',.35,coat=.4),r=0)
    for x in(-1.25,1.25): box((x,2.92,2.2),(.85,.05,1.05),mat('gfr','#D9A441',.3,metal=.7),r=.02); box((x,2.89,2.2),(.72,.02,.92),mat('pc%d'%int(x*2),('#1FA39A' if x<0 else '#F2B632'),.8),r=0); ball((x,2.87,2.12),(.22,.01,.26),mat('pcb','#F4F1EA',.8))
    pendant(-.75,1.2,2.62,'#F35600'); pendant(.75,1.2,2.62,'#F35600'); cyl((0,.75,.80),.60,.60,.05,mat('clt','#FFFFFF',.85),n=72); cyl((0,.75,.42),.59,.64,.76,mat('clt'),n=72,bev=.02)
    for a in(215,60,120): x,y=.38*cs(R(a)),.75+.38*sn(R(a)); cyl((x,y,.835),.14,.14,.015,mat('pl','#F0F2F5',.25,coat=.5),bev=.004); ball((x,y,.865),(.075,.06,.032),mat('stk2','#8A3B1E',.35,coat=.6))
    cyl((0,.75,.90),.035,.035,.14,mat('cnd','#FFF8E6',.6)); ball((0,.75,1.0),(.018,.018,.035),mat('flm','#FFB347',.5,emit=1.3)); [glass(None,(x,y,.83),'#B5122A') for x,y in((.10,.36),(.44,.62))]
    u=S['u']=Doll((.42,1.64,0),R(-8),False,skin='#E8B48E',top='#1556D6',hair='#6B6460',tag='unc',mouth='open',shades=False); u.stand('#1B2A4A'); box((0,-.172,1.05),(.12,.02,.30),mat('shr','#FFFFFF',.7),u.body,r=.01); box((0,-.188,1.02),(.05,.02,.26),mat('tie','#FFD23F',.6),u.body,r=.008); tube([u.surf(a,-19+3*cs(R(a*4)),1.02) for a in(-14,-7,0,7,14)],.016,mat('hairunc','#6B6460',.7),u.headp)
    for a in(0,120,240): ball((.066*cs(R(a))*0,0,0),(.001,)*3,u.K)
    cyl((0,-.045,0),.050,.050,.02,mat('gwt','#F2B632',.2,metal=1),u.hand[1],rot=(R(90),0,0))
    S['a']=folk((-.44,1.66,0),12,'#1FA39A','#B9B4B0','#EDBE9B','aun','flat',bun=True); n=S['n']=nx((-.62,-.10,0),24)
    world('#8A5A50',.36); area((-2.0,-2.4,2.9),(0,0,1.2),85,1.2,'#FFE6C8'); area((2.1,-1.6,2.1),(0,.4,1.2),50,1.1,'#FF9A4A'); area((0,.9,3.5),(0,1.0,1.0),90,1.2,'#FFC27A'); area((1.6,2.2,2.8),(.3,1.2,1.5),60,.6,'#FFB067'); area((-1.6,2.0,2.8),(-.4,1.2,1.5),60,.6,'#7FC4FF'); S['cam']=camera(43,3.2)
    w=S['w']=folk((.98,-.06,0),-30,'#15161A','#2A1C14','#C98A5E','wtr','flat'); box((0,-.174,1.06),(.13,.02,.26),mat('shr'),w.body,r=.01); [ball((sd*.045,-.20,1.17),(.045,.02,.030),mat('bwt','#EE0000',.5),w.body) for sd in(-1,1)]
    T=S['t']=empty((.40,-.72,1.30)); T.rotation_euler=(R(-10),0,R(4)); box((0,.02,-.06),(.36,.07,.62),mat('trm','#2A2E38',.35,coat=.4),T,r=.035); box((0,-.02,.10),(.31,.01,.24),mat('tsr','#1B3A5C',.4,emit=.5),T,r=.008); S['tt']=text('DECLINED',.088,mat('wtx','#FFFFFF',.6,emit=1.0),(0,-.028,.10),parent=T,font=FT,ext=.0005)
    for i in range(12): box((-.095+.095*(i%3),-.02,-.09-.068*(i//3)),(.066,.02,.044),mat('kyb' if i<9 else 'ky%d'%i,'#E5E8EC' if i<9 else ('#EE0000','#FFD23F','#00A651')[i-9],.5),T,r=.008)
    box((0,-.01,-.40),(.22,.008,.14),mat('crd','#F2B632',.25,metal=.6,coat=.5),T,r=.006)
    if not B: w.root.location=(4,0,0); [_h(o) for o in T.children]
    return S
def resA(S,t):
    k=ease(t/3.2); aim(S['cam'],(-.02,-3.95+.32*k,1.76),(-.13,.9,1.40),(.4,1.4,1.5)); u,a,n=S['u'],S['a'],S['n']; u.reach(1,(.40,-.26,1.34+.10*sn(t*5)),bend=(.16,.03,-.10)); u.reach(-1,(-.36,-.30,1.22+.09*sn(t*5+1.4)),bend=(.16,.03,-.10)); u.head(yaw=-8+10*sn(t*2.1),pitch=-6+4*sn(t*8),roll=5*sn(t*2.7)); mv(u,t,.04)
    rest(a,t); a.head(yaw=18,pitch=12,roll=14+3*sn(t)); rest(n,t); n.reach(1,(.24,-.26,1.02),bend=(.14,.05,-.08)); n.head(yaw=lerp(150,150,0),pitch=0,roll=0); n.root.location=(-.74,.20,0); n.root.rotation_euler=(0,0,R(58)); n.head(yaw=lerp(-34,16,seg(t,1.3,1.6)-seg(t,2.6,2.9)),pitch=3,roll=2*sn(t*2)); n.eyes_mix('flat','flat',0,shift=(3,2),blink=blink(t,.7,2.0))
def resB_b(): return res_b(True)
def resB(S,t):
    ok=t>=.98; e=bpy.data.materials['tsr'].node_tree.nodes['Principled BSDF'].inputs; e['Emission Color'].default_value=hexc('#EE0000' if ok else '#2B5C8F'); e['Base Color'].default_value=hexc('#EE0000' if ok else '#2B5C8F'); e['Emission Strength'].default_value=.9; S['tt'].data.body='DECLINED' if ok else '.'*(1+int(t*5)%3)
    zz=seg(t,.98,1.15)
    k=ease(t/1.8); aim(S['cam'],(-.06,-3.95+.20*k,1.74),(-.09,.6,1.42),(.38,-.5,1.35)); S['cam'].data.dof.aperture_fstop=7; u,a,n,w=S['u'],S['a'],S['n'],S['w']; S['t'].scale=(.88,)*3; S['t'].location=(.44+.004*sn(t*70)*math.exp(-5*max(0,t-.98))*(t>.98),-.72,1.30); lx=S['t']
    S['u'].root.location=(.16,1.62,0); u.reach(1,(.24,-.30,lerp(1.18,1.52,zz)),bend=(.20,.03,-.08)); u.reach(-1,(-.24,-.30,lerp(1.12,1.52,zz)),bend=(.20,.03,-.08)); u.head(yaw=14,pitch=lerp(2,8,zz),roll=4*sn(t*14)*math.exp(-2*max(0,t-.98))*zz); u.mouth.scale=(lerp(.045,.062,zz),.02,lerp(.02,.075,zz))
    w.root.location=(.94,.0,0); w.reach(-1,(-.40,-.52,1.00),bend=(.14,.05,-.10)); w.reach(1,(.24,-.16,.95),bend=(.13,.05,-.07)); w.head(yaw=-22,pitch=4,roll=-3); a.root.location=(-.40,1.72,0); rest(a,t); a.head(yaw=26,pitch=4,roll=6)
    n.root.location=(-.72,.10,0); n.root.rotation_euler=(0,0,R(14)); rest(n,t); n.head(yaw=lerp(24,-4,seg(t,1.05,1.25)),pitch=3,roll=-4); n.eyes_mix('flat','happy',seg(t,1.2,1.35),shift=(lerp(5,0,seg(t,1.05,1.25)),3))
# ---- 8. domingo: la bañera
def bth_b():
    S=reset(); box((0,2.0,2.3),(6,.1,4.8),mat('btw','#7FD0D6',.35,coat=.4),r=0); [box((0,1.945,.12+.30*i),(6,.004,.010),mat('grt2','#E8FBFC',.7),r=0) for i in range(16)]; [box((-3+.30*i,1.945,2.3),(.010,.004,4.8),mat('grt2'),r=0) for i in range(21)]; box((0,0,-.05),(8,8,.1),mat('btf','#F4F1EA',.35,coat=.3),r=0); window(-1.0,1.93,2.35,.85,1.0,'#BFE6FF',1.1,sun='#FFD23F',frame='#FFFFFF'); box((1.0,1.86,1.90),(.80,.22,.05),mat('tw','#A9724A',.5),r=.01)
    for i,c in enumerate(('#EE0000','#F2B632','#FFFFFF')): cyl((.76+.20*i,1.84,2.03),.055,.055,.22,mat('btl'+c,c,.3,coat=.5)); 
    o=_bm(lambda b:bmesh.ops.create_uvsphere(b,u_segments=64,v_segments=32,radius=1),'tub'); o.scale=(1.10,.62,.62); o.location=(0,-.10,.74); link(o,mat('tub','#FFFFFF',.15,coat=.8)); cyl((0,-.10,1.16),1.06,1.06,.001,mat('tub')).scale=(.001,.001,1); 
    tube([(1.03*cs(R(a)),-.10+.58*sn(R(a)),.90) for a in range(0,391,15)],.055,mat('tub')); [ball((sd*.62,-.42,.09),(.09,.09,.13),mat('gfr','#D9A441',.3,metal=.8)) for sd in(-1,1)]; o.location.z=.52; o.scale=(1.06,.62,.46)
    n=S['n']=nx((0,.02,-.12)); n.legs[1][0].hide_render=n.legs[-1][0].hide_render=True; [setattr(n.legs[s][1],'hide_render',True) for s in(-1,1)]; recol('topnox','#17181C')
    for q in n.body.children:
        if _mn(q) in('cord','logo') : _h(q)
    random.seed(12); fm=mat('foam','#FFFFFF',.6,coat=.3,sheen=.3)
    for i in range(150):
        a=random.uniform(0,6.28); r_=math.sqrt(random.random()); x,y=.98*r_*cs(a),-.10+.52*r_*sn(a)
        ball((x,y,.95+.10*random.random()+.10*math.exp(-((x)/.4)**2)),random.uniform(.06,.13),fm,seg_=16)
    for x,y,z,s in((-.72,-.62,.86,.10),(-.60,-.68,.78,.08),(.30,-.68,.86,.09),(.42,-.70,.76,.07)): ball((x,y,z),s,fm,seg_=16)
    [ball((dx*.8,-.235,.10+dz),r__,fm,n.headp,seg_=16) for dx,dz,r__ in()]
    D=S['dk']=empty((.62,-.34,1.12)); D.rotation_euler=(0,0,R(-25)); y=mat('dky','#FFD23F',.3,coat=.6); ball((0,0,.04),(.11,.13,.08),y,D); ball((0,-.07,.15),.068,y,D); ball((0,-.14,.145),(.032,.035,.014),mat('dkb','#F35600',.4),D); [ball((sd*.03,-.128,.175),.011,mat('eye','#15151A',.2),D) for sd in(-1,1)]
    S['ph']=phone(n.hand[-1],(0,-.055,.06),(R(-18),0,0)); S['bb']=[ball((random.uniform(-1,1),random.uniform(-.4,.6),0),random.uniform(.025,.055),mat('bub','#DFF6FF',.05,alpha=.35,coat=1),seg_=16) for _ in range(12)]
    warm(1.05); area((0,1.0,3.4),(0,1.8,1.6),70,1.6,'#F4FFFF'); S['pl']=area((-.30,-.70,1.1),(-.1,-.1,1.4),3,.25,'#FFB067'); S['cam']=camera(43,2.8); return S
def bthA(S,t):
    k=ease(t/3.4); aim(S['cam'],(.06,-3.70+.50*k,1.86),(.02,-.05,1.36),(0,-.25,1.4)); n=S['n']; b=sn(t*2.2); u=seg(t,2.55,2.85); n.body.location=(0,0,.01*b); n.reach(1,(lerp(.52,.10,u),lerp(-.20,-.42,u),lerp(1.16,1.28,u)),bend=(.16,.05,-.08)); n.reach(-1,(-.20,-.42,1.26+.006*b),bend=(.14,.05,-.12),rot=(R(12),0,R(12))); n.head(yaw=-8*(1-u)+4*b*(1-u),pitch=lerp(5,11,u),roll=-6+3*b); n.eyes_mix('line','happy',seg(t,.5,.7)-seg(t,2.5,2.7),shift=(-2,4),blink=blink(t,.4)); S['dk'].location.z=1.12+.012*b; S['dk'].rotation_euler=(0,.08*b,R(-25+6*b))
    for i,o in enumerate(S['bb']): u_=(t*.28+i/12)%1; o.location.z=1.05+1.6*u_
def bthP_b():
    S=bth_b(); S['n'].root.location=(0,60,0); P=S['ph']=empty((0,-.52,1.42)); P.rotation_euler=(R(-8),0,R(-3)); box((0,0,0),(.118,.012,.232),mat('ph','#101114',.25,metal=.4,coat=.5),P,r=.010); box((0,-.0068,0),(.107,.001,.221),mat('scr','#FFF6EA',.4,emit=.9),P,r=0); K=mat('glove','#15161A',.38,coat=.35)
    ball((.075,.030,-.085),(.050,.045,.075),K,P); [ball((-.062,-.004,-.02-.030*i),(.016,.018,.014),K,P) for i in range(4)]; ball((.060,-.012,-.045),(.015,.014,.032),K,P,rot=(0,R(-18),0)); tube([(.09,.05,-.12),(.13,.10,-.24),(.16,.16,-.40)],.050,mat('sl','#17181C',.8),P); S['cam'].data.lens=46; S['cam'].data.dof.aperture_fstop=2.6; return S
def bthP(S,t):
    k=ease(t/2.7); aim(S['cam'],(.03-.03*k,-1.22+.09*k,1.49-.01*k),(0,-.52,1.405),(0,-.53,1.42)); S['ph'].location=(.003*sn(t*3),-.52,1.42+.003*sn(t*2.2))
    for i,o in enumerate(S['bb']): u_=(t*.28+i/12)%1; o.location.z=1.05+1.6*u_
# ---- 9. enero: la calle con las cuentas
def jan_b():
    S=Z.quiet(); recol('st','#E6ECF2'); w=mat('pap','#FFFFFF',.8,emit=.18)
    for i,(d,p) in enumerate(S['cr']):
        for e in list(d.hand[1].children): [_h(o) for o in e.children]
        L=empty((0,-.06,.04),d.hand[1]); L.scale=(1.2,)*3; box((-.02,0,-.20),(.27,.005,.74),w,L,r=0); text('BILL',.080,mat('blk2','#15161A',.6),(-.02,-.006,.105),parent=L,font=FT,ext=.0004); text(('$2,940','$4,218','$1,875','$3,360','$5,102','$2,407','$3,911')[i],.082,mat('rdt','#E00000',.8),(-.02,-.006,.015),parent=L,font=FT,ext=.0004); [box((-.02,-.004,-.07-.045*j),(.19-.03*(j%3),.002,.010),mat('ink','#8A8F96'),L,r=0) for j in range(9)]
        q=mat('sc%d'%i,('#EE0000','#F2B632','#1FA39A')[i%3],.95,sheen=.5); tube([(.19*cs(R(a)),.0+.18*sn(R(a)),1.262) for a in range(0,391,30)],.050,q,d.body)
    for x,y,s,r_ in((-1.9,.55,.8,80),(1.95,1.2,.9,-78)):
        T=empty((x,y,.30)); T.rotation_euler=(0,R(r_),R(20)); T.scale=(s,)*3; [cyl((0,0,.25+.32*j),.46-.12*j,.05,.50,mat('xms','#5C7A3A',.95),T,bev=0,n=18) for j in range(3)]; cyl((0,0,-.12),.06,.06,.3,mat('trn','#7A5230',.9),T); [ball((.36*cs(j*2.2),.36*sn(j*2.2),.16+.12*(j%5)),.045,mat('orn%d'%(j%2),('#EE0000','#FFD23F')[j%2],.2,coat=1),T) for j in range(7)]
    [ball((x,y,0),(s,.4*s,.22*s),mat('snw','#FFFFFF',.9)) for x,y,s in((-2.4,4.2,1.1),(2.3,4.4,1.2),(-1.7,1.2,.5),(1.8,2.0,.5),(0,5.0,1.4))]
    n=S['n']; L,H,sc=laptop((.155,-.05,-.01),R(180),108,.9,n.hand[-1]); L.scale=(.8,)*3; S['lap']=L; return S
def janA(S,t):
    n=S['n']; w=t*6.2; Y0=2.35; y=Y0-dist(w,.20); ym=Y0-.20*2*w/math.pi; n.root.location=(0,y,0); u=ym-Y0; aim(S['cam'],(0,-2.35+.80*u,1.62),(0,Y0+.90*u,1.34),(0,y-.25,1.5))
    n.stand('#4C5670',walk=w+.01,amp=.20); n.body.location=(0,0,.018*abs(cs(w))); n.body.rotation_euler=(0,R(1.8*sn(w)),0); n.head(yaw=3*sn(t*1.6),pitch=3,roll=2*sn(w)); n.eyes_mix('line','happy',seg(t,.3,.6),shift=(0,4)); [n.reach(sd,(sd*.16,-.42,.98),bend=(.16,.05,-.10)) for sd in(-1,1)]
    for d,p in S['cr']: d.reach(1,(.10,-.40,1.05+.03*sn(t*5+p)),bend=(.20,.05,-.10)); d.reach(-1,(-.24,-.10,1.62+.03*sn(t*9+p)),bend=(.22,.02,-.04)); d.head(yaw=12*sn(t*4+p),pitch=6+4*sn(t*6+p),roll=5*sn(t*3+p))
# ---- 10. cta
def ctaD_b():
    S=Z.cta(); recol('cw','#FFFFFF'); recol('brd2','#F35600'); recol('tb2','#F35600')
    for o in bpy.data.objects:
        if o.type=='LIGHT': o.data.color=(1,1,1); o.data.energy*=1.12
    bpy.context.scene.world.node_tree.nodes['Background'].inputs[0].default_value=(1,1,1,1); return S
def ctaD(S,t): Z.p_cta(S,t); b=.03*abs(sn(t*5)); S['n'].reach(1,(.47,-.10,1.80+b*.3),bend=(.14,.02,-.10),rot=(0,R(8),0))
DEBT={'subA':(sub_b,subA),'subB':(sub_b,subB),'smpA':(smp_b,smpA),'smpB':(smp_b,smpB),'smpC':(smpC_b,smpC),'dkA':(dkA_b,deskA),'dkS':(dkS_b,dscr),'dkB':(dkA_b,deskB),'phA':(off2_b,phA),'phB':(phB_b,phB),'hsA':(hs_b,hsA),'slA':(slA_b,slA),'awkA':(awk_b,awkA),'nsA':(slA_b,nsA),'graA':(gra_b,graA),'graB':(gra_b,graB),'resA':(res_b,resA),'resB':(resB_b,resB),'bthA':(bth_b,bthA),'bthP':(bthP_b,bthP),'janA':(jan_b,janA),'ctaD':(ctaD_b,ctaD)}
DEBT={k:(_gl(b),p) for k,(b,p) in DEBT.items()}

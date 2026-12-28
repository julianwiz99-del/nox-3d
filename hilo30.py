"""Imagenes 4:5 del hilo PLANNER (30 dic). uso: hilo30.py <h1|h2|...> --w 1440 --s 160 --out out"""
from planner import *
def h1(S,t=0):
    dinA(S,2.05); n=S['n']; aim(S['cam'],(.0,-2.95,1.86),(.0,0,1.72),(0,-.35,1.5)); n.head(yaw=0,pitch=5,roll=-6); n.eyes_mix('line','happy',1,shift=(0,4))
def h2(S,t=0):
    retA(S,1.2); n,c=S['n'],S['c']; aim(S['cam'],(.03,-3.05,1.70),(.03,-.1,1.46),(-.35,-.15,1.5)); S['T'].location=(.10,-.60,.97); c.head(yaw=-16,pitch=4,roll=-3); c.reach(1,(.22,-.46,1.10),bend=(.14,.05,-.10)); c.reach(-1,(-.24,-.46,1.10),bend=(.14,.05,-.10))
    n.reach(-1,(-.27,-.40,1.20),bend=(.14,.05,-.12),rot=(R(6),0,R(10))); n.reach(1,(.18,-.46,1.06),bend=(.16,.06,-.10)); n.head(yaw=-8,pitch=5,roll=-6); n.eyes_mix('line','happy',1,shift=(0,4)); bpy.data.materials['scr'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=1.2; S['pl'].data.energy=2
    q=S['q']; q[0].root.location=(-.98,.95,0); q[1].root.location=(.06,1.35,0); d=folk((-.52,1.75,0),6,'#7F56BE','#CFCBC6','#EDBE9B','q3','flat',bun=True); rest(d); d.head(yaw=-10,roll=6)
def h4(S,t=0):
    boatA(S,1.0); n,b=S['n'],S['b']; aim(S['cam'],(-.08,-4.05,1.92),(.10,.5,1.20),(-.3,.4,1.5)); n.root.location=(-.86,-.05,0); n.root.rotation_euler=(0,0,R(26)); n.head(yaw=-14,pitch=4,roll=-5); n.eyes_mix('line','happy',1,shift=(0,4)); b.root.location=(.72,.9,0); b.head(yaw=4,pitch=-6,roll=5); b.reach(1,(.40,.02,1.56),bend=(.14,.04,-.08))
def h5(S,t=0):
    sick(S,1.05); n=S['n']; aim(S['cam'],(.0,-2.75,1.70),(-.02,-.1,1.50),(-.1,.0,1.35)); n.head(yaw=-3,pitch=4,roll=-7); n.eyes_mix('line','happy',1,shift=(0,4))
def h6(S,t=0):
    parB(S,1.35); n=S['n']; aim(S['cam'],(.08,-3.25,1.70),(.16,0,1.42),(-.4,-.4,1.5)); n.root.location=(-.50,-.45,0); n.root.rotation_euler=(0,0,R(4)); S['l'].scale=(1.45,)*3; S['l'].location=(0,-.10,.02); S['m'].root.location=(-.06,1.05,0); S['d'].root.location=(.36,.40,0); S['b'].root.location=(.92,.34,0)
    n.reach(1,(.045,-.335,1.40),bend=(.20,.02,-.12),rot=(R(-8),R(-4),0)); n.head(yaw=2,pitch=4,roll=-7); n.eyes_mix('line','happy',1,shift=(0,4))
def h7(S,t=0):
    couB(S,1.5); aim(S['cam'],(.07,-3.0,1.74),(.12,0,1.55),(-.2,-.2,1.5)); n=S['n']; n.eyes_mix('flat','flat',0,shift=(3,3))
def h3_b():
    import scenes as Z,os
    S=reset(); Z.bedroom(S); B=Z.bed(-.42,.35,cover='#1FA39A'); box((0,.70,.62),(.86,.44,.22),mat('pil','#F4F1EA',.85),B,r=.09,rot=(R(14),0,0)); n=S['n']=nx((-.42,-.62,.47)); n.root.rotation_euler=(R(-79),0,0); [setattr(o,'hide_render',True) for sd in n.legs for o in n.legs[sd]]
    ball((-.42,-.12,.60),(.52,.95,.17),mat('cov#1FA39A')); box((.80,.42,.30),(1.10,.66,.60),mat('ns','#A86C3E',.5,coat=.2),r=.03); box((.80,.085,.40),(.96,.02,.20),mat('ns2','#BE7F4C',.5),r=.02); ball((.80,.07,.40),.022,mat('brass','#B98A46',.3,metal=.8))
    L,Hh,sc=laptop((.76,.38,.60),R(-9),104,.0); L.scale=(2.25,)*3; m=mat('lscr'); nt=m.node_tree; tx=nt.nodes.new('ShaderNodeTexImage'); tx.image=bpy.data.images.load(os.path.join(os.path.dirname(os.path.abspath(__file__)),'lap30.png')); q=nt.nodes['Principled BSDF']; q.inputs['Base Color'].default_value=(0,0,0,1); nt.links.new(tx.outputs['Color'],q.inputs['Emission Color']); q.inputs['Emission Strength'].default_value=1.15; q.inputs['Coat Weight'].default_value=0; q.inputs['Roughness'].default_value=.6
    sc.hide_render=True; me=bpy.data.meshes.new('sp'); me.from_pydata([(-.187,0,0),(.187,0,0),(.187,0,.244),(-.187,0,.244)],[],[(0,1,2,3)]); uv=me.uv_layers.new(); [setattr(uv.data[k],'uv',c) for k,c in enumerate(((0,0),(1,0),(1,1),(0,1)))]; o=bpy.data.objects.new('sp',me); bpy.context.scene.collection.objects.link(o); o.data.materials.append(m); o.parent=Hh; o.location=(0,-.0030,.015)
    for x,z,sz,r in((.10,1.52,.26,-10),(.28,1.80,.36,8),(.54,2.12,.48,-6)): text('Z',sz,mat('zz','#FFFFFF',.6,emit=.55),(x,.75,z),(R(90),R(r),0),font=FT,ext=.02)
    Z.night(S); area((-1.0,-1.6,2.4),(-.4,1.2,.8),45,.9,'#9DB8FF'); area((.62,.05,.95),(-.3,.7,1.0),5,.4,'#CFE0FF'); S['cam']=camera(44,3.2); return S
def h3(S,t=0):
    n=S['n']; aim(S['cam'],(.25,-2.60,1.94),(.25,.60,1.13),(.3,.6,1.0)); n.eyes_mix('closed'); n.head(yaw=8,pitch=34,roll=5); n.reach(1,(.13,-.20,.86),bend=(.10,-.02,-.10)); n.reach(-1,(-.13,-.20,.86),bend=(.10,-.02,-.10))
H={'h3':(h3_b,h3),'h1':(PLAN['dinA'][0],h1),'h2':(PLAN['retA'][0],h2),'h4':(PLAN['boatA'][0],h4),'h5':(PLAN['sick'][0],h5),'h6':(PLAN['parA'][0],h6),'h7':(PLAN['couB'][0],h7)}
if __name__=='__main__':
    import argparse,os,time
    a=argparse.ArgumentParser(); a.add_argument('scene'); a.add_argument('--w',type=int,default=1440); a.add_argument('--s',type=int,default=160); a.add_argument('--out',default='out'); A=a.parse_args()
    B,P=H[A.scene]; S=B(); P(S); sc=bpy.context.scene; r=sc.render; r.engine='CYCLES'; c=sc.cycles; c.device='CPU'; c.samples=A.s; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.max_bounces=5; c.diffuse_bounces=3; c.glossy_bounces=3; c.transparent_max_bounces=6; c.caustics_reflective=c.caustics_refractive=False; c.sample_clamp_indirect=3; c.use_adaptive_sampling=True
    r.resolution_x=A.w; r.resolution_y=A.w*5//4; r.image_settings.file_format='JPEG'; r.image_settings.quality=97; sc.view_settings.view_transform='Khronos PBR Neutral'; sc.view_settings.exposure=-.35
    os.makedirs(A.out,exist_ok=True); r.filepath=os.path.abspath(f'{A.out}/{A.scene}.jpg'); t0=time.time(); bpy.ops.render.render(write_still=True); print('FRAME',A.scene,round(time.time()-t0,1),flush=True)

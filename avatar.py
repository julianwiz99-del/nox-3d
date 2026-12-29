import sys,os,bpy; sys.path.insert(0,'.')
import nye; from nye import *
from nye import _gl
import nye as Y
V={'A':('#FF7300',),'B':('#F3E9DA',),'C':('#0E5A3C',)}
w=sys.argv[1]; W=int(sys.argv[2]); s_=int(sys.argv[3])
def b():
    S=reset(); bg=mat('bgp',V[w][0],1.0,emit={'A':.12}.get(w,.55)); box((0,3.0,1.6),(14,.1,10),bg,r=0)
    n=S['n']=nx((0,0,0),0); warm(); S['cam']=camera({'A':112,'B':88,'C':108}[w],5.6); return S
S=_gl(b)(); n=S['n']
area((-1.6,-1.6,2.6),(0,0,1.6),45,1.2,'#FFFFFF'); area((1.5,1.2,2.5),(0,0,1.6),70,.8,'#FFE0B8'); area((-1.5,1.2,2.3),(0,0,1.6),50,.8,'#FFFFFF')
hx=0
if w=='A': n.head(yaw=-6,pitch=1,roll=-5); n.reach(1,(.30,-.02,.95),bend=(.14,.05,-.1)); n.reach(-1,(-.30,-.02,.95),bend=(.14,.05,-.1)); tg=(0,0,1.50); d=-3.0
if w=='B': n.head(yaw=10,pitch=3,roll=6); n.reach(1,(.46,-.30,1.52),bend=(.16,.05,-.1)); n.reach(-1,(-.30,-.02,.95),bend=(.14,.05,-.1)); tg=(.13,0,1.53); d=-3.2
if w=='C': n.head(yaw=-8,pitch=4,roll=-6); n.reach(1,(.05,-.42,1.42),bend=(.18,.05,-.14)); n.reach(-1,(-.30,-.02,.95),bend=(.14,.05,-.1)); tg=(.02,0,1.50); d=-3.0
n.eyes_mix('flat','happy',1,shift=(0,3)); aim(S['cam'],(0,d,1.60),tg,(0,-.3,1.55))
sc=bpy.context.scene; r=sc.render; r.engine='CYCLES'; c=sc.cycles; c.samples=s_; c.use_denoising=True; c.max_bounces=5; r.resolution_x=r.resolution_y=W; r.image_settings.file_format='PNG'
sc.view_settings.view_transform='Khronos PBR Neutral'; sc.view_settings.exposure=-.2
r.filepath=f'/home/claude/out/perfil/{w}.png'; bpy.ops.render.render(write_still=True)

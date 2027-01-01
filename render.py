import sys,os,argparse,importlib,bpy
a=argparse.ArgumentParser(); a.add_argument('scene');a.add_argument('--frames',default='0');a.add_argument('--w',type=int,default=1080);a.add_argument('--s',type=int,default=32);a.add_argument('--fps',type=int,default=30);a.add_argument('--out',default='out');A=a.parse_args()
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); FT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'anton.ttf')
if A.scene=='monday':
    M=importlib.import_module('monday'); S=M.build(FT); POSE=M.pose
else:
    import scenes,shots,gym,planner,nye,debt,bud2,pln3; B,POSE=(pln3.P3.get(A.scene) or bud2.B2.get(A.scene) or debt.DEBT.get(A.scene) or nye.NYE.get(A.scene) or planner.PLAN.get(A.scene) or gym.GYM.get(A.scene) or shots.SHOTS.get(A.scene) or scenes.SC[A.scene]); S=B()
sc=bpy.context.scene; r=sc.render; r.engine='CYCLES'; c=sc.cycles; c.device='CPU'; c.samples=A.s; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.max_bounces=5; c.diffuse_bounces=3; c.glossy_bounces=3; c.transparent_max_bounces=6; c.caustics_reflective=c.caustics_refractive=False; c.sample_clamp_indirect=3; c.use_adaptive_sampling=True
r.use_persistent_data=True; r.resolution_x=A.w; r.resolution_y=A.w*16//9; r.image_settings.file_format='JPEG'; r.image_settings.quality=95
sc.view_settings.view_transform='Khronos PBR Neutral'; sc.view_settings.exposure=float(os.environ.get('EXPO','-.35'))
F=[int(x) for x in A.frames.split(',') if x] if ',' in A.frames or '-' not in A.frames else range(int(A.frames.split('-')[0]),int(A.frames.split('-')[1])+1)
import time; os.makedirs(A.out,exist_ok=True)
for f in F:
    t0=time.time(); POSE(S,f/A.fps); r.filepath=os.path.abspath(f'{A.out}/f{f:04d}.jpg'); bpy.ops.render.render(write_still=True); print('FRAME',f,round(time.time()-t0,1),flush=True)

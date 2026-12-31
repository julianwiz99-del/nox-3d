from PIL import Image,ImageDraw,ImageFont,ImageFilter
import math
P='/home/claude/retro-video-engine/'; F=lambda n,s:ImageFont.truetype(f'{P}blender/{n}.ttf',s)
def grad(w,h,a,b):
    im=Image.new('RGB',(1,h)); [im.putpixel((0,y),tuple(int(a[i]+(b[i]-a[i])*y/h) for i in range(3))) for y in range(h)]; return im.resize((w,h))
# --- pantalla de Nox: aviso de Etsy
def lock(hr='11:40'):
    w,h=570,1164; im=grad(w,h,(24,34,74),(96,52,120)); d=ImageDraw.Draw(im); d.text((w/2,120),hr,font=F('mont800',140),fill='white',anchor='mm'); d.rounded_rectangle((14,250,w-14,760),56,fill='white'); l=Image.open(P+'public/logos/etsy.png').convert('RGBA').resize((190,190),Image.LANCZOS); im.paste(l,(44,282),l)
    d.text((262,340),'Etsy',font=F('mont800',84),fill=(20,20,24),anchor='lm'); d.text((262,430),'now',font=F('mont700',44),fill=(130,130,138),anchor='lm'); d.text((w/2,545),'You made a sale!',font=F('mont800',56),fill=(20,20,24),anchor='mm'); d.text((w/2,665),'+$19',font=F('mont800',150),fill=(12,140,62),anchor='mm'); return im
lock().save('tex/lock.png'); lock('4:05').save('tex/lockn.png')
# --- foto de Cancun
def beach():
    w,h=570,1164; im=grad(w,h,(70,180,250),(190,235,255)); d=ImageDraw.Draw(im); d.ellipse((360,90,510,240),fill=(255,214,60)); d.rectangle((0,560,w,860),fill=(10,170,190)); [d.rectangle((0,600+60*i,w,612+60*i),fill=(120,226,232)) for i in range(4)]; d.rectangle((0,840,w,h),fill=(250,222,160)); d.polygon([(110,1010),(140,1010),(210,470),(185,470)],fill=(140,90,50))
    for a in range(200,520,40): r=math.radians(a); d.line((198,470,198+190*math.cos(r),470+120*math.sin(r)+40),fill=(24,140,70),width=34)
    d.text((w/2,330),'CANCUN',font=F('anton',150),fill='white',anchor='mm',stroke_width=8,stroke_fill=(238,0,0)); return im
beach().save('tex/beach.png')
# --- presupuesto en los celulares de la gente
def bud():
    w,h=570,1164; im=Image.new('RGB',(w,h),'white'); d=ImageDraw.Draw(im); d.rectangle((0,0,w,330),fill=(0,150,80)); d.text((w/2,110),'2027',font=F('anton',130),fill='white',anchor='mm'); d.text((w/2,245),'BUDGET',font=F('anton',130),fill='white',anchor='mm')
    for i,(q,c) in enumerate(((.9,(243,86,0)),(.65,(10,120,240)),(.45,(238,0,0)),(.75,(0,150,80)),(.3,(240,180,40)))): y=390+150*i; d.rounded_rectangle((40,y,w-40,y+90),24,fill=(234,236,240)); d.rounded_rectangle((40,y,40+int((w-80)*q),y+90),24,fill=c)
    return im
bud().save('tex/bud.png')
# --- tele
W,H=1600,900
def slide():
    im=Image.new('RGB',(W,H),'white'); d=ImageDraw.Draw(im); d.rectangle((0,0,W,190),fill=(20,60,180)); d.text((W/2,95),'MILLIONAIRE BY 40',font=F('anton',150),fill='white',anchor='mm'); d.line((180,800,1450,800),fill=(20,20,24),width=12); d.line((180,800,180,270),fill=(20,20,24),width=12); p=[(200,780),(520,740),(800,690),(1040,540),(1330,300)]; d.line(p,fill=(238,0,0),width=34,joint='curve'); d.polygon([(1400,235),(1370,390),(1262,300)],fill=(238,0,0)); d.text((760,430),'STEP 1: ???',font=F('anton',130),fill=(20,20,24),anchor='mm'); return im
slide().save('tex/slide.png')
def flix():
    im=Image.new('RGB',(W,H),(0,0,0)); d=ImageDraw.Draw(im); l=Image.open('/mnt/user-data/uploads/81467707-image.png').convert('RGB'); l=l.crop((235,345,1240,635)); l=l.resize((560,int(560*l.height/l.width)),Image.LANCZOS); im.paste(l,(520,34)); d.text((W/2,262),"Who's watching?",font=F('mont700',92),fill='white',anchor='mm')
    for i,(c,n) in enumerate((((243,86,0),'You'),((30,110,230),'Future Millionaire'))):
        x=250+640*i; y=340; q=400; d.rounded_rectangle((x,y,x+q,y+q),26,fill=c); [d.ellipse((x+q*a-28,y+130,x+q*a+28,y+186),fill='white') for a in(.3,.7)]; d.arc((x+90,y+140,x+q-90,y+320),20,160,fill='white',width=24)
        if i: d.rounded_rectangle((x-18,y-18,x+q+18,y+q+18),36,outline='white',width=14)
        d.text((x+q/2,y+q+72),n,font=F('mont800',70),fill='white' if i else (190,190,190),anchor='mm')
    return im
flix().save('tex/flix.png')
ims=[Image.open('tex/%s.png'%n).convert('RGB') for n in('lock','beach','bud','slide','flix')]; s=Image.new('RGB',(2200,560)); x=0
for i in ims: i=i.resize((int(i.width*540/i.height),540)); s.paste(i,(x,0)); x+=i.width+10
s.save('/home/claude/r03/tex.jpg')

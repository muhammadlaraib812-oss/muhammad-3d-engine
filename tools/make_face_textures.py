"""v9 face textures: 2048px, drawn at 4096 and downscaled (supersampled AA).
Separate base (cheeks/mouth/freckles) and eyes layers so blink/eye-look can
animate ONLY the eyes, never squash the whole face. Run: python3 tools/make_face_textures.py"""
from PIL import Image, ImageDraw, ImageFilter
import math, os
S=4096; OUT=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'assets')
DARK=(43,26,18,255); BROWN=(92,52,28,255)
def canvas(): return Image.new('RGBA',(S,S),(0,0,0,0))
def save(im,name): im.resize((2048,2048),Image.LANCZOS).save(os.path.join(OUT,name)); print(name)
def blush(d,cx,cy,rx,ry):
    for i in range(18,0,-1):  # soft radial blush, no hard ellipse edge
        f=i/18; d.ellipse([cx-rx*f,cy-ry*f,cx+rx*f,cy+ry*f],fill=(255,150,165,int(13*(1-f)+4)))
def freckles(d):
    for cx,cy in [(1500,2720),(1620,2780),(1740,2720),(2360,2720),(2480,2780),(2600,2720)]:
        d.ellipse([cx-22,cy-16,cx+22,cy+16],fill=(190,120,80,120))
def mouth(d,kind):
    cx,cy=2048,3080
    if kind=='smile': d.arc([cx-430,cy-330,cx+430,cy+330],15,165,fill=(150,55,60,255),width=95)
    elif kind=='happy':
        d.pieslice([cx-560,cy-430,cx+560,cy+560],0,180,fill=(128,38,48,255))
        d.pieslice([cx-470,cy-430,cx+470,cy+80],0,180,fill=(255,255,255,255))  # teeth
        for x in (-235,0,235): d.line([cx+x,cy-30,cx+x,cy+95],fill=(215,205,200,255),width=18)
        d.ellipse([cx-300,cy+170,cx+300,cy+520],fill=(255,105,135,255))  # tongue
        d.ellipse([cx-190,cy+230,cx+40,cy+360],fill=(255,155,170,160))
    elif kind=='surprise':
        d.ellipse([cx-250,cy-330,cx+250,cy+390],fill=(128,38,48,255))
        d.ellipse([cx-150,cy+80,cx+150,cy+330],fill=(255,105,135,255))
    else: d.arc([cx-260,cy-220,cx+260,cy+220],20,160,fill=(150,55,60,255),width=70)
def eye(d,cx,cy,kind):
    if kind=='happy':  # joyful arc + lashes
        d.arc([cx-430,cy-260,cx+430,cy+520],180,360,fill=DARK,width=150)
        for a in (200,245,290,335):
            r=math.radians(a); d.line([cx+430*math.cos(r),cy+130+390*math.sin(r),cx+520*math.cos(r),cy+130+470*math.sin(r)],fill=DARK,width=55)
        return
    if kind=='sleep':  # closed curved lash line
        d.arc([cx-420,cy-420,cx+420,cy+260],25,155,fill=DARK,width=110)
        for dx in (-300,-100,100,300): d.line([cx+dx,cy+95,cx+dx*1.15,cy+210],fill=DARK,width=48)
        return
    big=1.22 if kind=='surprise' else 1.0
    rx,ry=int(330*big),int(430*big)
    d.ellipse([cx-rx,cy-ry,cx+rx,cy+ry],fill=(255,255,255,255))  # sclera
    for i in range(10,0,-1):  # iris radial gradient brown->amber
        f=i/10; col=(int(70+120*(1-f)),int(38+62*(1-f)),int(18+25*(1-f)),255)
        d.ellipse([cx-rx*.72*f,cy-ry*.78*f,cx+rx*.72*f,cy+ry*.78*f],fill=col)
    d.ellipse([cx-rx*.34,cy-ry*.40,cx+rx*.34,cy+ry*.40],fill=(18,10,8,255))  # pupil
    d.ellipse([cx-rx*.48,cy-ry*.62,cx-rx*.08,cy-ry*.22],fill=(255,255,255,255))  # key highlight
    d.ellipse([cx+rx*.18,cy+ry*.25,cx+rx*.42,cy+ry*.49],fill=(255,255,255,220))  # bounce highlight
    d.arc([cx-rx,cy-ry,cx+rx,cy+ry],180,360,fill=DARK,width=95)  # upper lash line
    for a in (195,235,275,315,350):
        r=math.radians(a); d.line([cx+rx*math.cos(r),cy+ry*math.sin(r),cx+(rx+85)*math.cos(r),cy+(ry+85)*math.sin(r)],fill=DARK,width=42)
for expr in ('smile','happy','surprise','sleep'):
    base=canvas(); d=ImageDraw.Draw(base)
    blush(d,1050,2780,520,250); blush(d,3046,2780,520,250); freckles(d); mouth(d,expr)
    save(base.filter(ImageFilter.GaussianBlur(2)),f'face_{expr}.png')
    eyes=canvas(); d=ImageDraw.Draw(eyes); eye(d,1320,2050,expr); eye(d,2776,2050,expr)
    save(eyes,f'eyes_{expr}.png')

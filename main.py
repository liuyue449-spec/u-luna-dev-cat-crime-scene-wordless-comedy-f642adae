#!/usr/bin/env python3
"""Wordless gag: a proud cat, an overturned flowerpot, and a trail of
muddy pawprints marked with blank evidence tents. No text anywhere."""
import math, os, random
from PIL import Image, ImageDraw, ImageFilter

S = 2                      # supersample
W = H = 1024
img = Image.new("RGB", (W*S, H*S), (247, 232, 205))
d = ImageDraw.Draw(img, "RGBA")
random.seed(7)

def sc(v): return v*S
def box(x0,y0,x1,y1): return [sc(x0),sc(y0),sc(x1),sc(y1)]
def ell(x0,y0,x1,y1,**k): d.ellipse(box(x0,y0,x1,y1), **k)
def poly(pts,**k): d.polygon([(sc(x),sc(y)) for x,y in pts], **k)
def line(pts,w=4,**k): d.line([(sc(x),sc(y)) for x,y in pts], width=int(sc(w)), **k)
def arc(x0,y0,x1,y1,a,b,w=5,**k): d.arc(box(x0,y0,x1,y1),a,b,width=int(sc(w)),**k)

INK=(74,48,38)

# ---------- room ----------
d.rectangle(box(0,0,1024,640), fill=(247,232,205))          # wall
d.rectangle(box(0,640,1024,1024), fill=(196,138,92))        # floor
for i,y in enumerate(range(668,1024,58)):                   # planks
    line([(0,y),(1024,y)],3,fill=(168,110,70,160))
    x=(i*337)%1024; line([(x,y),(x,y+58)],3,fill=(168,110,70,140))
d.rectangle(box(0,622,1024,644), fill=(255,248,232))        # baseboard
line([(0,644),(1024,644)],3,fill=(210,180,140))

# window with morning light (left)
d.rounded_rectangle(box(66,74,356,470),radius=sc(14),fill=(255,251,238),outline=(176,132,92),width=int(sc(10)))
d.rectangle(box(88,96,334,448), fill=(188,224,232))
ell(120,120,210,210,fill=(255,236,160))                     # sun
for cx,cy,r in [(250,150,42),(292,166,34),(150,330,38),(196,344,30)]:
    ell(cx-r,cy-r*0.55,cx+r,cy+r*0.55,fill=(255,255,255,215))
line([(211,96),(211,448)],9,fill=(255,251,238))
line([(88,272),(334,272)],9,fill=(255,251,238))
# light shaft
poly([(90,448),(340,448),(640,760),(300,760)],fill=(255,240,180,64))
# sill plant silhouette pot (empty spot where the pot used to live)
d.rectangle(box(52,470,372,492),fill=(214,164,112))
ell(150,438,272,478,fill=(226,196,150))                     # dust ring of missing pot
arc(150,438,272,478,0,360,4,fill=(190,152,104))

# picture frame, crooked (collateral damage)
frame=Image.new("RGBA",(int(sc(240)),int(sc(190))),(0,0,0,0)); fd=ImageDraw.Draw(frame)
fd.rounded_rectangle([0,0,sc(240),sc(190)],radius=sc(8),fill=(255,250,238),outline=(150,96,64),width=int(sc(12)))
fd.ellipse(box(78,38,162,122),fill=(244,183,96))
fd.polygon([(sc(24),sc(168)),(sc(92),sc(96)),(sc(140),sc(140)),(sc(176),sc(104)),(sc(218),sc(168))],fill=(139,184,140))
img.paste(frame.rotate(7,expand=True,resample=Image.BICUBIC),(int(sc(768)),int(sc(56))),frame.rotate(7,expand=True,resample=Image.BICUBIC))
d=ImageDraw.Draw(img,"RGBA")

# rug
ell(120,700,950,985,fill=(178,84,72))
ell(150,720,920,965,fill=(196,102,84))
ell(205,748,865,938,fill=(222,150,116))
for a in range(0,360,10):
    x=535+392*math.cos(math.radians(a)); y=843+128*math.sin(math.radians(a))
    ell(x-7,y-4,x+7,y+4,fill=(255,226,180,170))

# soft shadows
ell(470,852,860,935,fill=(90,50,30,70))
ell(120,800,520,900,fill=(90,50,30,60))

# ---------- overturned flowerpot (left foreground, on its side) ----------
# soil spill first (under pot mouth, fanning toward the cat)
for cx,cy,rx,ry in [(360,872,210,58),(470,896,160,44),(240,896,140,40),(560,916,120,32)]:
    ell(cx-rx,cy-ry,cx+rx,cy+ry,fill=(92,62,42))
for _ in range(260):
    x=random.gauss(380,170); y=random.gauss(884,36)
    if 80<x<700 and 820<y<960:
        r=random.uniform(2,7); ell(x-r,y-r*0.6,x+r,y+r*0.6,
            fill=random.choice([(70,46,30),(112,78,50),(132,96,62),(58,38,26)]))
# sprawled plant: stems + leaves out of the pot mouth
def leaf(cx,cy,ang,L,wd,col):
    pts=[]
    for t in [i/12 for i in range(13)]:
        wdt=math.sin(math.pi*t)*wd
        pts.append((cx+math.cos(ang)*L*t-math.sin(ang)*wdt, cy+math.sin(ang)*L*t+math.cos(ang)*wdt))
    for t in [i/12 for i in range(12,-1,-1)]:
        wdt=math.sin(math.pi*t)*wd
        pts.append((cx+math.cos(ang)*L*t+math.sin(ang)*wdt, cy+math.sin(ang)*L*t-math.cos(ang)*wdt))
    poly(pts,fill=col)
    line([(cx,cy),(cx+math.cos(ang)*L*0.92,cy+math.sin(ang)*L*0.92)],3,fill=(52,110,64,180))
for ang,L in [(2.75,170),(3.05,200),(-2.95,150),(2.45,140),(-2.6,120)]:
    sx,sy=368,800
    ex,ey=sx+math.cos(ang)*L*0.55, sy+math.sin(ang)*L*0.55
    line([(sx,sy),(ex,ey)],7,fill=(66,128,76))
    leaf(ex,ey,ang,L*0.62,30,(84,158,92) if L%2 else (66,140,80))
# one pink flower face-down in the soil
for a in range(0,360,72):
    x=468+30*math.cos(math.radians(a)); y=812+17*math.sin(math.radians(a))
    ell(x-24,y-15,x+24,y+15,fill=(244,140,168))
ell(450,796,486,828,fill=(255,206,84))

# pot body: lying on side, mouth facing right toward cat
pot=Image.new("RGBA",(int(sc(360)),int(sc(300))),(0,0,0,0)); pd=ImageDraw.Draw(pot)
pd.polygon([(sc(58),sc(78)),(sc(300),sc(18)),(sc(300),sc(282)),(sc(58),sc(222))],fill=(198,104,66))
pd.polygon([(sc(58),sc(78)),(sc(300),sc(18)),(sc(300),sc(74)),(sc(58),sc(118))],fill=(220,130,86))
pd.rectangle([sc(272),sc(8),sc(330),sc(292)],fill=(222,132,84))       # rim band
pd.ellipse([sc(292),sc(8),sc(356),sc(292)],fill=(120,74,48))          # mouth opening
pd.ellipse([sc(306),sc(30),sc(348),sc(270)],fill=(84,54,36))          # soil inside

pd.ellipse([sc(34),sc(74),sc(84),sc(226)],fill=(180,90,56))
for yy in (120,190): pd.arc([sc(60),sc(yy-70),sc(300),sc(yy+70)],300,60,width=int(sc(6)),fill=(172,84,52,120))
pot=pot.rotate(-9,expand=True,resample=Image.BICUBIC)
img.paste(pot,(int(sc(38)),int(sc(596))),pot); d=ImageDraw.Draw(img,"RGBA")
# broken shard beside pot
poly([(150,892),(226,866),(240,906),(178,922)],fill=(206,112,70))
poly([(150,892),(226,866),(214,892)],fill=(226,140,92))

# ---------- muddy pawprint trail: pot -> cat ----------
def pawprint(cx,cy,ang,s=1.0,alpha=235):
    ca,sa=math.cos(ang),math.sin(ang)
    def tr(x,y): return (cx+(x*ca-y*sa)*s, cy+(x*sa+y*ca)*s*0.72)
    pad=[tr(16*math.cos(t),13*math.sin(t)) for t in [i*math.pi/8 for i in range(16)]]
    poly(pad,fill=(74,50,34,alpha))
    for dx,dy in [(-17,-15),(-6,-21),(6,-21),(17,-15)]:
        x,y=tr(dx,dy); ell(x-6*s,y-5*s,x+6*s,y+5*s,fill=(74,50,34,alpha))

# blank yellow evidence tents (no numbers, no letters)
def tent(cx,cy,s=1.0):
    poly([(cx-34*s,cy),(cx,cy-58*s),(cx+34*s,cy)],fill=(250,205,52),outline=(196,150,20))
    poly([(cx,cy-58*s),(cx+34*s,cy),(cx+12*s,cy)],fill=(232,182,34))
    ell(cx-40*s,cy-5*s,cx+40*s,cy+8*s,fill=(90,50,30,55))

# ---------- the cat: sitting tall, proud, innocent ----------
ORANGE=(240,152,72); DARK=(206,112,46); CREAM=(255,238,214)
# haunches + body
ell(520,612,700,905,fill=ORANGE)                                    # left haunch
ell(716,612,880,905,fill=ORANGE)                                    # right haunch
poly([(560,880),(586,540),(660,452),(790,452),(852,560),(862,880)],fill=ORANGE)
ell(560,452,862,760,fill=ORANGE)
# chest cream bib
poly([(648,880),(656,560),(712,486),(772,560),(784,880)],fill=CREAM)
ell(648,540,784,700,fill=CREAM)
# front legs: straight, formal, paws together
for x in (664,740):
    d.rounded_rectangle(box(x,668,x+52,892),radius=sc(24),fill=ORANGE)
    ell(x-4,862,x+58,906,fill=ORANGE)
    for tx in (x+16,x+34): line([(tx,878),(tx,898)],4,fill=(170,96,44))
# left paw stretched out, resting ON the pot rim (caught in the act)
line([(618,640),(470,700),(398,724)],46,fill=ORANGE)
ell(352,694,446,756,fill=ORANGE)
for tx in (372,396,420): line([(tx,724),(tx-4,746)],5,fill=(170,96,44))
ell(368,706,404,734,fill=(92,62,42,190))                            # soil on that paw
# right front paw has soil too
ell(748,872,786,900,fill=(92,62,42,170))

# tail curled neatly around the front paws, tip up at the side
arc(500,780,900,950,8,172,40,fill=ORANGE)
for a in range(28,160,24):
    x=700+200*math.cos(math.radians(a)); y=865+85*math.sin(math.radians(a))
    line([(x-8,y-15),(x+8,y+15)],12,fill=DARK)
ell(486,842,552,898,fill=ORANGE); arc(496,848,542,892,190,320,9,fill=DARK)
# head
ell(566,238,858,540,fill=ORANGE)
# ears
poly([(596,330),(586,168),(700,252)],fill=ORANGE)
poly([(828,330),(838,168),(724,252)],fill=ORANGE)
poly([(612,306),(606,208),(672,258)],fill=(250,178,168))
poly([(812,306),(818,208),(752,258)],fill=(250,178,168))
# forehead stripes
for x in (668,712,756): line([(x,262),(x,316)],13,fill=DARK)
for x,y in [(592,392),(600,446),(832,392),(824,446)]:
    line([(x,y),(x+(34 if x<712 else -34),y+10)],11,fill=DARK)
# muzzle
ell(634,404,790,522,fill=CREAM)
# smug closed eyes, looking away (curved lids, raised brows)
arc(606,348,690,412,15,165,9,fill=INK)
arc(734,348,818,412,15,165,9,fill=INK)
arc(612,330,684,378,200,330,6,fill=(170,96,44))
arc(740,330,812,378,210,340,6,fill=(170,96,44))
# nose + tiny smug mouth
poly([(694,438),(730,438),(712,462)],fill=(226,110,120))
arc(678,452,714,492,10,150,6,fill=INK)
arc(712,452,750,492,30,170,6,fill=INK)
# whiskers
for y,dy in [(440,-14),(462,0),(484,16)]:
    line([(640,y),(512,y+dy)],4,fill=(255,252,246))
    line([(784,y),(912,y+dy)],4,fill=(255,252,246))
# soil smudge on cheek + leaf stuck on head
leaf(640,262,-2.25,86,24,(84,158,92))
# the flower, worn as a hat
for a in range(0,360,60):
    x=792+34*math.cos(math.radians(a)); y=224+26*math.sin(math.radians(a))
    ell(x-27,y-20,x+27,y+20,fill=(244,140,168))
ell(770,200,814,248,fill=(255,206,84))
ell(784,214,800,234,fill=(240,170,60))

# evidence in the foreground, in front of everything
pawprint(452,956,-0.5,1.35); pawprint(556,930,0.45,1.4)
pawprint(648,960,-0.4,1.45)
tent(386,976,1.05); tent(604,896,0.85); tent(748,976,1.1)
# sprawled plant leaves spilling from the pot mouth onto the floor
for ang,L in [(2.9,150),(3.25,175),(-2.85,130),(2.55,120)]:
    sx,sy=392,812
    ex,ey=sx+math.cos(ang)*L*0.5, sy+math.sin(ang)*L*0.5
    line([(sx,sy),(ex,ey)],7,fill=(66,128,76))
    leaf(ex,ey,ang,L*0.66,32,(84,158,92))
leaf(300,902,3.0,120,30,(66,140,80)); leaf(470,902,0.25,110,28,(84,158,92))
# floating dust motes in the light
for _ in range(40):
    x,y=random.uniform(120,640),random.uniform(200,760); r=random.uniform(2,5)
    ell(x-r,y-r,x+r,y+r,fill=(255,246,210,120))

out = img.resize((W,H), Image.LANCZOS)
os.makedirs("/output", exist_ok=True)
out.save("/output/entry.png")
print("wrote /output/entry.png", out.size)

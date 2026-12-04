from pathlib import Path
from PIL import Image, ImageDraw
from math import sin, cos, pi
import random
out=Path(__file__).parent/'assets'
out.mkdir(exist_ok=True)
im=Image.new('RGB',(1280,628),(19,21,23))
d=ImageDraw.Draw(im)
d.rounded_rectangle((4,4,1275,623),radius=24,fill=(187,188,181))
rng=random.Random(42)
for _ in range(22000):
 x,y=rng.randrange(10,1270),rng.randrange(10,618)
 c=rng.randrange(145,209);d.point((x,y),fill=(c,c,c-4))
d.rounded_rectangle((15,15,1264,612),radius=19,fill=(172,114,232))
d.rounded_rectangle((19,19,1260,608),radius=16,fill=(18,20,23))
for x in (29,1250):
 for y in (29,598):
  d.ellipse((x-5,y-5,x+5,y+5),fill=(103,107,108))
  d.line((x-3,y+2,x+3,y-2),fill=(26,28,29),width=2)
im.save(out/'panel.png')
size=124
strip=Image.new('RGBA',(size,size*101))
for n in range(101):
 im=Image.new('RGBA',(size,size))
 d=ImageDraw.Draw(im);x=y=62
 for j in range(11):
  a=(-225+j*27)*pi/180
  d.line((x+54*cos(a),y+54*sin(a),x+59*cos(a),y+59*sin(a)),fill=(161,161,157),width=2)
 def disk(cx,cy,r,c):
  d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=c)
 disk(x+2,y+5,47,(5,5,6));disk(x,y,46,(114,116,115));disk(x,y,44,(25,27,29))
 for j in range(36):
  a=j*2*pi/36
  d.line((x+39*cos(a),y+39*sin(a),x+43*cos(a),y+43*sin(a)),fill=(57,59,61),width=2)
 disk(x,y,36,(39,41,43));disk(x-2,y-3,32,(44,46,48))
 a=(-225+270*n/100)*pi/180
 d.line((x+18*cos(a),y+18*sin(a),x+33*cos(a),y+33*sin(a)),fill=(244,240,224),width=3)
 strip.paste(im,(0,n*size))
strip.save(out/'clone-knob.png')

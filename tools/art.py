"""Original indexed pixel drawings. Each 96px frame is aligned to (48,90)."""
from PIL import Image, ImageDraw, ImageOps, ImageFilter
import math, random, shutil, subprocess
from pathlib import Path
random.seed(40)
out=Path("assets")
ff=shutil.which("ffmpeg") or next(Path("D:/Tools").glob("ffmpeg*/bin/ffmpeg.exe"))
def save_jxl(image,name):
 data=subprocess.run([str(ff),"-v","error","-f","rawvideo","-pixel_format","rgba",
                      "-video_size",f"{image.width}x{image.height}","-i","pipe:0",
                      "-frames:v","1","-c:v","libjxl","-distance","0","-effort","8",
                      "-f","image2pipe","pipe:1"],input=image.tobytes(),stdout=subprocess.PIPE,check=True)
 (out/(name+".jxl")).write_bytes(data.stdout)

atlas=Image.new("RGBA",(960,1920))
ink="241c49"; hair="8584ec"; deep="4d459d"; light="b2cdff"; pink="e19bff"; skin="ffdfd3"; white="fff9ef"; gold="ffcf72"; navy="39356d"; sky="76ecff"
def c(v):return "#"+v
def begin(x=0,y=0):
 global im,d,ox,oy
 im=Image.new("RGBA",(96,96));d=ImageDraw.Draw(im);ox=x;oy=y
def pts(a):return [(int(x+ox),int(y+oy)) for x,y in zip(a[::2],a[1::2])]
def poly(col,*a):d.polygon(pts(a),c(col))
def line(col,*a,w=1):d.line(pts(a),c(col),w)
def box(col,x,y,w,h):d.rectangle(pts((x,y,x+w-1,y+h-1)),c(col))
def oval(col,x,y,w,h):d.ellipse(pts((x,y,x+w-1,y+h-1)),c(col))
def star(x,y,r,col=white):
 poly(col,x,y-r,x+r//4,y-r//4,x+r,y,x+r//4,y+r//4,x,y+r,x-r//4,y+r//4,x-r,y,x-r//4,y-r//4)
def finish(n,mirror=False,outline=True):
 if outline:
  a=im.getchannel("A").filter(ImageFilter.MaxFilter(3))
  base=Image.new("RGBA",im.size,c(ink));base.putalpha(a);base.alpha_composite(im)
 else:base=im
 atlas.paste(base,(n%10*96,n//10*96))
 if mirror:
  m=n+20;atlas.paste(ImageOps.mirror(base),(m%10*96,m//10*96))
def gemini(n,rear=False):
 global ox,oy
 running=4<=n<=9; sit=n==16; dash=n==14; hit=n in [12,13]; air=n in [10,11]
 bob=[0,1,1,0,1,-1,-2,1,-1,-2,-2,0,1,2,4,-2,-4,2][n]
 begin(16,29+bob)
 wave=[0,-2,0,2][n%4]
 # tail, windblown locks, ribbon tails
 trail=8 if dash else (3 if running else 0)
 if not rear:
  for i,col in [(7,ink),(5,hair),(3,pink)]:
   line(col,30,45,21,51,12-trail,49+wave,9-trail,43+wave,11-trail,40+wave,w=i)
  poly(deep,18,20,45,19,47,39,54,48+wave,44,45,46,52,28,47,15-trail,53,18-trail,48,5-trail,47+wave,11-trail,44,4-trail,41+wave,13-trail,39)
  poly(hair,17,22,43,19,47,39,51,45,41,39,27,42,16-trail,49,18-trail,45,7-trail,46+wave,14-trail,42,7-trail,41+wave,14-trail,37)
  poly(pink,14-trail,39,7-trail,41+wave,15-trail,42,10-trail,45+wave,18-trail,43,23,38)
  line(light,18,29,16-trail,38,12-trail,40)
  poly(navy,29,41,14-trail,45,8-trail,54,22,50,25,55,32,49)
  line(gold,9-trail,53,20,49,24,52)
 # articulated legs, cuffs and boots
 step=[0,5,8,0,-5,-8][n%6] if running else 1
 if air or dash:step=7
 for sign in [-1,1]:
  x=32+sign*4; y=59-bob
  tx=x+sign*step
  if sit:tx+=6;y-=3
  if air or (running and n%3==1) or dash:
   if sign<0:y-=5
  line(ink,x,44,tx,y-2,w=7);line(skin,x,45,tx,y-2,w=5)
  box(navy,tx-2,y-8,5,5);box(white,tx-2,y-6,6,5);box("b8a4df",tx-2,y-6,2,5)
  box(ink,tx-3,y-2,9,4);box(navy,tx-2,y-2,7,3);box(light,tx-2,y,7,1);box(gold,tx+1,y-2,2,1)
 poly(ink,23,32,41,32,39,42,45,49,36,48,31,51,20,48,25,41)
 poly(white,23,46,42,46,44,48,35,47,31,50,21,48)
 poly(navy,26,35,39,35,37,41,42,46,34,46,31,49,22,46,27,40)
 poly("9054c8",26,42,31,44,28,48,23,46)
 line(gold,24,45,32,42,40,45);star(32,42,3);star(33,36,3,sky)
 for sign in [-1,1]:
  x=32+8*sign; tx=x+sign*3; ty=44
  if running:tx+=step*sign;ty-=3
  if hit or dash:tx+=sign*7;ty=36 if n!=13 else 32
  if n==15:tx+=sign*5;ty=27
  if sit:tx=32+sign*3;ty=43
  line(ink,x,35,tx,ty,w=8);line(white,x,35,tx,ty,w=6)
  oval(ink,tx-4,ty-3,9,8);oval(navy,tx-3,ty-2,7,5);line(gold,tx-2,ty-1,tx+2,ty-1)
  oval(skin,tx-1,ty+1,4,3)
 # head incl ears
 if not rear:
  ox+=3 if running or hit or dash else 0
 oy-=1
 for x,side in [(16,-1),(46,1)]:
  poly(deep,x-side*2,17,x+side*1,2,x-side*12,9)
  poly(hair,x-side*3,15,x+side*1,2,x-side*11,9)
  poly("f48eb9",x-side*3,14,x,5,x-side*8,10)
  poly("ffdef2",x-side*4,14,x-side*2,8,x-side*8,12)
  oval(deep,x-5,13,11,11);oval(hair,x-4,13,9,8)
 if rear:
  # Rear walk. The twin buns and tapered ombré hair cover the back of the coat.
  oval(deep,15,6,34,29);oval(hair,16,5,32,27)
  poly(deep,16,19,19,30,14,40+wave,10,42+wave,18,44,25,40,24,47,33,43,39,46,38,41,47,44,53,40,47,36,46,18)
  poly(hair,17,18,21,30,16,40+wave,12,42+wave,19,42,28,36,25,45,33,41,38,44,36,36,46,42,50,41,45,36,45,18)
  poly("ad86f4",17,40+wave,25,31,23,38,29,34,25,44,34,38,37,43,36,35,44,40,38,31,46,39,50,41,45,41,36,37,36,42,30,40,26,44,28,36)
  line(light,19,18,23,11,30,8,37,9,44,14);line(light,25,14,27,15,30,13,33,15,38,13,w=2)
  line(pink,16,41,22,39,23,37);line(pink,40,38,44,41,48,41)
  line(hair,30,7,29,4,31,1,35,0,37,1,w=2)
  for x in (15,47):
   oval(deep,x-5,13,11,11);oval(hair,x-4,13,9,8);line(light,x-3,16,x,14,x+2,15)
  star(17,16,6,gold);star(17,16,4,white);star(17,16,3,sky)
  finish(76+n)
  return
 oval(deep,15,6,34,29);oval(hair,16,5,32,27)
 oval("e994a0",21,13,26,22);oval(skin,22,14,25,21)
 for x,col,b in [(28,"d53a81","ff89bd"),(40,"be682b","ffc142")]:
  box("f89ca1",x-2,29,4,1)
  if n in (3,16,17):line(ink,x-2,26,x+1,25,x+3,26);continue
  box(white,x-2,23,6,6);box(ink,x-2,22,6,2);box(ink,x-3,22,2,1)
  box("462548",x-1,24,5,5);box(col,x,24,4,5);box(b,x,27,4,2)
  box(white,x,24,2,2);box(white,x+3,27,1,1)
 line("a45563",34,31,36,31)
 for col,h in [(deep,1),(hair,0)]:
  oy+=h
  poly(col,16,17,23,9,36,7,46,12,47,21,41,16,42,21,34,15,37,22,32,20,30,17,30,22,26,20,25,17,23,26,26,31,21,30,23,34,17,30)
  oy-=h
 poly("736bd7",18,18,24,10,21,21,21,28,19,25)
 line(light,19,16,22,11,28,8,34,7,38,8)
 line(light,26,13,25,15,27,14,28,15,28,13,w=2)
 line(light,32,11,33,13,35,12,36,13,36,11,w=2)
 line(hair,30,7,29,4,31,1,35,0,37,1,w=2)
 star(44,14,7,ink);star(44,14,6,gold);star(44,14,5,white)
 poly("ae49dc",44,14,48,14,45,15,44,18);poly(sky,44,14,40,14,43,13,44,10)
 star(39,18,2);star(19,28,2,gold)
 finish(n,True)
 if running:
  gemini(n,True)
for i in range(18):gemini(i)
# enemies
for f in range(4):
 begin(0, [0,1,2,1][f])
 for i in [-1,1]:
  line(ink,48+i*9,80,48+i*(13+f),87-f,w=5)
  poly("178e87",47,68,48+i*18,54,48+i*13,66)
  line("bfe961",47,68,48+i*15,57,w=2)
 oval("146075",31,62,34,25);oval("40c897",31,62,33,20);oval("acf480",35,62,24,9)
 oval(ink,37,70,23,12)
 for x in (42,52):box("ffe887",x,73,3,5)
 star(47,64,5,"ff8d4b");star(47,63,3,white)
 finish(40+f)
 begin(0,-f)
 for s in (-1,1):
  poly("9649b6",48,69,48+s*22,55+f*6,48+s*18,71,48+s*23,74,48+s*11,78)
  line("ff98de",48+s*21,57+f*6,48+s*16,68,48+s*12,72,w=3)
 oval("584395",34,56,28,26);oval(ink,38,64,20,14)
 star(48,70,6,"ff5b9b");star(48,70,3)
 line(gold,36,65,48,60,60,65,w=2);star(48,58,4,gold)
 finish(44+f)
 for boss in range(2):
  begin(0,-f)
  plum=["b64747","533697"][boss];mid=["ff9154","9967ff"][boss];hi=["ffedac","84ebff"][boss]
  for s in (-1,1):
   if boss==0:
    for i in range(5):
     x=48+s*(44-3*i);y=8+12*i+f*4
     poly(ink,48,53,x,y,x+s*2,y+21,48+s*20,77)
     poly(plum,48,53,x,y+3,x+s,y+19,48+s*20,75)
     poly(mid,48+s*21,54,x,y+3,x+s,y+15)
     line(hi,x,y+4,x,y+12,48+s*17,59+i*3,w=2)
   else:
    for i in range(3):
     x=48+s*(42-i*10)
     line(plum,48,34,x,47,x-s*6,68,x+s*3,79-f*3,w=7)
     line(hi,48,34,x,47,x-s*6,68,x+s*3,79-f*3,w=2)
     star(x,78-f*3,5,gold)
   oval(ink,40+s*12,76,16,12);star(48+s*12,80,6,gold)
  oval(plum,26,34,44,49);oval(mid,31,33,34,41)
  for i in range(3):poly(hi,31,51+i*7,48,61+i*7,65,51+i*7,48,68+i*7)
  oval(ink,24,21,48,39);oval(plum,25,19,46,36);oval(ink,29,27,38,28)
  for s in [-1,1]:
   poly(mid,48+s*4,33,48+s*27,13,48+s*21,38,48+s*15,47)
   poly(hi,48+s*5,34,48+s*25,16,48+s*20,29)
   poly(white,48+s*4,39,48+s*17,34,48+s*11,43,48+s*6,43)
   star(48+s*10,40,3,"ff3376")
  poly(gold,35,24,32,8,41,17,48,4,55,17,64,8,61,24,48,30)
  star(48,21,8,ink);star(48,21,6,hi);star(48,21,3)
  star(48,47,6,gold);star(48,65,9,ink);star(48,65,7,hi);star(48,65,3)
  finish(48+4*boss+f)
# props
begin()
for x in (24,68):
 box(ink,x,52,4,38);star(x+2,52,4,gold);box(gold,x+1,55,1,30)
for y in [56,63,70]:
 box("793c3e",23,y,50,6);box("c16d44",24,y,48,4);box("ffb96c",24,y,48,1)
box(ink,19,76,58,5);box("fb9952",20,75,56,3)
for x in (20,71):box(navy,x,69,5,20);box(gold,x,70,5,2)
star(48,63,7,ink);star(48,63,5,gold)
finish(56)
begin()
box("cf854d",24,49,48,41);box("f3b967",25,50,46,35);box("ffdf91",44,50,8,12)
box("b67048",21,51,54,9);box("ffd789",21,50,54,7);box("7e4f43",38,66,20,4)
box(white,41,67,2,2);box(gold,53,67,2,2);line("955842",63,80,66,77,69,80);box("955842",65,78,2,5)
finish(57)
begin()
for s in [-1,1]:
 x=48+s*22;box(navy,x-3,34,7,56);box(gold,x-1,35,2,55);box(gold,x-5,85,11,4)
 line(navy,x,35,48,14,w=8);line(gold,x,35,48,14,w=2);star(x,34,5,gold)
star(48,16,9,gold);star(48,16,6,sky)
finish(58)
begin()
box(navy,46,20,4,70);box(gold,48,20,1,70)
line(navy,48,24,57,14,68,14,73,19,w=3)
box(gold,68,23,10,14);box("fffeb4",70,24,6,12);box(navy,66,21,14,3);star(73,37,3,gold)
finish(59)
def icon(i):
 begin()
 if i==0:
  oval(white,39,70,18,18);oval("ff4073",41,73,14,13);box(white,44,67,8,7);box(gold,43,65,10,4)
  box(white,47,75,2,8);box(white,44,78,8,2)
 if i==1:
  oval(navy,38,69,20,19);oval("8283be",41,72,7,5);line(gold,47,70,50,65,55,65,w=2);star(56,65,4,"ff9166")
 if i==2:
  box("3b565e",36,79,24,7);box("83b89d",39,75,18,6);box("ff3961",44,72,8,4);box(gold,37,82,22,2)
 if i==3:
  box("f2ad5f",37,67,22,20);box("ffe792",46,67,4,8);box("9e623e",39,78,17,2)
 if i in (4,5):
  for k in range(3):
   x=37+k*6;poly([sky,pink][i-4],x,84,x+3,73,x+10,67,x+5,77,x+1,86)
   line(white,x+1,82,x+4,74,x+8,70)
 if i==6:
  star(48,76,13,white)
  for j,col in enumerate([sky,"ff80ea",gold,"9188ff"]):
   a=[(48,65),(59,76),(48,87),(37,76)]
   poly(col,48,76,*a[j],48+[3,3,-3,-3][j],76+[-3,3,3,-3][j])
 if i==7:star(48,76,11)
 if i==8:
  oval("d12a55",38,66,21,21);oval("ff4a61",39,66,19,16);oval("ffaf98",42,68,9,5);box(white,43,69,4,3)
 if i==9:
  box(gold,39,74,18,13);d.arc(pts((42,65,54,81)),180,360,c(white),3);box(ink,47,78,3,5)
 finish(i+60)
for i in range(10):icon(i)
for n in range(3):
 begin()
 for j in range(1+n):
  x=20+7*j
  poly([sky,pink,gold][n],x,18,70,32+j*6,84,55,69,74+j*5,48,76+j*5,68,68+j*5,77,55,66,37+j*6)
  line(white,x+8,21,68,35+j*6,81,55,68,70+j*5,w=2)
 finish(70+n,True,False)
# Constellation sprites. Every animation is drawn from the same anchors
# so the feet, eye lines and wind-up tells stay readable at native scale.
coral="fa5370"; ember="ed6536"; wine="902e5d"; ice="9feaff"; plum="58326d"; sea="198fc1"
def jewel(x,y,r,col):
 star(x,y,r+2,ink);star(x,y,r,col);star(x,y,r//2,white)
def arc(x,y,r,a,b,col,width=1):
 d.arc(pts((x-r,y-r,x+r,y+r)),a,b,c(col),width)
def fox(f,q):
 # Five sweeping lacquer-tipped tails and a festival mask
 for i in range(5):
  a=(i-2)*.64
  x=48+int(44*math.sin(a));y=60-int(53*math.cos(a))+q
  mx=48+int(34*math.sin(a));my=74-int(36*math.cos(a))
  for col,w in [(ink,16),(wine,14),(coral,11),("ffaf99",6)]:
   line(col,48,71,mx,my,x,y+8,w=w)
  poly(white,x,y-3,x+6,y+11,x+3,y+16,x,y+12,x-5,y+18,x-6,y+10)
  line(gold,x-5,y+19,x,y+16,x+5,y+19,w=2)
 oval(wine,26,52,44,32);oval("ffc9a3",30,55,36,27)
 for s in (-1,1):
  x=48+s*14
  oval(ink,x-7,72,15,15);oval(coral,x-6,73,13,12);box(white,x-5,81,10,5)
  poly(ink,x,50,x+12*s,22+q,x+13*s,51)
  poly(white,x,49,x+11*s,27+q,x+11*s,51);poly(coral,x+5*s,44,x+9*s,34+q,x+9*s,49)
  line(gold,x+9*s,46,x+12*s,63+q,w=2);jewel(x+12*s,66+q,4,coral)
 oval(ink,23,34+q,50,34);oval(white,25,35+q,46,30)
 for s in (-1,1):
  poly(wine,48+4*s,51+q,48+20*s,44+q,48+14*s,54+q,48+7*s,55+q)
  star(48+10*s,51+q,3,gold)
  line(coral,48+s*11,57+q,48+s*21,54+q,w=2)
  line(coral,48+s*16,35+q,48+s*10,42+q,w=2)
 jewel(48,41+q,5,coral);poly(ink,45,56+q,51,56+q,48,59+q)
 line(wine,33,65,48,71,63,65,w=5);jewel(48,72,6,gold)
def crab(f,q):
 for s in [-1,1]:
  for i in range(3):
   x=48+s*(42-i*8);y=69+i*4+(q if i%2 else -q)
   line(ink,48,61,x,y-5,x+s*2,y+9,w=7)
   line(ember,48,61,x,y-5,x+s*2,y+9,w=4)
   box(gold,x-2,y-7,5,4)
  x=48+s*33;y=36+q*s*3
  line(wine,48,62,x,y,w=12)
  oval(ink,x-12,y-8,25,26);oval(ember,x-11,y-8,23,24)
  poly(gold,x-11,y+2,x-9,y-21,x-2,y-27,x-2,y-10,x+6,y-16,x+10,y-21,x+10,y+1)
  line(white,x-8,y-4,x-6,y-18,w=2);star(x,y+3,6,white)
 oval(ink,19,37,59,43);oval(wine,21,38,55,39);oval(ember,23,40,51,29)
 box(ink,28,51,41,10)
 for s in (-1,1):box(gold,44+10*s,53,7,5)
 poly(ink,21,33,36,38,48,17,61,38,75,33,69,49,27,49)
 line(gold,23,35,35,40,48,22,61,40,73,35,w=3)
 jewel(48,37,6,coral);line(white,38,66,45,70,52,70,60,66,w=3)
def siren(f,q):
 # Luminous nautilus fan, ribbon fins and a pearl crown
 for i in range(9):
  a=(i-4)*.35; x=48+40*math.sin(a);y=51-42*math.cos(a)
  for col,w in [(ink,11),(sea,9),(sky,5)]:
   line(col,48,66,x,y+q,w=w)
  oval(white,x-3,y+q-3,7,7)
 for s in (-1,1):
  line(navy,48,43,48+s*25,47,48+s*(28+q),70,48+s*39,76,w=13)
  line("68e0cf",48,43,48+s*25,47,48+s*(28+q),70,48+s*39,76,w=8)
  star(48+s*39,76,6,pink)
  poly(ice,48+s*7,61,48+s*29,81+q,48+s*17,78,48+s*12,87,48,75)
 oval(navy,31,45,34,33);oval(sea,34,45,28,29)
 for y in [58,64,70]:line(sky,37,y,48,y+5,59,y,w=2)
 oval(ink,26,23,45,37);oval("54d7cb",28,25,41,32)
 oval("ffe1df",32,34,33,22)
 for s in [-1,1]:
  x=48+8*s
  box(ink,x-3,41,6,8);box(sea,x-2,45,4,3);box(white,x,42,2,2)
  poly("3db2c4",48,29,x+9*s,30,x+9*s,48,x+4*s,40,48,36)
  jewel(x+10*s,53+q,4,gold)
 poly(gold,33,23,43,27,48,14+q,53,27,63,23,59,33,37,33)
 jewel(48,30,6,pink);jewel(48,60,6,sky)
def hart(f,q):
 for s in (-1,1):
  x=48+s*12
  line(navy,x,58,x+6*s,68,x+4*s,87,w=9)
  line(ice,x,58,x+6*s,68,x+4*s,85,w=5)
  line(gold,x-3+4*s,81,x+3+4*s,81,w=2)
  for col,w in [(navy,8),(ice,5),(white,2)]:
   line(col,x,43,48+s*30,26,48+s*36,8+q,w=w)
   line(col,48+s*24,32,48+s*20,13+q,48+s*12,6+q,w=w)
   line(col,48+s*31,23,48+s*43,17+q,w=w)
  jewel(x+25*s,10+q,4,sky)
  poly(navy,x,41,x+s*21,33,x+s*13,46,x,49)
  poly(ice,x,43,x+s*16,37,x+s*9,45,x,47)
 oval(navy,30,47,37,32);oval(sea,32,48,33,28)
 for y in [51,57,63]:
  poly(ice,28,y,48,y+8,68,y,61,y+9,48,y+15,35,y+9)
 poly(ink,28,35+q,48,26+q,68,35+q,61,53+q,48,65+q,35,53+q)
 poly(ice,30,36+q,48,28+q,66,36+q,59,52+q,48,63+q,37,52+q)
 for s in [-1,1]:
  x=48+s*10;poly(navy,x-5*s,46+q,x+6*s,40+q,x+2*s,52+q,x-4*s,52+q)
  star(x,47+q,3,white)
 jewel(48,37+q,6,sky);box(navy,45,56+q,7,4);jewel(48,71,6,gold)
def owl(f,q):
 for s in [-1,1]:
  for i in range(4):
   x=48+s*(43-i*4);y=34+q*4+i*11
   poly(ink,48+s*10,34,x,y-13,x-s*2,y+5,48+s*11,74)
   poly(plum,48+s*10,35,x-s*2,y-9,x-s*4,y+4,48+s*11,71)
   line(gold,x-s*2,y-4,x-s*7,y+5,48+s*13,60+i*4,w=2)
  oval(gold,39+12*s,77,15,9)
 oval(ink,27,33,42,50);oval("af685e",29,35,38,46)
 for y in [52,58,64,70]:line(gold,34,y,48,y+8,62,y,w=3)
 oval(ink,21,18,55,40);oval(plum,23,20,51,36)
 for s in [-1,1]:
  x=48+s*12
  oval(gold,x-12,27,25,25);oval(ink,x-10,29,21,21);oval(ember,x-7,32,15,15)
  oval(gold,x-6,33,13,13);oval(ink,x-3,33,7,12);star(x+2,35,3)
  poly(plum,x+14*s,9+q,x+8*s,28,48,35,48,22)
  line(gold,x+12*s,14+q,x+7*s,25,48,33,w=2)
 poly(gold,42,46,54,46,48,57);jewel(48,21,6,ice)
 # Pendulum
 line(gold,48,59,48+q*4,78,w=2);jewel(48+q*4,78,6,ice)
def gear(x,y,r,q):
 for j in range(8):
  a=j*.785+q*.13
  xx=x+r*math.cos(a);yy=y+r*math.sin(a)
  line("ad523d",x,y,xx,yy,w=8)
  line(gold,x,y,xx,yy,w=5)
 oval(ink,x-r+1,y-r+1,r*2-1,r*2-1)
 arc(x,y,r-3,0,360,gold,2)
def titan(f,q):
 for s in (-1,1):
  x=48+s*14
  box(navy,x-10,62,20,23);box("b36242",x-9,68,18,12)
  box(gold,x-9,70,18,3);box(ink,x-10,81,22,8);box("de8752",x-8,82,18,5)
  x=48+s*32;y=59+q*3*s
  gear(x,36,12,q*s)
  box(ink,x-10,41,21,29);box(navy,x-9,41,19,28)
  box(ink,x-12,y-3,24,23);box(ember,x-11,y-1,22,16);box(gold,x-11,y+1,22,4)
  for i in range(3):
   box(ink,x-10+7*i,y+9,6,10);box("b65e49",x-9+7*i,y+10,4,7)
  box(navy,44+s*16,9,8,30);box(gold,43+s*16,13,10,4)
 box(ink,25,30,47,39);box("974936",27,31,43,36)
 box("e98446",28,34,41,11);line(gold,28,35,48,42,68,35,w=3)
 gear(48,55,15,q);jewel(48,55,9,ember)
 box(ink,34,12+q,29,23);box("bb5d42",36,14+q,25,19)
 box(ink,35,20+q,27,10);box(ember,38,22+q,21,5)
 box(white,43,23+q,11,3);box(gold,33,14+q,31,4)
def eclipse(f,q):
 for r in [24,30,37]:
  arc(48,42,r,0,360,gold,2)
 for s in [-1,1]:
  hi,lo=(sky,deep) if s<0 else ("ffb5cb",wine)
  for i in range(5):
   x=48+s*(44-i*3);y=12+q*2+i*14
   poly(ink,48,46,x,y-7,x-s*2,y+9,48+s*21,61+i*4)
   poly(lo,48,46,x-s*2,y-4,x-s*4,y+8,48+s*21,59+i*4)
   poly(hi,48+s*16,51,x-2*s,y-3,x-5*s,y+6,48+s*18,56+i*4)
   line(white,x-s*3,y,x-s*8,y+8,w=2)
  poly(ink,48,43,48+s*22,83,48+s*6,78,48,89)
  poly(lo,48,44,48+s*19,79,48+s*5,74,48,85)
  line(gold,48,46,48+s*11,73,48,81,w=2)
  jewel(48+s*30,62-q*s*3,7,hi)
 oval(ink,31,21+q,35,36);oval(navy,33,23+q,31,32)
 for s in [-1,1]:
  x=48+s*9
  poly(white,48+s*4,39+q,x+4*s,34+q,x+s,42+q,48+s*4,44+q)
  line(gold,48,34+q,x+8*s,16+q,x+5*s,31+q,w=2)
  line(gold,x+5*s,44+q,x+8*s,50+q,48,58+q,w=2)
 jewel(48,25+q,9,pink);jewel(48,58+q,7,sky)
def bee(f,q):
 for s in (-1,1):
  x=48+s*13;oval(ice,x-9,53+q*3,18,17);star(x,60+q*3,5)
 poly(ink,47,85,41,76,55,76)
 oval(ink,32,57,32,23);oval(gold,34,59,28,19)
 box(ink,34,65,28,7);box(white,39,66,4,4);box(white,53,66,4,4)
 box(ember,39,74,18,3)
 for x in [42,54]:line(ink,x,60,x-2,54,w=2);box(gold,x-4,53,4,4)
def shell(f,q):
 for s in [-1,1]:
  x=48+s*13;line(wine,48,80,x,78,x+s*5,87,w=5)
  oval(ember,x-5,72,10,9)
 oval(ink,31,52,35,35);oval(sea,32,53,33,33)
 for j in range(3):arc(48,68,13-j*4,j*90,335+j*90,ice,2)
 box(ink,33,74,31,11);box(gold,38,76,4,6-q);box(gold,54,76,4,6-q)
 jewel(48,65,3,pink)
def imp(f,q):
 for s in [-1,1]:
  poly(sea,48+s*5,73,48+s*16,49+q,48+s*17,68)
  oval(ice,42+s*15,71-q,11,13)
 oval(navy,34,57,29,26);oval(ink,37,64,23,15)
 for x in [41,52]:box(sky,x,69,4,5)
 poly(ice,35,64,43,55,48,45,54,55,61,64)
 jewel(48,56,4,sky);star(48,83+q,4,white)
def drone(f,q):
 for x in [31,65]:
  gear(x,65,8,q);box(gold,x-3,70,6,8)
 box(ink,36,54,25,26);box(ember,37,56,23,22)
 box(gold,37,57,23,3);box(ink,36,63,25,10)
 box(coral,39,66,19,4);box(white,43+q,67,10,2)
 poly(gold,43,79,53,79,48,85+q)
for k,draw in enumerate([fox,crab,siren,hart,owl,titan,eclipse,bee,shell,imp,drone]):
 for f,q in enumerate([0,2,0,-2]):
  begin(0,q if k>=7 else 0)
  draw(f,q)
  finish(100+4*k+f)
# New item and skill glyphs
begin();poly(ice,43,68,53,68,53,72,59,78,55,87,41,87,37,78,43,72)
box(gold,42,65,12,4);poly("455fea",40,77,56,77,54,85,42,85);star(48,80,5);finish(150)
begin();poly(gold,37,67,59,67,58,79,48,88,38,79);poly(wine,40,70,56,70,55,78,48,85,41,78);star(48,76,6,gold);finish(151)
begin();oval("b25c37",39,67,19,20);oval(gold,39,66,18,18);oval(ember,42,69,12,12);star(48,75,6);finish(152)
begin();oval(coral,37,69,14,13);oval(coral,46,69,14,13);poly(coral,38,77,58,77,48,88);box(white,41,71,5,3);poly("67df79",47,70,51,64,57,63,54,68);finish(153)
begin();poly(ice,48,63,57,75,48,88,39,75);poly(deep,48,66,55,75,48,86);star(46,74,5);finish(154)
begin();poly(white,38,86,42,73,55,63,58,65,56,74,50,75,53,77,48,81);line(sea,38,87,55,67,w=2);finish(155)
begin()
for j in range(5):
 a=j*1.256;oval("ff96ca",43+7*math.sin(a),71-7*math.cos(a),10,11)
star(48,76,5,gold);finish(156)
begin();arc(48,76,11,210,510,sky,5);arc(48,76,6,30,320,white,3);finish(157)
begin();oval(sky,37,79,10,8);oval(sky,50,76,10,8);line(white,45,82,45,69,58,65,58,79,w=3);finish(158)
begin()
for j in range(6):
 a=j*math.pi/3;line(ice,48,76,48+12*math.cos(a),76+12*math.sin(a),w=3)
star(48,76,7);finish(159)
begin();poly(gold,49,63,37,78,46,78,43,89,59,73,50,73,56,63);line(white,50,66,41,76,49,76,46,83);finish(160)
begin();poly(ember,37,79,60,62,53,84);oval(ember,37,72,16,16);oval(gold,39,74,12,12);star(45,80,6);finish(161)
begin();arc(48,76,11,0,360,gold,2);star(44,74,9,sky);star(53,78,8,pink);finish(162)
# Field fixtures
for i,col in enumerate([gold,ember,sky,"63ffb3",ice]):
 begin()
 oval(ink,22,78,53,12);oval(navy,24,79,49,9);oval(col,27,80,43,6)
 if i==0:
  for x in [34,48,62]:poly(gold,x-7,81,x,69,x+7,81,x,77)
  line(white,43,76,48,70,53,76,w=2)
 if i==1:
  for x in range(29,70,8):box(ink,x,80,4,6)
 if i==2:
  for x in [32,64]:line(sky,x,83,x,68,w=2);star(x,68,4)
  jewel(48,66,9,sky)
 if i==3:
  for x in [36,46,56]:line(white,x,67,x+8,73,x,79,w=3)
 if i==4:
  for j in range(5):poly(ice,27+8*j,83,35+8*j,74-j%2*7,36+8*j,83)
 finish(163+i)
 if i==3:atlas.paste(ImageOps.mirror(atlas.crop((576,1536,672,1632))),(768,1536))
for j in range(3):
 begin()
 for x in range(23,73,9):
  h=24+int(16*math.sin(x*14+j*7))+12
  poly(coral,x-4,86,x+3,84-h//2,x,88-h,x+8,72-h//3,x+7,86)
  poly(gold,x-2,86,x+3,86-h//2,x+6,86);star(x,76-h,3,gold)
 finish(169+j,False,False)

# Branch guardians. Four independently posed cels per actor.
jade="47ceb2"; teal="16628a"; dusk="423068"; violet="9451cd"
for f,q in enumerate([0,-2,-4,-2]):
 begin(0,q)
 # Bell heron: layered tail, plume, folded flight feathers and anklets.
 for x in [37,54]:
  line(gold,x,64,x+3,80-q,x-6,86-q,x+2,86-q,w=3)
  box(ember,x-2,76-q,9,3)
 for j in range(3):
  u=89-j*6;v=62+j*10+q
  poly(teal,41,52,70,57,u,v,65,v-1,43,71)
  line(jade,60,61,u-2,v-1,w=2)
 oval(teal,26,40,42,32);oval(ice,25,37,30,31)
 poly(white,28,23,42,20,44,44,54,56,38,53,30,61,25,44)
 poly(jade,23,25,37,14,65,8-q,49,20,77,14-q,51,31)
 oval(white,18,20,28,19);poly(gold,24,28,3,38,24,35)
 line(wine,5,38,20,33);poly(teal,21,24,31,27,44,22,39,30,25,32)
 box(ink,25,27,6,5);box(gold,26,28,3,3)
 line(coral,28,40,43,39,69,32+q,87,34+q,w=4);jewel(32,43,5,gold)
 for j in range(4):
  x=84-j*5; y=23+j*12+q*2
  poly(teal,43,44,60,38,x,y,x-8,y+12,57,62,39,56)
  poly([white,ice,jade,sea][j],42,46,58,41,x-1,y+1,x-11,y+10,57,57,43,54)
  line(gold,58,51,x-6,y+6)
 oval(gold,38,44,16,16);oval(teal,40,46,12,12);star(46,52,5)
 finish(172+f)
 begin(0,q)
 # Octopus monarch, curling arms and a pearl crown.
 for side in (-1,1):
  for j in range(3):
   a=48+side*(35-j*10);b=49+j*16+side*q
   pts0=(48,54,48+side*(24-j*5),58+j*9,a,b+6,a+side*5,b-3,a,b-9)
   for w,col in [(14,ink),(11,plum),(7,violet),(3,pink)]:line(col,*pts0,w=w)
   oval(white,a-2,b-10,5,5)
 oval(plum,22,21,52,45);oval(violet,24,20,48,39);oval(pink,29,20,36,21)
 poly(dusk,23,37,47,45,73,37,65,55,49,61,30,54)
 for s in (-1,1):
  x=48+13*s;oval(gold,x-6,43,12,9);box(wine,x-1,44,3,7);box(white,x-4,44,4,3)
  line(ice,48+s*3,60,48+s*13,66,48+s*25,58,w=3)
 poly(gold,27,30,20,10,38,19,48,4,58,19,76,10,69,30,48,36)
 poly(wine,30,28,26,17,40,24,48,10,56,24,70,17,65,28,48,32)
 jewel(48,24,10,sky);jewel(48,56,5,coral)
 finish(176+f)
 begin(0,q)
 # Twin masks orbit a turning astrolabe.
 arc(48,48,35,20+f*15,335+f*15,gold,2)
 arc(48,48,31,160-f*12,380-f*12,pink,2)
 for s in (-1,1):
  x=48+30*s;y=42+s*(q*3+6);tone=sky if s<0 else coral
  poly(dusk,x-12,y-16,x,y-10,x+12,y-16,x+11,y+10,x,y+30,x-9,y+13)
  poly(tone,x-11,y-13,x,y-6,x+11,y-13,x+8,y+7,x,y+14,x-8,y+7)
  oval(ink,x-9,y-4,19,10);box(white,x-5,y,3,4);box(white,x+3,y,3,4)
  jewel(x,y+18,4,gold)
 poly(gold,28,15,68,15,62,33,51,47,63,64,68,81,28,81,34,64,45,47,34,33)
 poly(dusk,32,18,64,18,60,31,48,46,36,31)
 poly(dusk,48,49,60,64,64,78,32,78,36,64)
 poly(sky,37+f,29+f,59-f,29+f,48,43)
 poly(gold,34,76,48,64-f,62,76)
 for j in range(3):box(white,47,50+(j*5+f)%15,2,2)
 for y in (13,78):
  box(wine,26,y,44,6);box(gold,25,y,46,3);jewel(48,y,7,pink)
 jewel(48,47,6,gold);finish(180+f)
 begin(0,q)
 for s in (-1,1):
  x=48+s*(21+q*2)
  poly(violet,48,72,x,54,x,70,x-3*s,75,x,84,48,79)
  poly(pink,48,72,x-s,58,x-3*s,70,48,77)
  star(x-5*s,68,4,gold);line(white,48,69,48+s*5,60)
 oval(dusk,42,65,13,18);box(gold,44,69,3,4);box(gold,50,69,3,4);jewel(48,79,4,sky)
 finish(184+f)
# Cloisonne medallions in the order used by Catalog.sigils.
for i,tone in enumerate([jade,sky,coral,ice,light,ember,pink]):
 begin();oval(gold,36,64,25,25);oval(dusk,38,66,21,21);arc(48,76,9,30,210,tone,2)
 if i==0:
  poly(jade,42,82,44,74,55,68,53,76,49,76,50,79);line(white,41,84,52,72,w=2)
 elif i==1:
  oval(sky,41,69,15,15);oval(dusk,46,68,12,12);star(52,75,4)
 elif i==2:
  for j in range(5):
   a=j*math.pi*.4;oval(coral,45+5*math.sin(a),73-5*math.cos(a),7,7)
  star(48,76,4,gold)
 elif i==3:
  oval(sea,41,69,15,15);oval(ice,42,69,12,12);star(46,73,5)
 elif i==4:
  for j in range(6):
   a=j*math.pi/3;line(ice,48,76,48+8*math.sin(a),76-8*math.cos(a),w=2)
  star(48,76,4)
 elif i==5:
  poly(ember,43,81,41,74,46,76,49,67,54,76,53,81,48,84);star(48,78,5,gold)
 else:star(45,74,7,sky);star(52,78,7,pink);star(45,74,3)
 finish(188+i)
for i,tone in enumerate([hair,gold,jade]):
 begin()
 box(dusk,37,85,23,5);box(tone,39,84,19,3);box(navy,43,78,11,6)
 line(tone,36,67,42,76,48,79,54,76,60,67,w=3)
 jewel(48,63,10,tone);box(white,42,84,6,1);finish(195+i)

save_jxl(atlas,"sprites")
atlas.crop((0,0,96,96)).resize((256,256),Image.Resampling.NEAREST).save("tools/Gemini.ico",sizes=[(32,32),(48,48),(128,128),(256,256)])
# stonework and vegetation
from random import randint as ri,choice
def canvas(w,h):
 global im,d,ox,oy
 im=Image.new("RGBA",(w,h));d=ImageDraw.Draw(im);ox=oy=0
def foliage(x,y,r,cols):
 for j in range(34):
  a=ri(-r,r); b=ri(-r,r)
  if a*a+b*b>r*r:continue
  s=ri(2,5);oval(choice(cols),x+a,y+b,s*2,s)
def grass(x,y,n):
 for i in range(n):
  a=x+ri(-8,8);b=y-ri(1,10)
  line(choice(["447b56","618849","c1ce56","4c9671"]),a,y,a+ri(-4,4),b,w=2)
  if ri(0,4)==0:
   k=choice(["ffa05b","ff8193","ffffff","b58bff"])
   oval(k,a-2,b-2,5,4);box("fff78c",a,b,2,2)
canvas(256,128)
for row in range(8):
 for x in range(-32+(row%2)*16,256,32):
  y=row*16;box("393350",x,y,32,16);box(choice(["74687c","766975","867888","665f74"]),x+1,y+1,31,14)
  box("a09190",x+1,y+1,30,2);box("514866",x+1,y+13,31,2)
  for j in range(12):box(choice(["847789","574e6b","998786"]),x+ri(1,27),y+ri(3,12),ri(1,4),1)
for i in range(70):
 x=ri(0,255);y=ri(0,16);foliage(x,y,ri(3,12),["23666a","43805b","5c9357","7ea44b"])
 if i%4==0:
  for j in range(ri(3,16)):foliage(x+int(math.sin(j)*2),j*4,3,["306662","539356","7db546"])
for i in range(45):grass(ri(0,255),5,5)
save_jxl(im,"wall")
canvas(256,96);box("776272",0,0,256,96)
for j in range(6):
 for x in range(-32+j%2*16,256,32):
  y=j*16;box(choice(["d8ae88","e7c697","c5987e","c4a291","e0bda1"]),x,y,31,15)
  box("ffe2a9",x,y,31,2);box("a07973",x,y+14,31,1)
  for k in range(8):box(choice(["e2bd94","f3d2a2","b79182"]),x+ri(0,24),y+ri(3,12),ri(1,6),2)
for x in range(0,256,4):
 for y in (0,92):foliage(x,y,ri(3,10),["417052","649856","86aa4e","cace61"])
save_jxl(im,"road")
canvas(384,192)
for x in range(0,384,5):
 y=ri(76,94)+int(math.sin(x/24)*9);box("24515a",x,y,6,128)
 foliage(x,y,16,["327165","397c63","204856","418962"])
 grass(x,y-4,12)
for i in range(8):
 x=ri(0,384);y=ri(92,110)
 for j in range(8):foliage(x+ri(-2,2),y+j*3,4,["2a4654","254150"])
save_jxl(im,"hedge")
canvas(240,342)
line("403049",118,342,103,241,112,164,81,108,86,68,w=26)
for i in range(42):
 x=ri(18,213);y=ri(25,145);w=ri(6,12)
 line("513647",111,235,97,184,(x+94)/2,y+70,x,y,w=w)
 line("976450",116,235,101,184,(x+99)/2,y+70,x+2,y,w=2)
for i in range(14):
 x=ri(78,146);line(choice(["422f46","895144","69414a"]),x,340,ri(98,113),260,ri(98,110),186,w=ri(2,7))
for i in range(220):
 x=ri(14,226);y=ri(19,155)
 if ((x-120)/112)**2+((y-100)/88)**2>1:continue
 foliage(x,y+13,27,["1f515c","245858","367762"])
 foliage(x,y,21,["347967","559d68","67ad6a"])
 if ri(0,2)>0:foliage(x+7,y-8,15,["89bf5e","a5d461","cce66d","ffe885"])
 if ri(0,5)==0:
  for j in range(ri(5,21)):foliage(x,y+j*3,4,["327366","97bf5d","508353"])
save_jxl(im,"tree")
canvas(256,96)
for i in range(80):grass(ri(0,256),82,9)
save_jxl(im,"grass")
canvas(128,128)
for x in range(128):
 for y in range(128):
  r=math.hypot(x-63.5,y-63.5)/64
  im.putpixel((x,y),(255,255,255,int(max(0,1-r)**2.7*255)))
save_jxl(im,"glow")

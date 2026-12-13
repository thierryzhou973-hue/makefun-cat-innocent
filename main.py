import os
# pure-stdlib PNG canvas: shapes only
import zlib,struct,math
class C:
 def __init__(s,w=960,h=720,bg=(245,240,230)):
  s.w,s.h=w,h; s.p=bytearray(bg*w*h)
 def px(s,x,y,c):
  if 0<=x<s.w and 0<=y<s.h:
   i=(y*s.w+x)*3; s.p[i:i+3]=bytes(c)
 def rect(s,x0,y0,x1,y1,c):
  for y in range(int(y0),int(y1)):
   for x in range(int(x0),int(x1)): s.px(x,y,c)
 def ell(s,cx,cy,rx,ry,c):
  for y in range(int(cy-ry),int(cy+ry)):
   for x in range(int(cx-rx),int(cx+rx)):
    if ((x-cx)/rx)**2+((y-cy)/ry)**2<=1: s.px(x,y,c)
 def line(s,x0,y0,x1,y1,c,t=6):
  n=max(abs(x1-x0),abs(y1-y0),1)
  for i in range(int(n)+1): s.ell(x0+(x1-x0)*i/n,y0+(y1-y0)*i/n,t/2,t/2,c)
 def tri(s,a,b,c_,col):
  (x0,y0),(x1,y1),(x2,y2)=a,b,c_
  for y in range(min(y0,y1,y2),max(y0,y1,y2)):
   for x in range(min(x0,x1,x2),max(x0,x1,x2)):
    d=(y1-y2)*(x0-x2)+(x2-x1)*(y0-y2)
    if d and ((y1-y2)*(x-x2)+(x2-x1)*(y-y2))/d>=0 and ((y2-y0)*(x-x2)+(x0-x2)*(y-y2))/d>=0 and 1-((y1-y2)*(x-x2)+(x2-x1)*(y-y2))/d-((y2-y0)*(x-x2)+(x0-x2)*(y-y2))/d>=0: s.px(x,y,col)
 def save(s,path):
  raw=b''.join(b'\0'+bytes(s.p[y*s.w*3:(y+1)*s.w*3]) for y in range(s.h))
  def ch(t,d): return struct.pack('>I',len(d))+t+d+struct.pack('>I',zlib.crc32(t+d)&0xffffffff)
  open(path,'wb').write(b'\x89PNG\r\n\x1a\n'+ch(b'IHDR',struct.pack('>IIBBBBB',s.w,s.h,8,2,0,0,0))+ch(b'IDAT',zlib.compress(raw,6))+ch(b'IEND',b''))

c=C(960,720,(250,243,225))
c.rect(0,520,960,720,(214,178,140))          # floor
c.rect(0,500,960,525,(190,150,110))
for x in range(0,960,120): c.line(x,525,x-60,720,(196,160,120),4)
c.rect(60,90,340,300,(255,255,255)); c.rect(60,90,340,300,(255,255,255))
c.rect(75,105,325,285,(190,225,240))        # window
c.ell(260,150,34,34,(255,214,90))
c.line(200,105,200,285,(255,255,255),10); c.line(75,195,325,195,(255,255,255),10)
# broken fish bowl: shards + water puddle + fish skeleton
c.ell(700,600,190,42,(170,215,235))
for a,b,d in [((560,590),(620,540),(640,600)),((640,600),(700,545),(720,605)),((720,605),(790,555),(800,610)),((800,610),(860,575),(850,620))]:
 c.tri(a,b,d,(150,205,230))
c.line(660,600,760,585,(90,90,90),7)        # fish spine
for i in range(6):
 x=675+i*15; c.line(x,598-i*2,x-8,578-i*2,(90,90,90),5); c.line(x,598-i*2,x-8,618-i*2,(90,90,90),5)
c.tri((760,585),(795,565),(795,605),(90,90,90))
c.ell(652,598,13,11,(90,90,90)); c.ell(648,595,4,4,(255,255,255))
# paw prints trail bowl -> cat
for (x,y) in [(560,625),(505,600),(455,625),(405,600)]:
 c.ell(x,y,17,13,(150,110,80))
 for dx,dy in [(-16,-16),(-5,-22),(7,-22),(17,-15)]: c.ell(x+dx,y+dy,6,8,(150,110,80))
# cat sitting innocent, left-center
O=(245,150,60); D=(210,110,35); W=(255,250,240)
c.ell(300,520,95,105,O)                      # body
c.ell(300,545,55,75,W)                       # belly
c.tri((235,300),(250,205),(300,275),O); c.tri((365,300),(350,205),(300,275),O)  # ears
c.tri((248,285),(257,232),(288,272),(255,190,170)); c.tri((352,285),(343,232),(312,272),(255,190,170))
c.ell(300,340,88,78,O)                       # head
for x in (255,285,315,345): c.line(x,272,x,300,D,9)  # stripes
c.ell(262,340,17,22,(40,40,40)); c.ell(338,340,17,22,(40,40,40))  # big innocent eyes
c.ell(268,332,6,8,(255,255,255)); c.ell(344,332,6,8,(255,255,255))
c.tri((290,372),(310,372),(300,384),(240,120,140))  # nose
c.line(300,384,300,394,(120,70,40),5); c.line(300,394,282,402,(120,70,40),5); c.line(300,394,318,402,(120,70,40),5)
for s in (-1,1):
 for dy in (-8,4,16): c.line(300+s*45,375+dy,300+s*115,368+dy*2,(160,140,120),4)
c.ell(238,612,42,20,O); c.ell(362,612,42,20,O)      # paws
c.line(385,560,470,520,O,26); c.line(470,520,455,450,O,24)  # tail up
c.ell(300,205,62,14,(255,214,80))            # halo
c.ell(300,205,44,8,(250,243,225))
# wet paw raised, dripping: the only evidence, and he denies everything
for (x,y) in [(395,470),(412,495),(385,500)]: c.ell(x,y,7,11,(120,190,225))


os.makedirs('/output',exist_ok=True)
c.save('/output/entry.png')

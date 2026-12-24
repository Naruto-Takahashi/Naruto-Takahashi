from pathlib import Path
from xml.sax.saxutils import quoteattr
HERE=Path(__file__).resolve().parent
# Guild-card style profile page. Every shape here is drawn from scratch; reference screenshots are only for comparison.
import math,random,json,re,sys,world
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
_F={}
def font(w):
    if w not in _F:f=instantiateVariableFont(TTFont(HERE/'font/MPLUS1.ttf'),{'wght':w});_F[w]=(f.getGlyphSet(),f.getBestCmap(),f['head'].unitsPerEm)
    return _F[w]
def T(s,x,y,size=25.5,fill='#231815',a='l',w=640,ls=0,k=.88,asc=1.24,ak=.83,extra='',maxw=0):
    if maxw:
        W=width(s,size,w,ls,k,asc,ak)
        if W>maxw:q=maxw/W;k*=q;ak*=q;ls*=q
    gs,cm,u=font(w);adv=[];X=0
    for c in s:
        g=gs[cm.get(ord(c),'.notdef')];half=ord(c)<0x2000;S=size*(asc if half else 1.12)/u;kx=ak*.93 if half else k*.89;adv.append((g,X,S,kx));X+=g.width*S*kx+ls
    X-=ls;ox=x-(X if a=='r' else X/2 if a=='m' else 0);p=SVGPathPen(gs,lambda v:f'{v:.1f}'.rstrip('0').rstrip('.'))
    for g,dx,S,kx in adv:g.draw(TransformPen(p,(S*kx,0,0,-S,ox+dx,y)))
    return f'<path d="{p.getCommands()}" fill="{fill}" {extra}/>'
def clean(s):
    'drop characters the font cannot draw (emoji etc.)'
    cm=font(700)[1];return ''.join(c for c in s if ord(c) in cm)
def width(s,size=25.5,w=640,ls=0,k=.88,asc=1.24,ak=.83):
    gs,cm,u=font(w);return sum(gs[cm.get(ord(c),'.notdef')].width*size*(asc*ak*.93 if ord(c)<0x2000 else 1.12*k*.89)/u+ls for c in s)-ls
R=lambda x,y,w,h,f,e='':f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" fill="{f}" {e}/>'
P=lambda d,f,e='':f'<path d="{d}" fill="{f}" {e}/>'
def poly(pts,f,e=''):return P('M'+'L'.join(f'{x:g} {y:g}' for x,y in pts)+'Z',f,e)
def band(x,y,w,h,f,n,nw,nh,extra=''):
    """ribbon whose two ends have n square notches"""
    g=(h-n*nh)/(n+1);d=f'M{x} {y}H{x+w}';Y=y
    for i in range(n):Y+=g;d+=f'V{Y:g}h{-nw}v{nh}h{nw}';Y+=nh
    d+=f'V{y+h}H{x}';Y=y+h
    for i in range(n):Y-=g;d+=f'V{Y:g}h{nw}v{-nh}h{-nw}';Y-=nh
    return P(d+'Z',f,extra)
def step(x,y,s,f,flip=1,n=4,u=1.8):
    """stepped pixel triangle pointing outward"""
    return ''.join(R(x-(i+1)*u if flip>0 else x+i*u,y-(n-i)*u,u+.05,2*(n-i)*u,f) for i in range(n))
def curl(x,y,f,sx=1,sy=1,u=2):
    c=[(0,0),(1,0),(2,0),(3,0),(4,0),(0,1),(0,2),(0,3),(0,4),(4,1),(4,2),(3,2),(2,2),(2,3)]
    return ''.join(R(x+(a*u if sx>0 else -(a+1)*u),y+(b*u if sy>0 else -(b+1)*u),u+.05,u+.05,f) for a,b in c)
def hook(x,y,f,s):
    c=[(0,j) for j in range(6)]+[(i,0) for i in range(1,5)]+[(4,1),(4,2),(4,3),(3,3),(2,3),(2,2)];u=2.9
    return ''.join(R(x+(a*u if s>0 else -(a+1)*u),y+b*u,u+.05,u+.05,f) for a,b in c)
DOT=dict(S=['1111','1...','1111','...1','1111'],T=['11111','..1..','..1..','..1..','..1..'],A=['1111','1..1','1111','1..1','1..1'],R=['1111','1..1','1111','1.1.','1..1'],G=['1111','1...','1.11','1..1','1111'],O=['1111','1..1','1..1','1..1','1111'],L=['1...','1...','1...','1...','1111'])
def dot(t,cx,y,u,f):
    w=sum(len(DOT[c][0])+1 for c in t)-1;x=cx-w*u/2;d=''
    for c in t:
        for j,l in enumerate(DOT[c]):
            for i,v in enumerate(l):
                if v=='1':d+=f'M{x+i*u:g} {y+j*u*1.3:g}h{u}v{u*1.3:g}h{-u}z'
        x+=(len(DOT[c][0])+1)*u
    return P(d,f)
def grid(rows,x,y,u,col,mirror=False,outline='#050505'):
    if mirror:rows=[r+r[::-1] for r in rows]
    c={(i,j):v for j,r in enumerate(rows) for i,v in enumerate(r) if v not in '. '};o=''
    if outline:
        ed={(i+a,j+b) for i,j in c for a in(-1,0,1) for b in(-1,0,1) if abs(a)+abs(b)==1}-set(c);o+=P(''.join(f'M{x+i*u:g} {y+j*u:g}h{u}v{u}h{-u}z' for i,j in sorted(ed)),outline)
    by={}
    for (i,j),v in c.items():by.setdefault(col(v,i,j),[]).append((i,j))
    for f,l in by.items():o+=P(''.join(f'M{x+i*u:g} {y+j*u:g}h{u}v{u}h{-u}z' for i,j in l),f)
    return o
def mix(a,b,t):return '#'+''.join(f'{round(int(a[i:i+2],16)*(1-t)+int(b[i:i+2],16)*t):02x}' for i in(1,3,5))
# ---- equipment icons (original pixel art, 16x16)
def armour(v,i,j):
    t=j/13;c=mix('#2b36d6','#8d8ea6',min(1,t*2)) if t<.5 else mix('#8d8ea6','#f0e63c',min(1,(t-.5)*2.4))
    return mix(c,'#000000',.5) if v=='2' else mix(c,'#ffffff',.5) if v=='3' else c
def pink(v,i,j):return {'1':'#ff4fc0','2':'#c22a8c','3':'#ffb1e2'}[v]
def sword():
    # great sword: blade along the diagonal, cross guard, grip and pommel
    g=[['.']*16 for _ in range(16)]
    for j in range(16):
        for i in range(16):
            u=((i-4)-(j-11))/2;w=((i-4)+(j-11))/2
            if 0<=u<=10 and abs(w)<=min(1.5,10.5-u):g[j][i]='2' if w>.6 else '3' if w<-.6 else '1'
            elif -1.5<=u<0 and abs(w)<=3:g[j][i]='2'
            elif -4<=u<-1.5 and abs(w)<=.5:g[j][i]='2' if u>-3.5 else '1'
    return [''.join(r) for r in g]
GEM=['................','...22..22..22...','..2..22..22..2..','.2............2.','.2............2.','..2....11....2..','...2..1331..2...','....2133312.....','.....133111.....','.....131112.....','.....111122.....','......1122......','.......22.......']
ARM=['....11.11.11....','....31.31.31....','....11.11.11.11.','....11111111.31.','....1111111111..','.11.111111111...','.3111111111.....','..11111111......','...2222222......','...1131311......','..111111111.....','..1111111111....','..1111111111....']
HEAD=['.....111','...11133','..113311','.1131111','.1311111','.1111111','12222222','12..2222','12222222','.111....','.1111...','..111...','..11111.','...111..']
BODY=['.111....','1331..11','13311111','11111112','11111112','.1111.12','..111112','..111112','..111112','..222222','..111111','...11111']
WAIST=['........','.1111111','.2222222','.1131331','.1111111','........','.111.111','.131.131','.111.111','1111.111','111..111','11...111']
LEG=['..1111..','..1331..','..1311..','..1111..','..2222..','..1311..','..1111..','.11111..','111111..','122221..','111111..']
# Obsidian's own mark for its talisman: the four faces of the violet crystal, set in dots like the rest of the gear
OBS=['......55......','.....5555.....','....666644....','...66666444...','...666654444..','..6666654455..','..6666645555..','..5777655555..','..2577755555..','.222677655555.','.2224765556655','22222111136665','2333311122366.','3333312222246.','.34432223333..','..4432233333..','...522333443..','........444...']
def violet(v,i,j):return ('#3f1d93','#5a2bc8','#7247d8','#8c5fe8','#a482f0','#c0a8f5','#dccefa')[int(v)-1]
ICON=[(sword(),0,pink),(HEAD,1,armour),(BODY,1,armour),(ARM,0,armour),(WAIST,1,armour),(LEG,1,armour),(GEM,0,pink)]
def poodle(x,y,u=2,legs=(8,11,18,21)):
    rnd=random.Random(4);c={}
    def blob(cx,cy,rx,ry):
        for i in range(int(cx-rx)-1,int(cx+rx)+2):
            for j in range(int(cy-ry)-1,int(cy+ry)+2):
                q=((i-cx)/rx)**2+((j-cy)/ry)**2
                if q<=1+.18*math.sin(math.atan2(j-cy,i-cx)*7):c[i,j]='h' if (i-cx)/rx*.4-(j-cy)/ry*.8>.45 and rnd.random()<.75 else 'c' if rnd.random()<.22 else 'b'
    blob(3,6,2.2,2.2);c[5,8]=c[6,9]='b'
    for a in legs:
        for j in range(15,22):c[a,j]=c[a+1,j]='b'
        for i in range(a-1,a+3):c[i,21]=c[i,22]='c'
    blob(14,13,8.2,4.8);blob(23,8,5.2,4.6);blob(23,3.4,3.8,2.8);blob(18.6,9,2.1,3.8)
    for i in range(26,31):
        for j in(9,10,11):c[i,j]='m'
    c[30,8]=c[31,8]=c[31,9]=c[30,9]='n';c[25,7]=c[25,8]='e'
    for i in range(18,25):c[i,13]='r'
    c[21,14]=c[22,14]=c[21,15]=c[22,15]='g'
    pal=dict(b='#2b2830',c='#1b191f',h='#5d5866',m='#6f5a4a',n='#0c0b0d',e='#f4efe6',r='#d8202a',g='#f2b81c')
    H=max(j for _,j in c)+1;W=max(i for i,_ in c)+1
    return grid([''.join(c.get((i,j),'.') for i in range(W)) for j in range(H)],x,y,u,lambda v,i,j:pal[v],outline='#0d0b10')
HEART=['..11..11..','.13311221.','1331111121','1311111121','1111111121','.11111121.','..111121..','...1121...','....11....']
def heart(x,y,on):
    pal={'1':'#ff6be0','2':'#e63cc4','3':'#fff3a6'} if on else {'1':'#4a002c','2':'#3a0022','3':'#5e0a3c'};return grid(HEART,x,y,2.2,lambda v,i,j:pal[v],outline='#ffee9a' if on else '#2c0019')
def cloud(x,y,s=1):
    f='#a9e0ff';u=2*s;c=[(i,0) for i in range(1,17)]+[(0,1),(0,2),(0,3),(16,1),(17,2)]+[(i,4) for i in range(1,16)]+[(i,2) for i in range(4,14)]+[(15,3)]+[(i,3) for i in range(18,27)];return P(''.join(f'M{x+a*u:g} {y+b*u:g}h{u}v{u}h{-u}z' for a,b in c),f,'opacity=".85"')
def peak(x,b,h,f1,f2):
    u=2.6;o=''
    for j in range(int(h/u)):
        w=(j+1)*u*1.25;o+=R(x-w,b-h+j*u,2*w,u+.1,f1 if j<h/u*.45 or abs((j*7)%5-2)<1 and j<h/u*.62 else f2)
    return o+R(x-3.5,b-h+6,7,h*.62,f1)
def flower(x,y,r,rot=0):
    o=f'<g transform="translate({x} {y}) rotate({rot})" filter="url(#sh)">'
    for k in range(5):
        a=math.radians(72*k);o+=f'<circle cx="{math.sin(a)*r*.62:.1f}" cy="{-math.cos(a)*r*.62:.1f}" r="{r*.46:.1f}" fill="#ffe100"/>'
    return o+f'<circle r="{r*.34:.1f}" fill="#eab884"/><path d="M{-r*.12:.1f} 0a{r*.12:.1f} {r*.12:.1f} 0 1 1 {r*.12:.1f} {r*.14:.1f}" fill="none" stroke="#b9774c" stroke-width="1.6"/></g>'
def daisy(x,y,r,rot=0):
    return f'<g transform="translate({x} {y}) rotate({rot})" filter="url(#sh)">'+''.join(f'<path d="M0 0L{-r*.13:.1f} {-r*.8:.1f}L0 {-r}L{r*.13:.1f} {-r*.8:.1f}Z" fill="#f3f1e2" transform="rotate({k*36})"/>' for k in range(10))+f'<circle r="{r*.26:.1f}" fill="#f2d21b"/></g>'
def tree(x,b,h,c1,c2):
    o=f'<g filter="url(#sh)">'+R(x-h*.05,b-h*.2,h*.1,h*.24,'#7b5535')
    for k,(t,w) in enumerate(((.0,.24),(.24,.34),(.46,.44))):o+=poly([(x,b-h+h*t),(x-h*w*.62,b-h+h*(t+.36)),(x+h*w*.62,b-h+h*(t+.36))],c1)
    return o+poly([(x,b-h*.93),(x-h*.07,b-h*.78),(x+h*.07,b-h*.78)],c2)+'</g>'
def ridge(knots,seed,j=1.3,base=262):
    """torn paper edge through the knots (cosine eased), closed down to base"""
    rnd=random.Random(seed);pts=[]
    for (x0,y0),(x1,y1) in zip(knots,knots[1:]):
        for x in range(int(x0),int(x1),9):t=(1-math.cos(math.pi*(x-x0)/(x1-x0)))/2;pts.append((x,round(y0+(y1-y0)*t+rnd.uniform(-j,j))))
    return 'M'+'L'.join(f'{x:g} {y:g}' for x,y in pts+[(1280,knots[-1][1]),(1280,base),(0,base)])+'Z'
def layer(knots,f,seed,rim='#eef2e8',base=262):
    # cut paper: soft shadow on the layer behind, a pale torn rim, then the sheet itself
    q=[(x,y-2.6) for x,y in knots]
    return P(ridge([(x,y-1.6) for x,y in q],seed,1,base),'#000','opacity=".1"')+P(ridge(q,seed+1,1.9,base),rim)+P(ridge(knots,seed+2,.8,base),f)
def scene():
    o=R(0,0,1280,720,'#b9d3d0')
    o+=layer([(0,30),(150,10),(320,60),(470,20),(640,70),(800,0),(1000,48),(1130,6),(1280,40)],'#9dbab8',1,'#dfe9e6')
    for x,y,w,h in((165,8,120,60),(800,0,150,70),(1130,6,130,58)):o+=poly([(x-w,y+h),(x-w*.3,y+h*.32),(x,y),(x+w*.35,y+h*.4),(x+w,y+h),(x+w*.4,y+h*.72),(x+w*.1,y+h*1.05),(x-w*.35,y+h*.7)],'#e6eeea')
    o+=layer([(0,150),(165,105),(330,150),(495,192),(660,140),(820,87),(980,130),(1130,172),(1280,120)],'#4f9a94',4)+layer([(0,200),(205,165),(420,200),(630,232),(840,190),(1050,148),(1280,180)],'#3d8a80',7)
    for x,b,h in((60,240,96),(120,238,70),(205,242,120),(1096,238,128),(1152,240,84),(1216,241,104),(1262,238,64)):o+=tree(x,b,h,'#1f6f8b','#e6eeea')
    o+=layer([(0,240),(640,234),(1280,236)],'#2fa32c',10,'#e3efd6',720)+P('M0 420Q300 380 700 430T1280 410V720H0Z','#279428','opacity=".55"')
    rnd=random.Random(9)
    for k in range(46):o+=f'<ellipse cx="{rnd.randint(0,1280)}" cy="{rnd.randint(270,710)}" rx="{rnd.randint(24,96)}" ry="{rnd.randint(9,30)}" fill="{rnd.choice(("#1f8a24","#48b53a","#2a9a2a"))}" opacity="{rnd.choice((.28,.4,.5))}"/>'
    for a in((18,474,28,8),(84,694,27,-14),(1238,476,28,12),(1000,642,24,0),(1210,722,22,0),(372,578,20,20),(1120,640,22,30)):o+=flower(*a)
    for a in((94,494,21,0),(1164,452,21,10),(1180,606,21,-8),(40,600,18,5),(268,448,18,0),(150,640,20,14),(918,604,16,0),(1252,592,17,0)):o+=daisy(*a)
    return f'<g>{world.recolour(o)}</g>'+R(0,0,1280,720,'#000','filter="url(#felt)" opacity=".34"')+world.night_sky(560,52,34)
def tag(x,y,w,h,body):return band(x,y,w,h,'#000',2,3.2,6)+R(x+7,y+4,1.4,h-8,'#4c4c4c')+R(x+w-8.4,y+4,1.4,h-8,'#4c4c4c')+body
def key(x,y,c):return R(x,y,22,19,'#f2f2f2','rx="4"')+R(x+2.2,y+2.2,17.6,14.6,'#000','rx="2.6"')+T(c,x+11,y+15.6,13.5,'#f2f2f2','m',700,ak=.9)
GRAIN='<pattern id="gr" width="64" height="64" patternUnits="userSpaceOnUse"><path d="M33 37h2v1h-1zM23 29h2v1h-1zM18 28h2v1h-1zM23 16h1v1h-1zM27 37h1v1h-1zM55 16h2v1h-1zM1 35h1v1h-1zM10 33h1.5v1h-1zM55 17h1.5v1h-1zM45 29h1.5v1h-1zM54 46h1.5v1h-1zM40 15h1.5v1h-1zM33 57h2v1h-1zM17 56h2v1h-1zM56 22h1.5v1h-1zM25 22h2v1h-1zM45 32h1.5v1h-1zM58 33h2v1h-1zM35 50h1v1h-1zM62 30h2v1h-1zM30 24h2v1h-1zM46 16h1v1h-1zM55 59h1.5v1h-1zM0 54h1v1h-1zM28 18h1.5v1h-1zM56 32h1v1h-1zM52 32h1.5v1h-1zM25 47h2v1h-1zM17 30h2v1h-1zM63 27h2v1h-1zM5 4h1.5v1h-1zM43 23h1.5v1h-1zM24 21h2v1h-1zM14 28h1v1h-1zM8 54h2v1h-1zM4 56h1.5v1h-1zM11 0h1v1h-1zM39 15h1.5v1h-1zM38 34h2v1h-1zM9 60h2v1h-1zM46 4h1v1h-1zM40 42h1v1h-1zM63 60h1v1h-1zM26 37h1v1h-1zM48 20h2v1h-1zM18 33h1.5v1h-1zM27 33h1.5v1h-1zM30 45h1v1h-1zM36 54h1v1h-1zM44 54h1v1h-1zM40 50h1.5v1h-1zM11 8h1v1h-1zM0 39h1v1h-1zM57 61h2v1h-1zM49 42h1v1h-1zM37 55h1v1h-1zM18 6h1v1h-1zM47 20h1v1h-1zM39 38h2v1h-1zM49 37h1v1h-1zM44 16h1v1h-1zM46 62h1.5v1h-1zM55 5h1.5v1h-1zM37 16h1v1h-1zM41 21h2v1h-1zM16 0h1v1h-1zM19 11h1.5v1h-1zM47 9h1.5v1h-1zM33 27h1v1h-1zM30 30h2v1h-1z" fill="#000" opacity=".22"/><path d="M56 24h3v.8h-1zM50 6h3v.8h-1zM6 14h3v.8h-1zM17 47h3v.8h-1zM50 38h1v.8h-1zM38 33h1v.8h-1zM47 6h1v.8h-1zM21 1h1v.8h-1zM34 11h2v.8h-1zM54 20h3v.8h-1zM37 5h1v.8h-1zM12 39h2v.8h-1zM49 60h2v.8h-1zM34 19h1v.8h-1zM57 38h1v.8h-1zM3 33h2v.8h-1zM42 28h1v.8h-1zM47 53h1v.8h-1zM61 52h2v.8h-1zM19 59h3v.8h-1zM59 24h2v.8h-1zM60 24h1v.8h-1zM4 61h3v.8h-1zM22 16h1v.8h-1zM0 17h2v.8h-1zM10 63h3v.8h-1zM7 27h3v.8h-1zM54 3h3v.8h-1zM2 18h2v.8h-1zM19 6h3v.8h-1zM54 32h1v.8h-1zM62 2h3v.8h-1zM12 31h2v.8h-1zM1 57h2v.8h-1zM28 6h3v.8h-1zM54 30h3v.8h-1zM1 12h2v.8h-1zM18 59h2v.8h-1zM17 44h3v.8h-1zM29 36h3v.8h-1zM11 32h3v.8h-1zM17 16h3v.8h-1zM22 13h1v.8h-1zM18 3h2v.8h-1zM45 48h3v.8h-1zM63 52h1v.8h-1zM56 35h2v.8h-1zM48 15h1v.8h-1zM41 48h3v.8h-1zM9 61h2v.8h-1z" fill="#fff" opacity=".16"/></pattern>'
def sheet(x=244,y=76,w=792,h=566):
    rnd=random.Random(17);e=lambda:round(rnd.uniform(0,3),1);d=[(x+i,y+e()) for i in range(6,w-5,11)]+[(x+w-e(),y+j) for j in range(6,h-5,11)]+[(x+w-i,y+h-e()) for i in range(6,w-5,11)]+[(x+e(),y+h-j) for j in range(6,h-5,11)]
    return 'M'+'L'.join(f'{a:g} {b:g}' for a,b in d)+'Z'
def inset(x,y,w,h,f,r=9):
    'recessed panel: felt grain, shadow along the top and left inner edges'
    return R(x,y,w,h,f,f'rx="{r}"')+R(x,y,w,h,'url(#gr)',f'rx="{r}"')+R(x+r*.4,y,w-r*.8,11,'url(#ist)')+R(x,y+r*.4,9,h-r*.8,'url(#isl)')
def head(alt,title,page,keys=(('+','紹介文表示'),)):
    o='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 720" role="img" aria-label='+quoteattr(alt)+'><defs>'
    # felt: fine fibre grain and soft blotches, no relief; pap: torn edge, washi fibre, thickness and shadow
    o+='<filter id="felt" x="0" y="0" width="1" height="1"><feTurbulence type="fractalNoise" baseFrequency=".5 .42" numOctaves="3" seed="3" result="n"/><feDiffuseLighting in="n" surfaceScale=".8" lighting-color="#fff" result="l"><feDistantLight azimuth="225" elevation="60"/></feDiffuseLighting><feColorMatrix in="l" values="0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 -2.6 0 0 0 2.3"/></filter>'
    o+='<filter id="pap" x="-.02" y="-.02" width="1.04" height="1.05"><feTurbulence type="fractalNoise" baseFrequency=".5 .36" numOctaves="3" seed="5" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="4.4" result="s"/><feDiffuseLighting in="n" surfaceScale=".8" lighting-color="#fffdf4"><feDistantLight azimuth="235" elevation="60"/></feDiffuseLighting><feComposite in="s" operator="arithmetic" k1="1.06" k2=".1"/><feComposite in2="s" operator="in"/><feDropShadow dx="1.6" dy="2.6" stdDeviation="1.8" flood-color="#0b1a0a" flood-opacity=".55"/></filter>'
    o+='<filter id="sh" x="-.3" y="-.3" width="1.6" height="1.6"><feDropShadow dx="1.5" dy="2.5" stdDeviation="1.4" flood-opacity=".42"/></filter><linearGradient id="ist" x2="0" y2="1"><stop offset="0" stop-color="#1e170c" stop-opacity=".7"/><stop offset="1" stop-color="#1e170c" stop-opacity="0"/></linearGradient><linearGradient id="isl" href="#ist" x2="1" y2="0"/>'+GRAIN+'<filter id="in" x="-.03" y="-.03" width="1.06" height="1.06"><feDropShadow dx="2.4" dy="1.6" stdDeviation="1.1" flood-color="#4d4636" flood-opacity=".95"/></filter>'
    o+='<linearGradient id="ln"><stop offset="0" stop-color="#3c2415" stop-opacity="0"/><stop offset=".12" stop-color="#3c2415"/><stop offset=".86" stop-color="#3c2415"/><stop offset="1" stop-color="#3c2415" stop-opacity="0"/></linearGradient><clipPath id="sky"><rect x="279" y="506" width="721" height="112" rx="13"/></clipPath></defs>'
    from figures import backdrop
    o+=scene()+backdrop()
    o+='<g filter="url(#pap)">'+P(sheet(),'#ddd2b4')+P(sheet(),'none','stroke="#8a7448" stroke-width="4" opacity=".4"')+'</g>'
    # title ribbon
    o+=band(261,84,436,36,'#b40407',3,4.4,5.6)+R(273,86.6,412,1.7,'#e88a12')+R(273,115.8,412,1.7,'#e88a12')
    for y in(91,102,113):o+=step(272.6,y,1,'#ee8d12',1,4,1.05)+step(685.4,y,1,'#ee8d12',-1,4,1.05)
    for sy,y in((1,87),(-1,117)):o+=curl(274,y,'#e88a12',1,sy,1.05)+curl(684,y,'#e88a12',-1,sy,1.05)
    o+=T(title,300,111.5,24.5,'#fff')
    o+=tag(1051,40,202,30,key(1090,45,'L')+T(f'{page} / 7',1157,64,23,'#f4f4f4','m',640,3.4)+key(1202,45,'R'))
    for i,(c,l) in enumerate(reversed(keys)):
        y=674-i*34;o+=tag(1103,y,158,29,f'<circle cx="1126" cy="{y+14.5}" r="8" fill="none" stroke="#f4f4f4" stroke-width="2"/>'+T(c,1126,y+20,12,'#f4f4f4','m',800)+T(l,1137,y+22.4,20,'#f4f4f4',w=700))
    return o
def build(D):
    o=head(D['alt'],D['title'],2)
    # left panel
    o+=R(273,140,354,347,'#f8f0e8','rx="5" filter="url(#in)"')
    o+=band(302,143,290,40,'#00797a',2,7.4,8.8)
    for y in(151.8,174.2):o+=step(319,y,1,'#cfa964',1,4,1.85)+step(575,y,1,'#cfa964',-1,4,1.85)
    o+=T(D['name'],447,172.6,25,'#e9f6f2','m',640,1.6)
    o+=T(f"HR: {D['hr']}",447,208.8,24.6,'#231815','m',660,2.2)
    f='#4a1016';o+=R(361,209.6,170,1.9,f)+R(363,212.2,166,1.2,'#cdbcae')+R(361,212.8,170,1.2,f)
    for x,s in((360.4,1),(531.6,-1)):o+=hook(x,195.4,f,s)
    for k,(l,v,u) in enumerate(D['rows']):
        y=247+k*38.4;o+=T(l,296.5,y+.4,25.8,'#0c6f6f',w=800,k=.875)+T(u,599,y+.2,23.6,'#231815','r',800)+T(f'{v}',577,y+.6,26.4,'#231815','r',700,ls=.7,ak=.85)+R(281,y+8.6,336,1.9,'url(#ln)')
    # equipment
    for k,(n,c) in enumerate(D['equip'][:7]):
        y=140+k*50.35;o+=R(638,y,370,45,'#a68a63')
        for x,w in((638,4.6),(695.4,2.2),(700,5),(1003.6,4.4)):o+=R(x,y,w,45,'#6f5b38')
        for x in(643.6,646.6,692,998.8):o+=R(x,y,1.3,45,'#8b7148')
        o+=R(638,y,370,45,'url(#gr)')+R(651,y+2.8,39,39.6,'#d9c9a4')+R(654,y+5.8,33,33.6,'#4a4526');g,m,cf=(OBS,0,violet) if k==6 and re.search('黒曜|Obsidian',n) else ICON[k];w=len(g[0])*(2 if m else 1);u=1.6 if cf is violet else 2;o+=grid(g,670.5-w*u/2,y+22.8-len(g)*u/2,u,cf,m)
        o+=T(n,710,y+33.2,25.4,{'n':'#2a1a10','r':'#7a4bf2'}[c],w=760,ls=.5)
    # journey gauge
    o+=R(273,500,734,124,'#f6efe4','rx="15" filter="url(#in)"')+'<g clip-path="url(#sky)">'+R(279,506,721,112,'#72cbff')
    for x,b,h in((262,570,40),(328,570,24),(410,570,37),(452,570,33),(594,570,24),(640,570,34),(684,570,24),(764,570,38),(822,570,40),(888,570,24),(964,570,36)):o+=peak(x,b,h,'#e8f6ff','#b9dff0')
    o+=R(279,561,721,9,'#d3eaf4')+R(279,569,721,8,'#a9cbd6')+R(279,577,721,14,'#9ad75f')
    for x,y in((312,517),(480,538),(606,538),(762,537),(905,521)):o+=cloud(x,y)
    n=12;on=D['now']/D['goal']*n;o+=R(279,589.6,721,28.4,'#000')
    for k in range(n):x=354+k*48;o+=R(x,592,47.4,23.6,'#ee00a8' if k<int(on) else '#7d0050')+R(x+46.6,592,1.4,23.6,'#c2008a' if k<int(on) else '#33001a')+heart(x+12.8,594,k<int(on))
    o+='</g>'
    for s,x in(('START',317),('GOAL',962)):o+=dot(s,x,597,2.2,'#efe9df')
    px=354+min(on,n)*48;o+='<style>@keyframes hop{0%,49%{transform:none}50%,100%{transform:translateY(-2px)}}.hop{animation:hop .7s infinite}@media(prefers-reduced-motion:reduce){.hop{animation:none}}</style><g class="hop">'+poodle(px-34,544.5)+'</g>'
    gx=948;o+=grid(['1..........','1222222....','12222222222','1222222....','1222.......','1..........']+['1..........']*11,gx+8,546,2.6,lambda v,i,j:{'1':'#e8e2d4','2':'#e2222c'}[v],outline='#1a1210')
    o+=band(406,492,468,36,'#ce464a',2,5.6,5)+band(406,492,140,36,'#c4043a',2,5.6,5).replace('Z"',f'Z"',1)+R(530,492,16,36,'#c4043a')
    for y in(500.6,519):o+=step(420,y,1,'#f0a0a6',1,3,1.9)+step(860,y,1,'#f0a0a6',-1,3,1.9)
    o+=T(D['gauge'],484,518.6,23,'#fdeef0','m',700)+T(f"{D['now']}pts / {D['goal']}pts",699,519.4,23.4,'#fdf0ee','m',560,1.5)
    return o+'</svg>'

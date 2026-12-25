from figures import *
INK='#231815';BLUE='#2b6a80';CREAM='#f8f0e8'
def brown(o):return o+inset(261,131,760,501,'#7a6c4b')+R(262,132,758,499,'none','rx="8" stroke="#4a3d24" stroke-width="1.4" opacity=".55"')
def teal(x,y,w,h):
    o=band(x,y,w,h,'#00797a',2,5.4,7)
    for q in(y+h*.28,y+h*.72):o+=step(x+15,q,1,'#cfa964',1,4,1.5)+step(x+w-15,q,1,'#cfa964',-1,4,1.5)
    return o
def msgwin(x,y,w,h,lines,size=25,pad=(12,13),lead=1.42):
    """message window: dark glass, green rules top and bottom, hooked corners, studs outside the sides"""
    o=R(x,y,w,h,'#0b1316','opacity=".88"')+R(x,y,w,h,'none','stroke="#060909" stroke-width="2.4"')+R(x+1,y+1.2,w-2,2.6,'#3e9a6a')+R(x+1,y+h-3.8,w-2,2.6,'#3e9a6a')
    for a,b in((x+2,1),(x+w-2,-1)):
        o+=''.join(curl(a,z,'#58b884',b,c,2) for z,c in((y+4,1),(y+h-4,-1)))+''.join(R(a-b*8.4-2.2,y+9+k*(h-18)/4-2.2,4.4,4.4,'#070a0b') for k in range(5))
    return o+''.join(T(t,x+pad[0],y+pad[1]+size*(1.12+k*lead),size,'#f6f6f2',w=720,maxw=w-2*pad[0]-2) for k,t in enumerate(lines))
def pager(cx,y,t):
    f='#4a1016';o=T(t,cx,y+13,26,INK,'m',680,3)+R(cx-66,y+16,132,1.9,f)+R(cx-66,y+19,132,1.2,f)
    for x,s in((cx-66.6,1),(cx+66.6,-1)):o+=hook(x,y+3,f,s)
    for s in(-1,1):o+=P(f'M{cx+s*110} {y-10}l{s*9} 10l{-s*9} 10M{cx+s*117} {y-10}l{s*9} 10l{-s*9} 10','none',f'stroke="{INK}" stroke-width="3"')
    return o
# ---- companions: one body, small differences, so adding one is a few lines
PAW=['..11.11..','..11.11..','11.....11','11.111.11','..11111..','.1111111.','.1111111.','..11111..']
def paw(x,y,f,u=1.8):return grid(PAW,x,y,u,lambda v,i,j:f,outline=None)
def paging(n,sec):
    # n pages shown in turn, each for sec seconds
    return f'<style>@keyframes pg{{0%{{visibility:visible}}{100/n:.3f}%,100%{{visibility:hidden}}}}.pg{{visibility:hidden;animation:pg {n*sec}s step-end infinite}}'+''.join(f'.d{i}{{animation-delay:{(i-n)*sec if i else 0}s}}' for i in range(n))+'@media(prefers-reduced-motion:reduce){.pg{animation:none}.d0{visibility:visible}}</style>'
def p3(D):
    t=D['team'];n=max(1,len(t));sec=5;o=brown(head('オトモ情報 '+'、'.join(m['name'] for m in t),'オトモ情報',3))
    o+=paging(n,sec)
    o+=teal(272,141,308,36)+T('出撃オトモ情報',426,167.6,24,'#e9f6f2','m',700)
    pos=lambda k:241 if k==0 else 360+(k-1)*59
    ol='stroke="#f1e8cf" stroke-width="5.4" stroke-linejoin="round" paint-order="stroke"'
    def lab(q,y):return T(q,291,y,25,'#2a1d10',w=760,extra=ol)+T('LV',554,y,25,'#2a1d10','r',700,extra=ol)
    o+=lab('筆頭オトモ',226)+lab('オトモ',345)
    for k,m in enumerate(t[:5]):
        y=pos(k);o+=R(288.5,y,277,50,'#fdf7dc','rx="6" stroke="#1c1710" stroke-width="2.4"')+R(292.5,y+4,269,42,'none','rx="4" stroke="#a99c74" stroke-width="1.6"')+face(m['name'],307,y+10.5)+T(m['name'],350,y+35,25,INK,w=700)+T(m['lv'],549,y+35,26,INK,'r',680,.8)
    o+=R(596,140,411,486,CREAM,'rx="6" filter="url(#in)"');L=lambda y:R(598,y,407,1.8,'#6d4a35','opacity=".9"')
    for i,m in enumerate(t):
        g=pager(805,156,f'{i+1} / {n}')+face(m['name'],604,193.5)+T(m['name'],643,219,25.5,INK,w=700)+T('LV',915,219,25,BLUE,w=640)+T(m['lv'],1001,219,26,INK,'r',680,.8)+L(225.4)
        if i<5:g+=R(288.5,pos(i),277,50,'none','rx="6" stroke="#ffee4a" stroke-width="5"')
        for k,(a,b) in enumerate(m['rows'][:9]):
            y=257+k*33.6;g+=T(a,600,y,23.4,BLUE,w=760)+L(y+6)
            g+=''.join(paw(744+j*38,y-15,'#1f7d8c' if j<b else '#cfc6be') for j in range(5)) if isinstance(b,int) else T(b,742,y,23.6,INK,w=720,maxw=258)
        o+=f'<g class="pg d{i}">'+g+T('コメント',600,559.6,23.4,BLUE,w=760)+R(599,570,406,36,'#c9c2bb')+T(m['comment'],605,597,24,INK,w=720,maxw=394)+'</g>'
    return o+'</svg>'
BAR=['#ff4f5e','#96eaf2','#ddd35e','#63bd80','#c2a5d6','#f79b63','#9fbcff','#fbb8f2','#aaa9a7','#ff5a00','#ffffff','#a9d264','#f7879a','#4fecc6','#c1952c']
def p4(D):
    n=len(D['charts']);sec=5
    o=brown(head('使用言語の頻度','武器使用頻度',4))+paging(n,sec)
    xs=[371+i*(543/max(1,n-1)) if n>1 else 640 for i in range(n)]
    for i,(tab,bars,line) in enumerate(D['charts']):
        c=xs[i];g=R(c-91,150,182,52,'#f8a81c')
        for x in(c-89.5,c-85.5,c+85.5,c+89.5):g+=R(x-.9,150,2,52,'#fff')
        for x,s in((c-78,1),(c+78,-1)):
            g+=R(x if s>0 else x-1.6,153,1.6,46,'#fff')
            for y,t in((153,1),(199,-1)):g+=curl(x,y,'#fff',s,t,2.2)
        g+=R(c-71,153,142,1.6,'#fff')+R(c-71,197.6,142,1.6,'#fff')
        for q,x in zip(D['charts'],xs):g+=T(q[0],x,185,24.5,'#fff','m',720,maxw=150)
        g+=R(280,216,722,362,'#28221b')+R(338,276,662,2,'#d8141c')+T(str(line),334,288,21.5,'#f4efe6','r',640,maxw=46)+T('KB',992,243,22,'#b9ab8c','r',700)
        for k,(name,v,ab) in enumerate(bars[:15]):
            x=365.5+k*43.2;h=min(327,max(3,v/line*296.5));g+=R(x-9.6,573-h,19.2,h,BAR[k])+T(str(v),x,573-h-7,21.5,'#f8f4ec','m',680,.2,maxw=38,extra='stroke="#28221b" stroke-width="5" stroke-linejoin="round" paint-order="stroke"')
            g+=R(x-19.5,583,39,34,'#0a0806','rx="3.4"')+R(x-17.5,585,35,30,mix(BAR[k],'#000000',.16),'rx="2"')+R(x-15.5,586.4,31,1.6,'#ffffff','opacity=".35"')+T(ab,x,608.6,21,'#0c0906','m',860,maxw=33)
        o+=f'<g class="pg d{i}">{g}</g>'
    return o+R(280,575.6,722,2.2,'#fff')+'</svg>'
def cover(D,m=False):
    """page 1: everyone lined up, and a few words from the owner. Phones (m) get the words in large type below the picture"""
    from figures import backdrop
    from quest import wrap
    # the window stands on y=700 and grows upwards with the lines; past six lines the type shrinks instead
    G=[q for t in D['greet'] for q in wrap(t.replace('|',''),26,680,99)];k=min(1,6/len(G));W=round(len(G)*44.7*k+35)
    o=head(D['alt']+'の表紙','',1);o=o[:o.index('</defs>')+7]+scene()+backdrop(True,474 if m else min(474,688-W))
    o+=tag(1051,40,202,30,key(1090,45,'L')+T('1 / 7',1157,64,23,'#f4f4f4','m',640,3.4)+key(1202,45,'R'))
    if m:
        L=[q for t in D['greet'] for u in t.split('|') for q in wrap(u,58,1156,9)];H=len(L)*97+66
        return o.replace('viewBox="0 0 1280 720"',f'viewBox="0 0 1280 {H+736}"',1)+R(0,720,1280,H+16,'#0b1316')+msgwin(16,728,1248,H,L,58,(46,40),1.67)+'</svg>'
    return o+msgwin(20,700-W,736,W,G,round(26*k,1),(28,24),1.72)+'</svg>'
def p5(D):
    o=brown(head('最近の活動','狩人生活日記',5))+teal(272,141,734,35)+T('総プレイ日数',315,167,24.5,'#e9f6f2',w=700)+T(f"{D['days']}日",972,167,25,'#e9f6f2','r',640,1)+inset(272,184,736,436,'#4f3f2b',0)
    C=dict(g='#5cf05c',c='#5fe8f4',w='#fbf8f0',y='#f8ee4a');days=D['diary'];n=max(1,(len(days)+1)//2)  # two days to a page
    if n>1:o+=paging(n,8)
    for i,e in enumerate(days):
        if i%2==0:o+=('</g>' if i else '')+(f'<g class="pg d{i//2}">' if n>1 else '<g>');y=218
        o+=T(e['date'],316,y,25.5,'#fbf8f0',w=640,ls=.4)+R(313,y+8,655,2,'#fbf8f0');y+=38
        for c,t in e['lines']:
            x={'g':326,'c':342,'w':339,'y':340}[c]
            if c=='c':o+=paw(x,y-18,C['c'],2.2);x+=27
            o+=T(t,x,y,24.4,C[c],w=720,maxw=965-x);y+=38
    return o+('</g>' if days else '')+P('M627 614l11 7l11-7M627 619l11 7l11-7','none','stroke="#f8ee4a" stroke-width="2.6"')+'</svg>'
# engraved pictures, centred on 0 0: (stroked lines, filled shapes). The emblem stays inside the centre tile, the scrolls sit on the ring
EM={'貢献':('M-15 -6L-8 -16H8L15 -6L0 19ZM-15 -6H15M-8 -16L-4 -6L0 19L4 -6L8 -16M-4 -6L0 -16L4 -6','M-8 -16L-4 -6H-15Z'),
    '連続':('M0 19C-12 19 -17 10 -14 0C-12 -6 -7 -9 -7 -16C-1 -12 1 -6 0 -1C3 -4 5 -8 4 -13C12 -6 16 3 13 10C11 16 6 19 0 19Z','M0 17C-5 17 -8 13 -6 8C-5 5 -2 3 -1 -1C2 3 5 7 4 11C4 14 2 17 0 17Z'),
    '執筆':('M-15 17L-11 7L9 -13C12 -16 16 -16 17 -14C18 -11 16 -8 13 -6L-6 13ZM-11 7L-6 13M6 -10L10 -6M-15 17L-10 15','M-15 17L-13 12L-10 15Z'),
    '作品':('M-16 -14H16V14H-16ZM-11 -9H11V9H-11Z','M-11 9L-4 -1L1 5L5 1L11 9ZM5 -5h3v3h-3Z'),
    '言語':('M-7 -17C-12 -17 -12 -13 -12 -8C-12 -3 -13 -1 -17 0C-13 1 -12 3 -12 8C-12 13 -12 17 -7 17M7 -17C12 -17 12 -13 12 -8C12 -3 13 -1 17 0C13 1 12 3 12 8C12 13 12 17 7 17','M-5 -2h4v4h-4ZM2 -2h4v4h-4Z'),
    '提案':('M-11 19V-17M-11 -16C-3 -20 3 -10 13 -14V4C3 8 -3 -2 -11 2','M-11 -16C-3 -20 3 -10 13 -14V4C3 8 -3 -2 -11 2Z')}
RING='M0 -50v-7M-3.5 -53.5h7M0 50v7M-3.5 53.5h7'
RINGF='M0 -46l-4 -4l4 -4l4 4ZM0 46l-4 4l4 4l4 -4ZM-34 -14l3 -3l3 3l-3 3ZM-14 -34l3 -3l3 3l-3 3ZM34 -14l-3 -3l-3 3l3 3ZM14 -34l-3 -3l-3 3l3 3ZM-34 14l3 3l3 -3l-3 -3ZM-14 34l3 3l3 -3l-3 -3ZM34 14l-3 3l-3 -3l3 -3ZM14 34l-3 3l-3 -3l3 -3Z'
MC=[('#fcae22','#a9b40a','#e9e24a','#231a08'),('#1cc9b4','#1fcfb0','#8df5dc','#f4fffc'),('#6b7072','#aaa39d','#ddd6d0','#f4f4f4'),('#1486b8','#3fb4e6','#a9e6ff','#f0fbff'),('#0a0a55','#1e25b8','#5b66e8','#eef0ff'),('#cf0a12','#b3160f','#ee5a3a','#fff0ee')]
def medal(x,y,b,c,pc,name):
    # one engraved picture under five tiles: four sides of the ring clockwise from the upper left, then the centre. 20% lifts one
    a,i=66,33;on=min(5,pc//20);k=f'md{int(x)}{int(y)}'
    dia=lambda r_:f'M{x} {y-r_}L{x+r_} {y}L{x} {y+r_}L{x-r_} {y}Z'
    tile=[(-a,0,0,-a,0,-i,-i,0),(0,-a,a,0,i,0,0,-i),(a,0,0,a,0,i,i,0),(0,a,-a,0,-i,0,0,i)]
    d=''.join('M'+'L'.join(f'{x+t[j]} {y+t[j+1]}' for j in range(0,8,2))+'Z' for t in tile[:on])+(dia(i) if on>4 else '')
    # bevelled metal bezel and the plain black of tiles still to come
    o=P(dia(82),'#1a140c','transform="translate(2 3)" opacity=".38"')+P(dia(80),'#46413c')+P(f'M{x-80} {y}L{x} {y-80}L{x+80} {y}L{x+73} {y}L{x} {y-73}L{x-73} {y}Z','#77716a')+P(f'M{x-78} {y}L{x} {y-78}','none','stroke="#a39c92" stroke-width="1.6"')+P(f'M{x-80} {y}L{x} {y+80}L{x+80} {y}','none','stroke="#1d1a18" stroke-width="2.4"')
    o+=P(dia(73),'#3a3531')+P(dia(a),'#1b1714')+P(f'M{x-a+5} {y}L{x} {y-a+5}L{x+a-5} {y}','none','stroke="#1a1512" stroke-width="7" opacity=".45"')+P(dia(a),'none','stroke="#1d1a18" stroke-width="2"')
    ink=mix(b,'#000000',.6);hi=mix(c,'#ffffff',.55);ln,fl=EM.get(name,EM['作品'])
    art=lambda f,dx:f'<g transform="translate({x+dx} {y+dx})" stroke="{f}" stroke-linecap="round" stroke-linejoin="round">'+P(RING,'none','stroke-width="3"')+P(RINGF,f,'stroke-width="1"')+'<g transform="scale(1.5)">'+P(fl,f,'stroke-width=".6"')+P(ln,'none','stroke-width="2.3"')+'</g></g>'
    if on:
        o+=f'<clipPath id="{k}"><path d="{d}"/></clipPath><g clip-path="url(#{k})">'+P(dia(a+1),b)+P(f'M{x} {y-a}L{x+a} {y}L{x-a} {y}Z',c,'opacity=".28"')+f'<path d="{dia(a)}" fill="url(#mlit)"/>'
        o+=P(dia(a-4),'none',f'stroke="{hi}" stroke-width="1.6" opacity=".8"')+P(dia(a-8),'none',f'stroke="{ink}" stroke-width="2.4"')+P(dia(a-11.5),'none',f'stroke="{hi}" stroke-width="1.2" stroke-dasharray="2.4 3" opacity=".9"')
        o+=art(hi,1.4)+art(ink,0)
        o+='</g>'
    return o
def p6(D):
    o=brown(head('勲章','勲章',6))+'<radialGradient id="mlit" cx=".42" cy=".38" r=".62"><stop offset="0" stop-color="#fff" stop-opacity=".42"/><stop offset=".55" stop-color="#fff" stop-opacity=".08"/><stop offset="1" stop-color="#000" stop-opacity=".18"/></radialGradient>'
    for k,(n,pc) in enumerate(D['medals'][:6]):
        x=427+(k%3)*250.5;y=231+(k//3)*177;a,b,c,f=MC[k];l=x-161
        o+=band(l,y-35,130,66,a,4,2.6,6)+R(l+6,y-35,1.6,66,'#fff','opacity=".8"')+T('達成度',l+13,y-11,22.6,f,w=740)+T(f'{pc}%',l+13,y+22,24.6,f,w=700)
        dm=lambda r_:f'M{x} {y-r_}L{x+r_} {y}L{x} {y+r_}L{x-r_} {y}Z'
        if k==0:o+=P(dm(88),'#fcae22')
        o+=medal(x,y,b,c,pc,n)
        o+=T(n,x,y-62,25,'#fbf3dc','m',820,1,extra='stroke="#2a1d10" stroke-width="5" stroke-linejoin="round" paint-order="stroke"')
    o+=R(311,498,652,124,CREAM,'rx="3" stroke="#3d3222" stroke-width="2.2" filter="url(#in)"')
    for x in(319,955):
        for y in(505,615):o+=f'<circle cx="{x}" cy="{y}" r="5" fill="#1d1712"/><circle cx="{x-1.4}" cy="{y-1.4}" r="1.6" fill="#8a7c66"/>'
    return o+R(330,560,614,1.8,'url(#ln)')+T('達成度',478,547,27,'#857509',w=780)+T(f"{D['mrate']}%",760,547,28,INK,'m',680,.6)+T('総取得勲章数',476,598,27,'#857509',w=780)+T(str(D['mcount']),746,598,28,INK,'m',680,.6)+'</svg>'
def save(D):
    h=head('ゲームデータの選択','',1);i=h.index('<filter id="sh"');o=h[:h.index('<defs>')+6]+f'<g id="wAx">{axe()}</g>'+hunter_defs()+h[i:h.index('</filter>',i)+9]+'<filter id="wall" x="0" y="0" width="1" height="1"><feTurbulence type="fractalNoise" baseFrequency=".035 .05" numOctaves="5" seed="11" result="n"/><feDiffuseLighting in="n" surfaceScale="4.6" lighting-color="#9fb0b2" result="l"><feDistantLight azimuth="230" elevation="40"/></feDiffuseLighting><feComposite in="SourceGraphic" in2="l" operator="arithmetic" k1="1.5" k2=".12"/></filter><radialGradient id="vg" cx=".66" cy=".42" r=".8"><stop offset="0" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".8"/></radialGradient><linearGradient id="wd" x2="0" y2="1"><stop offset="0" stop-color="#c79a78"/><stop offset=".5" stop-color="#8d6248"/><stop offset="1" stop-color="#6b4632"/></linearGradient></defs><style>@keyframes gl{0%,100%{opacity:.25}50%{opacity:1}}.gl{animation:gl 1.6s ease-in-out infinite}@keyframes hop{0%,49%{transform:none}50%,100%{transform:translateY(-6px)}}.hop{animation:hop .9s infinite}.h2{animation-delay:-.45s}@media(prefers-reduced-motion:reduce){.gl,.hop{animation:none}}</style>'
    # stone wall with a carved wheel
    w=R(0,0,1280,720,'#2a3434');rnd=random.Random(2);y=-20
    while y<720:
        # big uneven slabs with chipped corners, the seams only faint
        h=rnd.choice((96,120,140));x=-rnd.randint(0,160)
        while x<1280:
            q=rnd.choice((170,220,260,320));c=[rnd.choice((0,4,9,14)) for _ in range(4)];e=lambda:round(rnd.uniform(-2.5,2.5))
            w+=poly([(x+c[0],y+e()),(x+q-c[1],y+e()),(x+q,y+c[1]),(x+q+e(),y+h-c[2]),(x+q-c[2],y+h),(x+c[3],y+h+e()),(x,y+h-c[3]),(x+e(),y+c[0])],mix('#34403f','#4b5756',rnd.random()),'stroke="#1a2122" stroke-width="2.6"')
            if rnd.random()<.45:cx,cy=x+rnd.randint(20,q-20),y+rnd.randint(12,h-12);w+=poly([(cx,cy),(cx+rnd.randint(6,14),cy+rnd.randint(-4,4)),(cx+rnd.randint(2,8),cy+rnd.randint(5,11))],'#222b2b')
            x+=q
        y+=h
    # carved relief: a wheel, a studded belt and gem bosses
    for r_,sw in((250,16),(196,7),(96,14)):w+=f'<circle cx="905" cy="372" r="{r_}" fill="none" stroke="#1f2728" stroke-width="{sw}"/><circle cx="902" cy="369" r="{r_}" fill="none" stroke="#6b7878" stroke-width="2" opacity=".8"/>'
    for k in range(12):w+=f'<g transform="rotate({k*30} 905 372)">'+R(896,122,18,54,'#1f2728')+R(894,120,2.2,54,'#6b7878','opacity=".8"')+poly([(905,196),(918,262),(892,262)],'#273031')+'</g>'
    for k in range(13):cx,cy=596+k*24,40+k*22;w+=f'<g transform="rotate(45 {cx} {cy})">'+R(cx-7,cy-7,14,14,'#1f2728')+R(cx-8.6,cy-8.6,14,2,'#6b7878','opacity=".7"')+'</g>'
    for cx,cy in((930,44),(1196,96),(776,494),(1220,560)):w+=f'<circle cx="{cx}" cy="{cy}" r="21" fill="#1f2728"/><circle cx="{cx-1.5}" cy="{cy-1.5}" r="21" fill="none" stroke="#6b7878" stroke-width="2" opacity=".7"/><circle cx="{cx}" cy="{cy}" r="6.4" fill="#7c1418"/><circle cx="{cx-1.6}" cy="{cy-1.8}" r="2" fill="#e0606a"/>'
    o+=f'<g filter="url(#wall)">{w}</g>'+R(0,0,1280,720,'url(#vg)')
    # wooden title plate
    pl='M22 50L50 21H392L420 50L392 80H50Z';o+=P(pl,'#2a1a12','transform="translate(2 4)" opacity=".7"')+P(pl,'url(#wd)','stroke="#e2c29c" stroke-width="2.6"')+P('M36 50L56 29H386L406 50L386 72H56Z','none','stroke="#4c2f20" stroke-width="2.4"')
    o+='<clipPath id="pl"><path d="'+pl+'"/></clipPath><g clip-path="url(#pl)" fill="none" stroke="#5a3826" stroke-width="1.3" opacity=".45">'+''.join(f'<path d="M20 {y}q60 {(-1)**k*2.4} 120 0t120 0t120 0t120 0"/>' for k,y in enumerate(range(28,78,6)))+'</g>'
    for x in(35,407):o+=f'<circle cx="{x}" cy="50" r="6.4" fill="#2e6a60" stroke="#7de0c4" stroke-width="2.4"/>'
    for x in(58,384):o+=''.join(R(x-3,y,6,5,'#5fc8b4','stroke="#1f4a44" stroke-width="1.2"') for y in(25,70))
    for s_,x in((-1,74),(1,370)):
        for d in(0,12):o+=P(f'M{x+s_*d} 33l{s_*15} 17l{-s_*15} 17','none','stroke="#efe3d2" stroke-width="5"')
    o+=T('ゲームデータの選択',221,62,31,'#0f5560','m',820,1.4,extra='stroke="#0f5560" stroke-width="7" stroke-linejoin="round"',maxw=270)+T('ゲームデータの選択',221,62,31,'#fff','m',820,1.4,maxw=270)
    def slot(y,fill,bd,on):
        q=R(54,y,564,98,fill,f'rx="10" stroke="{bd}" stroke-width="{5 if on else 3}"')+R(61,y+7,550,84,'none',f'rx="4" stroke="{"#c08a1c" if on else "#8f7a34"}" stroke-width="1.6" opacity=".8"')
        for x,a in((64,1),(608,-1)):
            for z,b in((y+10,1),(y+88,-1)):q+=curl(x,z,'#a8781a' if on else '#83702e',a,b,1.7)
        return q
    G='#1f7a4e'
    def field(l,v,x0,x1,y,mx=0):return T(l,x0+9,y,25,G,w=780)+T(v,x1-9,y,27,INK,'r',680,.6,maxw=mx or x1-x0-26-width(l,25,780))+R(x0,y+6.6,x1-x0,2,'#6d5a2c')+R(x0,y+2.6,2,6,'#6d5a2c')+R(x1-2,y+2.6,2,6,'#6d5a2c')
    def filled(y,on,name,a,b,c):
        return slot(y,'#f3dfa0' if on else '#cdbb84','#fba81a' if on else '#2a2114',on)+band(72,y+15,240,30,'#2d8a5f',2,5,5.6)+step(86,y+22.6,1,'#e8c25c',1,3,1.6)+step(86,y+37.4,1,'#e8c25c',1,3,1.6)+step(298,y+22.6,1,'#e8c25c',-1,3,1.6)+step(298,y+37.4,1,'#e8c25c',-1,3,1.6)+T(name,192,y+39.4,26,'#f2fbf5','m',680,.6,maxw=196)+field(*a,316,600,y+39)+field(*b,72,308,y+80)+field(*c,316,600,y+80)
    o+=filled(146,1,D['name'],('HR',str(D['hr'])),('作品',f"{D['nworks']}本"),('プレイ日数',f"{D['days']}日"))+R(54,146,564,98,'none','rx="10" stroke="#fff2a8" stroke-width="5" class="gl"')
    for y in(262,378):o+=slot(y,'#565441','#17130c',0)+T('NO  DATA',336,y+59,30,'#0d0b08','m',700,5)+R(212,y+63,242,2.2,'#0d0b08')
    # message window
    o+=msgwin(20,602,586,98,['セーブデータを選択してください。'],30)
    # the traveller and companions
    o+='<radialGradient id="tor"><stop offset="0" stop-color="#ffb45a" stop-opacity=".62"/><stop offset=".6" stop-color="#e0702a" stop-opacity=".2"/><stop offset="1" stop-color="#e0702a" stop-opacity="0"/></radialGradient><ellipse cx="930" cy="350" rx="350" ry="360" fill="url(#tor)"/><ellipse cx="930" cy="668" rx="320" ry="24" fill="#000" opacity=".6"/>'+hunter(930,664,.86,blade=WORN+'<use href="#wAx"/></g>',lib=True)
    for k,m in enumerate(D['team'][:4]):o+=f'<g class="hop{" h2" if k%2 else ""}">'+ai(m['name'],(700,806,1064,1186)[k],(690,700,700,688)[k],.98)+'</g>'
    return o+'</svg>'
def crown(x,y,u,big,gold):
    g=['4......4......4','1......1......1','11....141....11','11...11111...11','111.1111111.111','141111111111141','111111111111111','111111111111111','222222222222222','223222232222322','222222222222222','.2222222222222.'] if big else ['4...4...4','1..141..1','1..111..1','11.111.11','111111111','111111111','222232222','.2222222.']
    p={'1':'#f9cf1c','2':'#c98a06','3':'#e0301e','4':'#fff3a0'} if gold else {'1':'#dfe6ee','2':'#93a1b4','3':'#5b87c4','4':'#ffffff'};return grid(g,x,y,u,lambda v,i,j:p[v])
def p7(D):
    o=brown(head('作品の記録','作品狩猟記録',7,(('X','捕獲情報'),('+','紹介文表示'))))+teal(274,148,734,36)+T('作品名',309,174.6,24.5,'#e9f6f2',w=700)+T('狩猟期間',730,174.6,24.5,'#e9f6f2','m',700)+T('狩猟',933,174.6,24.5,'#e9f6f2','m',700)
    for k,(n,a,b,c) in enumerate(D['works'][:9]):
        y=196+k*48;o+=R(305.5,y+1.6,667,37.6,'#2b2214','rx="6" opacity=".45"')+R(305,y,667,37.6,CREAM,'rx="6" stroke="#4e4128" stroke-width="1.8"')+R(307.5,y+2.5,662,32.6,'none','rx="4" stroke="#fffaf2" stroke-width="1.4" opacity=".8"')+R(906,y+3,63,31,'#97e6f0')+T(n,309,y+28.4,25,INK,w=720,maxw=246)+crown(565,y+7.6,2.5,0,1)
        o+=T(a,730,y+28.6,24.4,INK,'r',660)+T('〜',732,y+26,14,INK,w=720)+crown(746,y+5.6,2.1,1,c>=100)+T(b,902,y+28.6,24.4,INK,'r',660)+T(str(c),966,y+28.6,25.4,INK,'r',680,.4,maxw=56)
    for s,x in((-1,293),(1,986)):o+=P(f'M{x} 361v50l{s*25} -25z','#4e4128')+P(f'M{x-s*0} 365v42l{s*21} -21z','#f8e23a')+P(f'M{x+s*3} 373v26l{s*13} -13z','#fff6a0')
    return o+'</svg>'
def sign(t,a,b):
    # signboard that opens a chapter of the README; a and b are the cloth's light and dark
    H=108;o=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 846 {H}" role="img" aria-label={quoteattr(t)}><defs><linearGradient id="g" x2="0" y2="1"><stop stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient><pattern id="w" width="4" height="4" patternUnits="userSpaceOnUse"><path d="M0 .5h4M.5 0v4" stroke="#000" stroke-width=".8" opacity=".12"/><path d="M0 2.5h2M2.5 2v2" stroke="#fff" stroke-width=".7" opacity=".1"/></pattern></defs>'
    o+=R(0,0,846,H,'#17120d')+band(0,5,846,H-10,'url(#g)',5,8,9)+band(0,5,846,H-10,'url(#w)',5,8,9)
    for y in(12,H-14):o+=R(14,y,818,2,'#f2d79a','opacity=".75"')
    o+=f'<g transform="translate(76 {H/2:g})"><path d="M0-46L46 0 0 46-46 0z" fill="#17120d" stroke="#e8c77d" stroke-width="3"/><path d="M0-37L37 0 0 37-37 0z" fill="{b}" stroke="#e8c77d" stroke-width="1"/></g>'
    g=MI[t];u=2.9;o+=grid(g,76-len(g[0])*u/2,H/2-len(g)*u/2,u,lambda v,i,j:'#fff6dc',outline=None)
    o+=T(t,146,70,46,'#fffaf0',w=860,ls=2,extra=f'stroke="{b}" stroke-width="7" stroke-linejoin="round" paint-order="stroke"')
    return o+'</svg>'
MI={'ハンターノート':['.11111..11111.','1.....11.....1','1.111.11.111.1','1.....11.....1','1.111.11.111.1','1.....11.....1','1.111.11.111.1','1.....11.....1','.11111..11111.','......11......'],'集会所':['......11......','....111111....','..1111111111..','11111111111111','..1........1..','..1.11..11.1..','..1.11..11.1..','..1...11...1..','..1...11...1..','..11111111111.'],'クエストカウンター':['.111111111111.','.1..........1.','.1.1111111..1.','.1..........1.','.1.11111111.1.','.1..........1.','.1.11111..111.','.1.......11111','.1.......11111','.111111111111.','..........1.1.'],'アイテムボックス':['..1111111111..','.111111111111.','11..........11','11111.11.11111','1....1111....1','1.....11.....1','1............1','1............1','11111111111111'],'ギルドカード':['11111111111111','1............1','1.111..11111.1','1.111........1','1.111..11111.1','1............1','1.1111111111.1','1............1','1.1111111111.1','1............1','11111111111111'],'勲章':['..11111111..','..1.1..1.1..','...1.11.1...','....1111....','...111111...','..111..111..','..11....11..','..111..111..','...111111...','....1111....'],'オトモ':['.11......11.','.111....111.','.1111111111.','111111111111','111..11..111','111..11..111','111111111111','11111..11111','.1111111111.','...111111...'],'武器使用頻度':['..........11','..........11','......11..11','......11..11','..11..11..11','..11..11..11','..11..11..11','..11..11..11','............','111111111111'],'狩人生活日記':['.1111111111.','.1........1.','.1.111111.1.','.1........1.','.1.111111.1.','.1........1.','.1.1111...1.','.1........1.','.1111111111.'],'作品狩猟記録':['11........11','111......111','.111....111.','..111..111..','...111111...','....1111....','...111111...','.1111..1111.','1111....1111','.11......11.']}

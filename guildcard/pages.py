from figures import *
INK='#231815';BLUE='#2b6a80';CREAM='#f8f0e8'
def brown(o):return o+R(261,131,760,501,'#7a6c4b','rx="9" stroke="#5a4c30" stroke-width="2.4"')+R(264,134,754,495,'none','rx="7" stroke="#93845f" stroke-width="1.6" opacity=".7"')
def teal(x,y,w,h):
    o=band(x,y,w,h,'#00797a',2,5.4,7)
    for q in(y+h*.28,y+h*.72):o+=step(x+15,q,1,'#cfa964',1,4,1.5)+step(x+w-15,q,1,'#cfa964',-1,4,1.5)
    return o
def pager(cx,y,t):
    f='#4a1016';o=T(t,cx,y+13,26,INK,'m',680,3)+R(cx-66,y+16,132,1.9,f)+R(cx-66,y+19,132,1.2,f)
    for x,s in((cx-66.6,1),(cx+66.6,-1)):o+=hook(x,y+3,f,s)
    for s in(-1,1):o+=P(f'M{cx+s*110} {y-10}l{s*9} 10l{-s*9} 10M{cx+s*117} {y-10}l{s*9} 10l{-s*9} 10','none',f'stroke="{INK}" stroke-width="3"')
    return o
# ---- companions: one body, small differences, so adding one is a few lines
def paw(x,y,f,u=2.6):return grid(['.1.1.','1.1.1','..1..','.111.','.111.'],x,y,u,lambda v,i,j:f,outline=None)
def p3(D):
    t=D['team'];n=len(t);sec=5;o=brown(head('オトモ情報 '+'、'.join(m['name'] for m in t),'オトモ情報',3))
    o+=f'<style>@keyframes pg{{0%{{visibility:visible}}{100/n:.3f}%,100%{{visibility:hidden}}}}.pg{{visibility:hidden;animation:pg {n*sec}s step-end infinite}}'+''.join(f'.d{i}{{animation-delay:{(i-n)*sec if i else 0}s}}' for i in range(n))+'@media(prefers-reduced-motion:reduce){.pg{animation:none}.d0{visibility:visible}}</style>'
    o+=teal(272,141,308,36)+T('出撃オトモ情報',426,167.6,24,'#e9f6f2','m',700)
    pos=lambda k:241 if k==0 else 360+(k-1)*59
    def lab(q,y):return T(q,291,y,25,'#efe6cc',w=700)+T('LV',554,y,25,'#efe6cc','r',640)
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
    o=brown(head('使用言語の頻度','武器使用頻度',4))+f'<style>@keyframes pg{{0%{{visibility:visible}}{100/n:.3f}%,100%{{visibility:hidden}}}}.pg{{visibility:hidden;animation:pg {n*sec}s step-end infinite}}'+''.join(f'.d{i}{{animation-delay:{(i-n)*sec if i else 0}s}}' for i in range(n))+'@media(prefers-reduced-motion:reduce){.pg{animation:none}.d0{visibility:visible}}</style>'
    xs=[371+i*(543/max(1,n-1)) if n>1 else 640 for i in range(n)]
    for i,(tab,bars,line) in enumerate(D['charts']):
        c=xs[i];g=R(c-91,150,182,52,'#f8a81c')
        for x in(c-89.5,c-85.5,c+85.5,c+89.5):g+=R(x-.9,150,2,52,'#fff')
        for x,s in((c-78,1),(c+78,-1)):
            g+=R(x if s>0 else x-1.6,153,1.6,46,'#fff')
            for y,t in((153,1),(199,-1)):g+=curl(x,y,'#fff',s,t,2.2)
        g+=R(c-71,153,142,1.6,'#fff')+R(c-71,197.6,142,1.6,'#fff')
        for q,x in zip(D['charts'],xs):g+=T(q[0],x,185,24.5,'#fff','m',720,maxw=150)
        g+=R(280,216,722,362,'#28221b')+R(338,276,662,2,'#d8141c')+T(str(line),332,287.6,22.5,'#f4efe6','r',620,maxw=48)+T('KB',990,240,18,'#b9ab8c','r',700)
        for k,(name,v,ab) in enumerate(bars[:15]):
            x=365.5+k*43.2;h=min(327,max(3,v/line*296.5));g+=R(x-9.6,573-h,19.2,h,BAR[k])+T(str(v),x,573-h-7,18.4,'#f8f4ec','m',660,.3,maxw=41)
            g+=R(x-17,585,34,31,'#0a0806','rx="3"')+R(x-15,587,30,27,mix(BAR[k],'#000000',.18),'rx="1.6"')+T(ab,x,607.4,17,'#0c0906','m',860,maxw=27)
        o+=f'<g class="pg d{i}">{g}</g>'
    return o+R(280,575.6,722,2.2,'#fff')+'</svg>'
def cover(D):
    """page 1: everyone lined up, nothing but a greeting"""
    from figures import backdrop
    o=head(D['alt']+'の表紙','',1);o=o[:o.index('</defs>')+7]+scene()+backdrop(True)
    o+=tag(1051,40,202,30,key(1090,45,'L')+T('1 / 7',1157,64,23,'#f4f4f4','m',640,3.4)+key(1202,45,'R'))
    o+=R(20,602,586,98,'#0b1512','opacity=".86"')+R(20,602,586,98,'none','stroke="#2f7a52" stroke-width="2.6"')
    for x,a in((22,1),(604,-1)):
        for z,b in((604,1),(698,-1)):o+=curl(x,z,'#58b884',a,b,2)
    return o+T(D['greet'],31,636,25,'#f6f6f2',w=720,maxw=560)+'</svg>'
def p5(D):
    o=brown(head('最近の活動','狩人生活日記',5))+teal(272,141,734,35)+T('総プレイ日数',315,167,24.5,'#e9f6f2',w=700)+T(f"{D['days']}日",972,167,25,'#e9f6f2','r',640,1)+R(272,184,736,436,'#4f3f2b')
    y=218;C=dict(g='#5cf05c',c='#5fe8f4',w='#fbf8f0',y='#f8ee4a')
    for e in D['diary'][:2]:
        o+=T(e['date'],316,y,25.5,'#fbf8f0',w=640,ls=.4)+R(313,y+8,655,2,'#fbf8f0');y+=38
        for c,t in e['lines']:
            x={'g':326,'c':342,'w':339,'y':340}[c]
            if c=='c':o+=paw(x,y-17,C['c'],2.9);x+=23
            o+=T(t,x,y,24.4,C[c],w=720,maxw=965-x);y+=38
    return o+P('M627 614l11 7l11-7M627 619l11 7l11-7','none','stroke="#f8ee4a" stroke-width="2.6"')+'</svg>'
EM={'貢献':['....11....','...1111...','..11..11..','.11.11.11.','11.1111.11','11.1111.11','.11.11.11.','..11..11..','...1111...','....11....'],'連続':['....1.....','...11.....','...111....','..1111.1..','.11111.11.','.1111.1111','11111.1111','111.11.111','.11.11.11.','..11..11..'],'執筆':['........11','.......111','......111.','.....111..','....111...','...111....','..111.....','.111......','.11.......','1..1111111'],'作品':['.11111111.','11......11','1.1111.1.1','1.1....1.1','1.1111.1.1','1......1.1','1.1111.1.1','1......1.1','11......11','.11111111.'],'言語':['..1....1..','.11....11.','11..11..11','1...11...1','1..11....1','1...11...1','1...11...1','11..11..11','.11....11.','..1....1..'],'提案':['.11....11.','.11...1111','.11....11.','.11....11.','.11...11..','.11111....','.111......','.11.......','.11.......','.11.......']}
MC=[('#fcae22','#a9b40a','#e9e24a','#231a08'),('#1cc9b4','#1fcfb0','#8df5dc','#f4fffc'),('#6b7072','#aaa39d','#ddd6d0','#f4f4f4'),('#1486b8','#3fb4e6','#a9e6ff','#f0fbff'),('#0a0a55','#1e25b8','#5b66e8','#eef0ff'),('#cf0a12','#b3160f','#ee5a3a','#fff0ee')]
def medal(x,y,b,c,pc,art):
    # one engraved picture under five covers: four sides of the ring clockwise from the upper left, then the centre. 20% lifts one
    a,i,u=66,33,2;on=min(5,pc//20);n=a//u;d=''
    def piece(p,q):return 4 if abs(p)+abs(q)<=i else 0 if p<0 and q<0 else 1 if q<0 else 2 if p>=0 else 3
    for r in range(-n,n):
        run=None
        for t in range(-n,n+1):
            p,q=(t+.5)*u,(r+.5)*u;hit=t<n and abs(p)+abs(q)<=a and piece(p,q)<on
            if hit and run is None:run=t
            if not hit and run is not None:d+=f'M{x+run*u:g} {y+r*u}h{(t-run)*u}v{u}h{-(t-run)*u}z';run=None
    dia=lambda r_:f'M{x} {y-r_}L{x+r_} {y}L{x} {y+r_}L{x-r_} {y}Z';k=f'md{int(x)}{int(y)}'
    o=P(dia(a),'#2f2925')+P(f'M{x-a} {y}L{x} {y-a}L{x+a} {y}','none','stroke="#15110f" stroke-width="3"')
    if not on:return o
    ink=mix(b,'#000000',.62)
    o+=f'<clipPath id="{k}"><path d="{d}"/></clipPath><g clip-path="url(#{k})">'+P(dia(a+2),b)+P(f'M{x} {y-a}L{x+a} {y}L{x-a} {y}Z',c,'opacity=".3"')+P(dia(a-1.5),'none',f'stroke="{mix(c,"#ffffff",.35)}" stroke-width="3" stroke-dasharray="2.8 2.8"')+P(dia(56),'none',f'stroke="{ink}" stroke-width="2.4"')
    for s_ in(-1,1):o+=P(f'M{x-6} {y+s_*44}h12M{x} {y+s_*38}v12','none',f'stroke="{ink}" stroke-width="3"')
    return o+art(ink)+'</g>'

def p6(D):
    o=brown(head('勲章','勲章',6))
    for k,(n,pc) in enumerate(D['medals'][:6]):
        x=427+(k%3)*250.5;y=231+(k//3)*177;a,b,c,f=MC[k];l=x-161
        o+=band(l,y-35,130,66,a,4,2.6,6)+R(l+6,y-35,1.6,66,'#fff','opacity=".8"')+T('達成度',l+13,y-11,22.6,f,w=740)+T(f'{pc}%',l+13,y+22,24.6,f,w=700)
        dm=lambda r_:f'M{x} {y-r_}L{x+r_} {y}L{x} {y+r_}L{x-r_} {y}Z'
        if k==0:o+=P(dm(88),'#fcae22')
        o+=f'<g filter="url(#sh)">'+P(dm(80),'#3a3733')+'</g>'+P(dm(73),'none','stroke="#6a645c" stroke-width="2"')+medal(x,y,b,c,pc,lambda ink:grid(EM[n],x-30,y-30,6,lambda v,i,j:ink,outline=None))
        o+=T(n,x,y-62,25,'#2a1d10','m',820,1,extra='stroke="#2a1d10" stroke-width="5" stroke-linejoin="round"')+T(n,x,y-62,25,'#fbf3dc','m',820,1)
    o+=R(311,498,652,124,CREAM,'rx="3" stroke="#3d3222" stroke-width="2.2" filter="url(#in)"')
    for x in(319,955):
        for y in(505,615):o+=f'<circle cx="{x}" cy="{y}" r="5" fill="#1d1712"/><circle cx="{x-1.4}" cy="{y-1.4}" r="1.6" fill="#8a7c66"/>'
    return o+T('20%ごとに、ひとつずつ埋まっていきます。',637,532,25.4,INK,'m',720)+R(330,541,614,1.8,'url(#ln)')+T('達成度',478,573,25,'#857509',w=780)+T(f"{D['mrate']}%",760,573,26,INK,'m',680,.6)+T('総取得勲章数',476,612,25,'#857509',w=780)+T(str(D['mcount']),746,612,26,INK,'m',680,.6)+'</svg>'
def save(D):
    o=head('セーブデータの選択','',1);o=o[:o.index('</defs>')]+'<filter id="wall" x="0" y="0" width="1" height="1"><feTurbulence type="fractalNoise" baseFrequency=".035 .05" numOctaves="5" seed="11" result="n"/><feDiffuseLighting in="n" surfaceScale="4.6" lighting-color="#9fb0b2" result="l"><feDistantLight azimuth="230" elevation="40"/></feDiffuseLighting><feComposite in="SourceGraphic" in2="l" operator="arithmetic" k1="1.5" k2=".12"/></filter><radialGradient id="vg" cx=".66" cy=".42" r=".8"><stop offset="0" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".72"/></radialGradient><linearGradient id="wd" x2="0" y2="1"><stop offset="0" stop-color="#c79a78"/><stop offset=".5" stop-color="#8d6248"/><stop offset="1" stop-color="#6b4632"/></linearGradient></defs><style>@keyframes gl{0%,100%{opacity:.25}50%{opacity:1}}.gl{animation:gl 1.6s ease-in-out infinite}@keyframes hop{0%,49%{transform:none}50%,100%{transform:translateY(-6px)}}.hop{animation:hop .9s infinite}.h2{animation-delay:-.45s}@media(prefers-reduced-motion:reduce){.gl,.hop{animation:none}}</style>'
    # stone wall with a carved wheel
    w=R(0,0,1280,720,'#4c5759');rnd=random.Random(2);y=0
    while y<720:
        h=rnd.choice((54,66,78));x=-rnd.randint(0,90)
        while x<1280:
            q=rnd.choice((110,150,190,230));w+=R(x+1.5,y+1.5,q-3,h-3,mix('#46514f','#5d696b',rnd.random()),'rx="3" stroke="#20282a" stroke-width="3"');x+=q
        y+=h
    for r_,sw in((250,16),(196,7),(96,14)):w+=f'<circle cx="905" cy="372" r="{r_}" fill="none" stroke="#2a3335" stroke-width="{sw}"/><circle cx="902" cy="369" r="{r_}" fill="none" stroke="#7d8b8c" stroke-width="2.4"/>'
    for k in range(12):w+=f'<g transform="rotate({k*30} 905 372)">'+R(896,122,18,54,'#2a3335')+R(894,120,2.4,54,'#7d8b8c')+poly([(905,196),(918,262),(892,262)],'#323d3f')+'</g>'
    o+=f'<g filter="url(#wall)">{w}</g>'+R(0,0,1280,720,'url(#vg)')
    # wooden title plate
    pl='M22 50L50 21H392L420 50L392 80H50Z';o+=P(pl,'#2a1a12','transform="translate(2 4)" opacity=".7"')+P(pl,'url(#wd)','stroke="#e2c29c" stroke-width="2.6"')+P('M36 50L56 29H386L406 50L386 72H56Z','none','stroke="#4c2f20" stroke-width="2.4"')
    for x in(35,407):o+=f'<circle cx="{x}" cy="50" r="6.4" fill="#2e6a60" stroke="#7de0c4" stroke-width="2.4"/>'
    for s_,x in((-1,74),(1,370)):
        for d in(0,12):o+=P(f'M{x+s_*d} 33l{s_*15} 17l{-s_*15} 17','none','stroke="#efe3d2" stroke-width="5"')
    o+=T('セーブデータの選択',221,62,31,'#0f5560','m',820,1.4,extra='stroke="#0f5560" stroke-width="7" stroke-linejoin="round"',maxw=270)+T('セーブデータの選択',221,62,31,'#fff','m',820,1.4,maxw=270)
    def slot(y,fill,bd,on):
        q=R(54,y,564,98,fill,f'rx="10" stroke="{bd}" stroke-width="{5 if on else 3}"')+R(61,y+7,550,84,'none',f'rx="4" stroke="{"#c08a1c" if on else "#8f7a34"}" stroke-width="1.6" opacity=".8"')
        for x,a in((64,1),(608,-1)):
            for z,b in((y+10,1),(y+88,-1)):q+=curl(x,z,'#a8781a' if on else '#83702e',a,b,1.7)
        return q
    G='#1f7a4e'
    def field(l,v,x0,x1,y,mx=0):return T(l,x0+9,y,22.6,G,w=780)+T(v,x1-9,y,24.6,INK,'r',680,.6,maxw=mx or x1-x0-26-width(l,22.6,780))+R(x0,y+6.6,x1-x0,2,'#6d5a2c')
    def filled(y,on,name,a,b,c):
        return slot(y,'#f3dfa0' if on else '#cdbb84','#fba81a' if on else '#2a2114',on)+band(72,y+15,240,30,'#2d8a5f',2,5,5.6)+step(86,y+22.6,1,'#e8c25c',1,3,1.6)+step(86,y+37.4,1,'#e8c25c',1,3,1.6)+step(298,y+22.6,1,'#e8c25c',-1,3,1.6)+step(298,y+37.4,1,'#e8c25c',-1,3,1.6)+T(name,192,y+38.6,23.6,'#f2fbf5','m',660,.6,maxw=196)+field(*a,316,600,y+39)+field(*b,72,308,y+80)+field(*c,316,600,y+80)
    o+=filled(146,1,D['name'],('HR',str(D['hr'])),('作品',f"{D['nworks']}本"),('プレイ日数',f"{D['days']}日"))+R(54,146,564,98,'none','rx="10" stroke="#fff2a8" stroke-width="5" class="gl"')
    for y in(262,378):o+=slot(y,'#565441','#17130c',0)+T('NO  DATA',336,y+58,27,'#0d0b08','m',700,5)+R(212,y+63,242,2.2,'#0d0b08')
    # message window
    o+=R(20,602,586,98,'#0b1512','opacity=".86"')+R(20,602,586,98,'none','stroke="#2f7a52" stroke-width="2.6"')
    for x,a in((22,1),(604,-1)):
        for z,b in((604,1),(698,-1)):o+=curl(x,z,'#58b884',a,b,2)
    o+=T('続きから始めます。',31,634,24,'#f6f6f2',w=720)+T('下へ進むと、ギルドカードが見られます。',31,668,24,'#f6f6f2',w=720)
    # the traveller and companions
    o+='<radialGradient id="tor"><stop offset="0" stop-color="#ffb45a" stop-opacity=".62"/><stop offset=".6" stop-color="#e0702a" stop-opacity=".2"/><stop offset="1" stop-color="#e0702a" stop-opacity="0"/></radialGradient><ellipse cx="930" cy="350" rx="350" ry="360" fill="url(#tor)"/><ellipse cx="930" cy="668" rx="320" ry="24" fill="#000" opacity=".6"/>'+hunter(930,664,.8)
    for k,m in enumerate(D['team'][:4]):o+=f'<g class="hop{" h2" if k%2 else ""}">'+ai(m['name'],(700,806,1064,1186)[k],(690,700,700,688)[k],.98)+'</g>'
    return o+'</svg>'
def crown(x,y,u,big,gold):
    g=['.....11.....','.1...11...1.','11..1111..11','.1.114411.1.','.1111331111.','.1141331411.','.1111111111.','..22222222..','..23222232..'] if big else ['....1....','...111...','.11.1.11.','111141111','111333111','.1113111.','..22222..']
    p={'1':'#f9cf1c','2':'#c98a06','3':'#e0301e','4':'#fff3a0'} if gold else {'1':'#dfe6ee','2':'#93a1b4','3':'#5b87c4','4':'#ffffff'};return grid(g,x,y,u,lambda v,i,j:p[v])
def p7(D):
    o=brown(head('作品の記録','作品狩猟記録',7,(('X','捕獲情報'),('+','紹介文表示'))))+teal(274,148,734,36)+T('作品名',309,174.6,24.5,'#e9f6f2',w=700)+T('狩猟期間',730,174.6,24.5,'#e9f6f2','m',700)+T('狩猟',933,174.6,24.5,'#e9f6f2','m',700)
    for k,(n,a,b,c) in enumerate(D['works'][:9]):
        y=196+k*48;o+=R(305,y,667,37.6,CREAM,'rx="5" stroke="#4e4128" stroke-width="1.6"')+R(906,y+3,63,31,'#97e6f0')+T(n,309,y+28.4,25,INK,w=720,maxw=246)+crown(565,y+9.5,2.5,0,1)
        o+=T(a,730,y+28.6,24.4,INK,'r',660)+T('〜',732,y+26,14,INK,w=720)+crown(747,y+6.5,2.6,1,c>=100)+T(b,902,y+28.6,24.4,INK,'r',660)+T(str(c),966,y+28.6,25.4,INK,'r',680,.4,maxw=56)
    for s,x in((-1,293),(1,986)):o+=P(f'M{x} 361v50l{s*25} -25z','#4e4128')+P(f'M{x-s*0} 365v42l{s*21} -21z','#f8e23a')+P(f'M{x+s*3} 373v26l{s*13} -13z','#fff6a0')
    return o+'</svg>'
def row(t,sub,c,k):
    # menu ribbon in the style of the quest-counter list, one per clickable section
    o=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 846 56" role="img" aria-label="{t}">'+R(0,0,846,56,'#17120d')
    a,b=c;o+=P('M14 6H846V50H14v-7h6v-7h-6v-9h6v-7h-6z',a)+R(26,6,5,44,b)+R(846-150,6,150,44,b,'opacity=".25"')
    for q in(12,41):o+=R(36,q,796,1.4,'#ffffff','opacity=".28"')
    f='#ffffff' if k else '#16303a';return o+grid(MI[t],46,13,2,lambda v,i,j:f,outline=None)+T(t,88,38,27,f,w=760,ls=1)+T(sub,828,36.6,19,f,'r',700)+'</svg>'
MI={'クエストカウンター':['.111111111111.','.1..........1.','.1.1111111..1.','.1..........1.','.1.11111111.1.','.1..........1.','.1.11111..111.','.1.......11111','.1.......11111','.111111111111.','..........1.1.'],'アイテムボックス':['..1111111111..','.111111111111.','11..........11','11111.11.11111','1....1111....1','1.....11.....1','1............1','1............1','11111111111111'],'ギルドカード':['11111111111111','1............1','1.111..11111.1','1.111........1','1.111..11111.1','1............1','1.1111111111.1','1............1','1.1111111111.1','1............1','11111111111111'],'勲章':['..11111111..','..1.1..1.1..','...1.11.1...','....1111....','...111111...','..111..111..','..11....11..','..111..111..','...111111...','....1111....'],'オトモ':['.11......11.','.111....111.','.1111111111.','111111111111','111..11..111','111..11..111','111111111111','11111..11111','.1111111111.','...111111...'],'武器使用頻度':['..........11','..........11','......11..11','......11..11','..11..11..11','..11..11..11','..11..11..11','..11..11..11','............','111111111111'],'狩人生活日記':['.1111111111.','.1........1.','.1.111111.1.','.1........1.','.1.111111.1.','.1........1.','.1.1111...1.','.1........1.','.1111111111.'],'作品狩猟記録':['11........11','111......111','.111....111.','..111..111..','...111111...','....1111....','...111111...','.1111..1111.','1111....1111','.11......11.']}

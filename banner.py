from pathlib import Path
from random import Random
from math import sin, sqrt, pi
from collections import defaultdict
from xml.etree import ElementTree
from sprites import sprite as teammate
from math import cos, tau
rng=Random(37)
rand=rng.randint
pieces=[]
emit=pieces.append
emit('''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="390" viewBox="0 0 400 130" role="img" aria-labelledby="title desc">
<title id="title">Mr.sans — Co-op Mode</title>
<desc id="desc">C# · Unity · Game Mods. InitLoader (yellow) and Mr.sans (white) overlook a purple bay at sunset.</desc>
<defs>
 <linearGradient id="sky" x2="0" y2="1">
  <stop stop-color="#090931"/><stop offset=".39" stop-color="#362082"/><stop offset=".67" stop-color="#ad3dbc"/><stop offset=".85" stop-color="#fc6993"/><stop offset="1" stop-color="#ffa372"/>
 </linearGradient>
 <linearGradient id="lake" x2="0" y2="1">
  <stop stop-color="#c369c6"/><stop offset=".2" stop-color="#7648bd"/><stop offset=".6" stop-color="#372392"/><stop offset="1" stop-color="#191451"/>
 </linearGradient>
 <linearGradient id="dusk">
  <stop stop-color="#080a2b"/><stop offset=".56" stop-color="#140f47" stop-opacity=".92"/><stop offset="1" stop-color="#24135c" stop-opacity="0"/>
 </linearGradient>
 <linearGradient id="disc" x2="0" y2="1">
  <stop stop-color="#fffee5"/><stop offset=".29" stop-color="#ffe084"/><stop offset=".67" stop-color="#ff9655"/><stop offset="1" stop-color="#ff6087"/>
 </linearGradient>
 <linearGradient id="frost" x2="0" y2="1">
  <stop stop-color="#fff"/><stop offset=".58" stop-color="#fff"/><stop offset=".59" stop-color="#ddfaff"/><stop offset="1" stop-color="#83dfff"/>
 </linearGradient>
 <radialGradient id="halo">
  <stop stop-color="#ffca62" stop-opacity=".95"/><stop offset=".46" stop-color="#ff557b" stop-opacity=".56"/><stop offset="1" stop-color="#ea32b2" stop-opacity="0"/>
 </radialGradient>
 <linearGradient id="line"><stop stop-color="#fff"/><stop offset="1" stop-color="#6defff" stop-opacity="0"/></linearGradient>
 <clipPath id="edge"><rect width="400" height="130" rx="4"/></clipPath>
 <path id="glint" d="M-3 0H-1V-1H0V-3H1V-1H2V0H4V1H2V2H1V4H0V2H-1V1H-3Z"/>
 <g id="comet"><path fill="url(#line)" d="M0 0l42 -18L5 0Z"/><path fill="#fff" d="M-1 0h3v1h-3z"/></g>
 <style>
  text{font-family:Consolas,'Liberation Mono',monospace;font-weight:700}
  .flicker{animation:flash 2.5s ease-in-out infinite alternate}
  .drift{animation:drift 17s steps(18,end) infinite alternate}
  .meteor{animation:shoot 8s linear infinite;opacity:0}
  .tag{animation:jump 1.8s steps(2,end) infinite}
  .water{animation:wave 2.8s steps(5,end) alternate infinite}
  .duck{animation:breathe 2.4s steps(1,end) infinite}
  @keyframes flash{from{opacity:.25}to{opacity:1}}
  @keyframes drift{to{transform:translateX(-18px)}}
  @keyframes jump{0%,100%{transform:translateY(0)}50%{transform:translateY(-2px)}}
  @keyframes shoot{0%{opacity:0;transform:translate(38px,-16px)}4%{opacity:1}12%,100%{opacity:0;transform:translate(-86px,37px)}}
  @keyframes wave{to{transform:translateX(5px)}}
  @keyframes breathe{0%,62%,100%{transform:scaleY(1)}50%{transform:scaleY(.955)}}
  @media(prefers-reduced-motion:reduce){*{animation:none!important}}
 </style>
</defs>
<g clip-path="url(#edge)">
<rect width="400" height="92" fill="url(#sky)"/>
<rect y="91" width="400" height="39" fill="url(#lake)"/>
<circle cx="278" cy="62" r="98" fill="url(#halo)"/>
<g shape-rendering="crispEdges">''')
def box(x,y,w,h=1):
    return f'M{x} {y}h{w}v{h}h-{w}Z'
def path(d,color,attr=''):
    emit(f'<path fill="{color}" {attr}d="{d}"/>')
def render(data):
    for c,ds in data.items():
        path(''.join(ds),c)
def sprite(rows,colors):
    data=defaultdict(list)
    for y,row in enumerate(rows):
        x=0
        while x<len(row):
            k=row[x];i=x+1
            while i<len(row) and row[i]==k:i+=1
            if k!='.':data[colors[k]].append(box(x,y,i-x))
            x=i
    render(data)
# A curtain of lights across the upper sky
emit('''<defs>
 <linearGradient id="silk" x2="0" y2="1">
  <stop stop-color="#1ad3f7" stop-opacity="0"/><stop offset=".62" stop-color="#5b82ff" stop-opacity=".2"/>
  <stop offset="1" stop-color="#54fbff" stop-opacity=".65"/>
 </linearGradient>
 <style>
 .curtain{animation:sway 9s ease-in-out alternate infinite}
 @keyframes sway{to{transform:translate(-12px,4px);opacity:.58}}
 .embers{animation:embers 6s linear infinite;opacity:0}
 @keyframes embers{0%{transform:translateY(0);opacity:0}30%{opacity:.9}100%{transform:translate(4px,-14px);opacity:0}}
 .bloom{opacity:0;animation:burst 9s ease-out infinite}
 @keyframes burst{0%{opacity:0;transform:scale(.05)}3%{opacity:1}16%{opacity:.94;transform:scale(.93) translateY(1px)}26%,100%{opacity:0;transform:scale(1) translateY(5px)}}
 </style>
 </defs><g class="curtain">''')
for k in range(2):
    for x in range(100,434,2):
        y=round(8+sin(x*.057+k*.6)*6+sin(x*.108+k)*3+sin(x*.025)*7+k*3)
        if y>=1:
            path(box(x,y-20,2,20),'url(#silk)',f'opacity="{.35+sin(x*68)*.13:.2f}" ')
emit('</g>')
# The striped sunset is cut into horizontal pixel runs.
disc=''
for i in range(-34,35):
    h=round(sqrt(34.5**2-i**2))
    if i not in (-1,6,12,13,18,19,23,24,25,28,29,30,31,33,34):
        disc+=box(278-h,60+i,h*2)
path(disc,'url(#disc)')
def cloud(x,y,w,c1,c2):
    sizes=[rand(1,4) for _ in range(w//9)]
    d='';s=''
    for i,h in enumerate(sizes):
        h+=round(4*sin(pi*i/len(sizes)))
        dx=x+i*9
        d+=box(dx,y-h,rand(9,13),h)
        s+=box(dx,y,rand(9,12),rand(1,2))
    path(d+box(x-14,y-2,w+29,2),c1)
    path(s+box(x-6,y,w+14),c2)
emit('<g class="drift">')
for x,y,w in [(167,42,54),(334,36,99),(189,53,45),(390,22,54)]:
    cloud(x,y,w,'#6c339e','#cd50ba')
for x,y,w in [(205,67,54),(316,59,117),(383,49,54)]:
    cloud(x,y,w,'#d1449c','#ff87a0')
emit('</g>')
for i in range(40):
    x=rand(150,420);y=rand(36,79)
    if abs(x-278)>39:
        path(box(x,y,rand(3,20)),rng.choice(['#f87aab','#ffb782','#b042ad']),'opacity=".57" ')
# Mountain ranges behind the bay
def ridge(nodes,c,r):
    d=''; x0=nodes[0][0]
    for (x,y),(nx,ny) in zip(nodes,nodes[1:]):
        for dx in range(x,nx,2):
            t=round(y+(ny-y)*(dx-x)/(nx-x))+rand(-r,r)
            d+=box(dx,t,2,91-t)
    path(d,c)
ridge([(0,62),(178,59),(220,74),(236,70),(264,83),(284,85),(314,69),(322,71),(366,48),(400,63)],'#993e9f',1)
ridge([(0,70),(180,60),(208,73),(224,69),(246,81),(266,87),(290,88),(336,71),(352,73),(400,48)],'#632f99',1)
for layer,(color,left,right) in enumerate([('#492681',269,292),('#1c1959',250,305)]):
    x=96;data=defaultdict(list)
    while x<400:
        if left<x<right:x=right
        w=rand(3,9)
        h=rand(3,10)+int(abs(x-278)*.08)
        if x in range(210,217) or x in range(368,376):h+=13
        if x>left-12 and x<right+12:h=rand(2,6)
        top=91-h
        data[color].append(box(x,top,w,h))
        if rand(0,3)==1:
            data[color].append(box(x+1,top-3,1,3))
            data['#ff8da5'].append(box(x+1,top-4,1))
        for j in range(top+1,90,3):
            if rand(0,3)==1:data[rng.choice(['#fa8dcc','#9781ff','#ffb579'])].append(box(x+1,j,rand(1,w-2)))
        x+=w+rand(0,2)
    render(data)
for k in range(4):
    emit(f'<g class="water" style="animation-delay:-{k*.75}s">')
    data=defaultdict(list)
    for _ in range(36):
        y=rand(92,129);x=rand(110,385)
        data[rng.choice(['#6940c4','#ac69d2','#4635a2'])].append(box(x,y,rand(2,17)))
    for _ in range(13):
        y=rand(91,127);x=rand(254,289)
        data[rng.choice(['#ffad81','#ff79aa','#f079ce'])].append(box(x,y,rand(3,14)))
    render(data);emit('</g>')
emit('</g><rect width="271" height="130" fill="url(#dusk)"/>')
emit('<g shape-rendering="crispEdges">')
for k in range(6):
    ds=''
    for _ in range(45):
        x=rand(3,398);y=rand(2,85)
        if (x-278)**2+(y-60)**2<39**2 or (x<196 and 21<y<85) or (x>194 and y>43):continue
        ds+=box(x,y,1)
    path(ds,['#7cc6ff','#dd9dff','#ffe3bf'][k%3],f'class="flicker" style="animation-delay:-{k*.72}s" ')
for i,(x,y,s) in enumerate([(30,13,.7),(107,20,.75),(161,10,1),(199,36,.7),(205,65,1),(230,16,.8),(309,17,.6),(377,10,.8),(355,35,1),(13,78,.6),(140,94,.8),(68,97,.6)]):
    emit(f'<use href="#glint" transform="translate({x} {y}) scale({s})" fill="{["#ffe1ba","#88eaff","#fe8ec7"][i%3]}" class="flicker" style="animation-delay:-{i*.62}s"/>')
emit('</g>')
for i,(x,y) in enumerate([(226,13),(386,8),(127,9)]):
    emit(f'<g transform="translate({x} {y})"><g class="meteor" style="animation-delay:-{i*2.65+.45}s"><use href="#comet"/></g></g>')
emit('<g shape-rendering="crispEdges">')
# Grassy banks and illuminated shoreline.
for base,beg,end,dir in [(118,0,226,1),(106,243,409,-1)]:
    data=defaultdict(list)
    for x in range(beg,end,3):
        y=base+round(((x-145)/44) if dir==1 else min(0,(362-x)/3))
        if dir==1:y+=round(4*sin((x-38)/37))+rand(-1,1)
        elif x<268:y+=round((268-x)/3)
        y=min(129,y)
        data['#090a28'].append(box(x,y,3,132-y))
        data['#391755'].append(box(x,y,3,rand(2,8)))
        data['#792989'].append(box(x,y,3,rand(1,4)))
        data[rng.choice(['#e162bc','#ad4fae','#ff91a6'])].append(box(x,y,3))
        if x<280 or x>352:
            for a in range(rand(1,4)):
                h=rand(1,7)
                data[rng.choice(['#3c226b','#1e114b','#8f3c92'])].append(box(x+a,y-h,1,h))
                if rand(0,4)==2:data[rng.choice(['#f55a9a','#74e3fa','#ffaf67'])].append(box(x+a,y-h-1,1))
    render(data)
for x,y,s in [(5,75,1.8),(20,89,1.2),(35,102,.6),(371,84,.9),(383,61,1.5),(398,33,2.4)]:
    emit(f'<g transform="translate({x} {y}) scale({s})">')
    d=box(-1,0,2,32)
    for i in range(3,25):
        n=int(i/4)+i%5//2
        d+=box(-n,i,2*n+1)
    path(d,'#0b0a29');emit('</g>')
# Launch small fireworks in the space above the party.
emit('</g>')
for idx,(x,y,col,delay) in enumerate([(220,36,'#56faff',-4.6),(352,24,'#ffa0ef',-.8),(327,18,'#ffeda6',-8.4)]):
    emit(f'<g transform="translate({x} {y})"><g class="bloom" style="animation-delay:{delay}s">')
    for j in range(14):
        a=tau*j/14
        r=15 if j%2 else 11
        for n in range(4):
            path(box(round((r-n*1.85)*cos(a)),round((r-n*1.85)*sin(a)),1.7 if not n else 1,1.7 if not n else 1),col if n else '#fffbd7',f'opacity="{1-.24*n}" ')
    emit('</g></g>')
emit('<g shape-rendering="crispEdges">')
for idx,(x,who,label,tag) in enumerate([(295,'yellow','InitLoader','#ffdd72'), (348,'white','Mr.sans','#83ffff')]):
    emit(f'<g transform="translate({x} 106)">')
    path(box(-18,-1,36,2),'#130c34')
    emit(f'<g transform="scale({1.26 if not idx else 1.34})">{teammate(who)}</g>')
    emit(f'<g class="tag" style="animation-delay:-{.9*idx}s">')
    path('M-4 -53h8l-4 5Z','#191043')
    path('M-3 -53h6l-3 4Z',tag)
    w=25 if not idx else 19
    emit(f'<rect x="{-w}" y="-64" width="{w*2}" height="11" rx="1" fill="#170e35" fill-opacity=".96" stroke="{tag}" stroke-width=".7"/>')
    emit(f'<text y="-55.6" font-size="7.3" fill="{tag}" text-anchor="middle">{label}</text></g></g>')
for i in range(30):
    xx=rng.choice([rand(4,79),rand(186,282),rand(372,398)])
    emit(f'<g transform="translate({xx} {rand(97,119)})"><g class="embers" style="animation-delay:-{i*.41:.2f}s">')
    path(box(0,0,1,1),rng.choice(['#ffd856','#f47cc9','#4dfde9']))
    emit('</g></g>')
# Small controller above the lettering
emit('<g transform="translate(27 21)">')
sprite(['..aaa...aaa..','.aaaaaaaaaaa.','aaaaaaaaaaaaa','aaabaaaaaabaa','aabbbaaabaaaa','aaabaaaaaaaaa','aaaaaaaaaaaaa','aaa.......aaa','aa.........aa'],dict(a='#68f5ef',b='#0f2050'))
emit('</g><text x="45" y="28.5" font-size="8" letter-spacing="1.1" fill="#6df6f9">CO-OP MODE</text>')
glyphs={
'M':['1100011','1110111','1111111','1101011','1100011','1100011','1100011'],
'r':['00000','00000','11011','11111','11000','11000','11000'],
'.':['00','00','00','00','00','11','11'],
's':['00000','00000','01111','11000','01110','00011','11110'],
'a':['00000','00000','01110','00011','01111','11011','01111'],
'n':['00000','00000','11110','11011','11011','11011','11011']}
d='';x=0
for c in 'Mr.sans':
    for y,row in enumerate(glyphs[c]):
        for i,a in enumerate(row):
            if a=='1':d+=box(x+i,y,1)
    x+=len(row)+1
emit(f'<g transform="translate(27 37) scale(4)"><defs><path id="name" d="{d}"/></defs><use href="#name" fill="#8d3abf" y=".92"/><use href="#name" fill="#6575ef" y=".5"/><use href="#name" fill="url(#frost)"/></g>')
emit('''<use href="#glint" transform="translate(54 37)" fill="#fff9c4" class="flicker"/>
<use href="#glint" transform="translate(187 45) scale(.87)" fill="#fff9c4" class="flicker"/>
</g>
<text x="27" y="84" font-size="9" letter-spacing=".95" fill="#eceaff">C# <tspan fill="#ff8ab4">/</tspan> UNITY <tspan fill="#ff8ab4">/</tspan> GAME MODS</text>
<style>
 .greet{font-family:"Microsoft YaHei","PingFang SC",system-ui,sans-serif;font-size:8.2px;fill:#93faff;letter-spacing:.3px}
 .zh{animation:han 14s steps(15,end) -2.4s infinite}
 .en{animation:eng 14s steps(34,end) -2.4s infinite;clip-path:inset(0 100% 0 0)}
 .blink{animation:flash .6s ease-in-out infinite alternate}
 @keyframes han{0%{clip-path:inset(0 100% 0 0)}16%,43%{clip-path:inset(0 0 0 0)}49%,100%{clip-path:inset(0 100% 0 0)}}
 @keyframes eng{0%,50%{clip-path:inset(0 100% 0 0)}69%,93%{clip-path:inset(0 0 0 0)}99%,100%{clip-path:inset(0 100% 0 0)}}
</style>
<text x="27" y="101" fill="#ffa8d2" font-size="11" class="blink">&gt;</text>
<text x="37" y="100" class="greet zh" style="transform-box:fill-box">我们给鸭科夫加了联机。来一局？</text>
<text x="37" y="100" class="greet en" style="transform-box:fill-box">We added co-op to Duckov. Join us?</text>
</g></svg>''')
out=Path(__file__).with_suffix('.svg')
out.write_text('\n'.join(pieces),encoding='utf-8')
ElementTree.parse(out)
print(out.stat().st_size)





"""Draw the project cards, loadout and contribution city. No external assets."""
from pathlib import Path
from collections import defaultdict
from math import sin,cos,pi,sqrt,log1p
from random import Random
from html import escape
from datetime import date
from xml.etree import ElementTree
import json
from items import item
from sprites import sprite

ROOT = Path(__file__).resolve().parent
DATA = json.loads((ROOT/'data.json').read_text(encoding='utf-8'))
rng = Random(240)
rand = rng.randint
parts = []
add = parts.append

def box(x, y, w, h=1):
    return f'M{x} {y}h{w}v{h}h-{w}Z'

def shape(d, c, attr=""):
    add(f'<path fill="{c}" d="{d}" {attr}/>')

def batch(pixels):
    for c, d in pixels.items():
        shape(''.join(d), c)

def group(x=0,y=0,s=1,attr=''):
    add(f'<g transform="translate({x} {y}) scale({s})" {attr}>')

def text(x,y,st,sz,c='#f3f5ff',anchor='start',attr=''):
    add(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{sz}" fill="{c}" {attr}>{escape(st)}</text>')

def start(h,title,top,bottom,glow,desc=''):
    parts.clear()
    add(f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="{3*h}" viewBox="0 0 400 {h}" role="img">
<title>{escape(title)}</title><desc>{escape(desc)}</desc>
<defs>
<linearGradient id="sky" x2="0" y2="1"><stop stop-color="{top}"/><stop offset="1" stop-color="{bottom}"/></linearGradient>
<radialGradient id="bloom"><stop stop-color="{glow}" stop-opacity=".83"/><stop offset="1" stop-color="{glow}" stop-opacity="0"/></radialGradient>
<linearGradient id="shade"><stop stop-color="#090c27" stop-opacity="0"/><stop offset=".19" stop-color="#090c27" stop-opacity=".88"/><stop offset=".61" stop-color="#090c27" stop-opacity=".81"/><stop offset="1" stop-color="#090c27" stop-opacity=".13"/></linearGradient>
<clipPath id="frame"><rect width="400" height="{h}" rx="4"/></clipPath>
<path id="spark" d="M0 -3H1V0H4V1H1V4H0V1H-3V0H0Z"/>
<path id="star" d="M4 0h2v2h1v1h3v2H9v1H8v2h1v2H7V9H6V8H4v1H3v1H1V8h1V6H1V5H0V3h3V2h1Z"/>
<path id="fork" d="M0 0h4v4H3v1h4V4H6V0h4v4H9v2H8v1H6v1h1v3H3V8h1V7H2V6H1V4H0Z"/>
<style>
text{{font-family:Consolas,'Liberation Mono',monospace;font-weight:700}}
.ui{{font-family:'Segoe UI','Microsoft YaHei','PingFang SC','Noto Sans CJK SC',sans-serif}}
.float{{animation:float 2.3s ease-in-out infinite alternate}}
.pulse{{animation:glint 2s ease-in-out infinite alternate}}
.ash{{opacity:0;animation:ash 5s linear infinite}}
.go{{animation:go 2s steps(3,end) infinite alternate}}
@keyframes float{{to{{transform:translateY(-2.6px)}}}}
@keyframes glint{{from{{opacity:.23}}to{{opacity:1}}}}
@keyframes ash{{0%{{opacity:0}}35%{{opacity:1}}100%{{opacity:0;transform:translate(6px,-26px)}}}}
@keyframes go{{to{{transform:translate(2px,-2px)}}}}
@media(prefers-reduced-motion:reduce){{*{{animation:none!important}}}}
</style></defs>
<g clip-path="url(#frame)">
<rect width="400" height="{h}" fill="url(#sky)"/>''')

def glow(x,y,rx,ry,op):
    add(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" opacity="{op}" fill="url(#bloom)"/>')

def sky(h,n):
    for i in range(5):
        d=''.join(box(rand(1,399),rand(1,h),1) for _ in range(n//5))
        shape(d, ['#9089fc','#ffbccc','#96e9ff','#fff6cc','#a0a0ff'][i],f'class="pulse" style="animation-delay:-{i*.73}s"')
    for i in range(n//16):
        add(f'<use href="#spark" fill="#ffe4ed" transform="translate({rand(2,395)} {rand(3,h)}) scale(.6)" class="pulse" style="animation-delay:-{i*.46}s"/>')

def embers(startx,endx,y,count,clrs):
    for i in range(count):
        group(rand(startx,endx),y-rand(0,20))
        shape(box(0,0,1,rand(1,2)),rng.choice(clrs),f'class="ash" style="animation-delay:-{i*.39:.2f}s"')
        add('</g>')

def save(name):
    add('</g></svg>')
    s='\n'.join(parts)
    ElementTree.fromstring(s)
    (ROOT/f'{name}.svg').write_text(s,encoding='utf-8')

def project(i):
    h=62
    q=DATA['projects'][i]
    if i==0:
        title='逃离鸭科夫 · 联机 Mod'
        subtitle='Duckov Co-op   /   Mr.sans × InitLoader'
        accent='#56ffea'
        start(h,title,'#0d103b','#195386','#14eecf',subtitle)
    else:
        title='sulfur-core'
        subtitle='火湖墨画  ·  Mod 与插件通用 API'
        accent='#ffb667'
        start(h,title,'#210e3b','#893059','#ff6126',subtitle)
    glow(35,34,71,51,.88)
    glow(336,64,108,48,.6)
    sky(50,58)
    add('<g shape-rendering="crispEdges">')
    for layer,c in enumerate((['#17738d','#12516f','#0d2747'] if not i else ['#973355','#5c214d','#361639'])):
        d=''
        for x in range(0,400,2):
            y=round(43+layer*6+sin(x*.084+layer)*4+sin(x*.18)*2+rand(-1,1))
            d+=box(x,y,2,67-y)
        shape(d,c)
    if i==0:
        for x in range(0,422,6):
            tall=rand(6,21)
            if 18<x<58:tall//=2
            y=rand(53,62)
            d=box(x,y-tall,1,tall)
            for off in range(3,tall):
                w=round(off*.26)-(off%4)//2
                if w>0:d+=box(x-w,y-tall+off,2*w+1)
            shape(d,'#09182f')
    else:
        for x in range(0,400,4):
            y=rand(54,59)
            shape(box(x,y,4,9),'#261331')
            shape(box(x,y,4),rng.choice(['#ff762b','#e23254','#fba54e']))
        for x in [1,6,10,52,58,60,385,391,398]:
            h=rand(9,27)
            shape(box(x,62-h,6,h),'#25112b')
            shape(box(x,62-h,5),'#fe5838')
    add('</g><rect width="400" height="62" fill="url(#shade)"/>')
    embers(1,60,57,25,[accent,'#fff7af'])
    embers(260,399,62,28,[accent,'#ffe0ba'])
    group(35,53,1.34)
    add(item('loot' if not i else 'core'))
    add('</g>')
    text(70,29,title,13.6 if i==0 else 15,attr='class="ui"' if not i else '')
    text(70,45,subtitle,7.3 if not i else 8.6,accent,attr='class="ui" style="font-weight:600"')
    for x,key,sym,color in [(260,'stars','star','#ffda78'),(324,'forks','fork',accent)]:
        add(f'<use href="#{sym}" fill="{color}" transform="translate({x} 21) scale(.85)"/>')
        text(x+12,29,f'{q[key]:,}',10.7)
        text(x+12,42,key.upper(),6.7,'#cbc7ec',attr='letter-spacing=".45"')
    group(377,26)
    shape('M0 0h10v10H8V4l-8 8-2-2 8-8H0Z',accent,'class="go"')
    add('</g>')
    save('duckov' if i==0 else 'sulfur')

def stack():
    start(81,'Tech stack','#090c25','#2b115b','#5f55fa','C# · Unity · .NET · BepInEx · Git')
    glow(178,70,230,64,.46)
    sky(58,76)
    add('<g stroke="#987fff" stroke-width=".38" opacity=".44">')
    for x in range(-100,501,24):
        add(f'<path d="M{x} 53L{x+(x-200)*.6} 83"/>')
    for y in [53,55,58,62,67,74]:
        add(f'<path d="M0 {y}h400"/>')
    add('</g>')
    text(19,15,'TECH STACK',8.3,'#a29fff',attr='letter-spacing="1.25"')
    # Personal repositories, excluding forks and this profile.
    lang=DATA['languages']
    main=max(lang,key=lang.get)
    text(381,15,f'{main}  {lang[main]/sum(lang.values()):.0%}  /  ORIGINAL REPOS',7.4,'#b2d8ff','end')
    for i,(name,c,deep) in enumerate([('C#','#d590ff','#7324bb'),('Unity','#72e9ff','#1c6fc6'),('.NET','#9e9aff','#5535c1'),('BepInEx','#ffd06a','#ba5918'),('Git','#ff888f','#cf3a49')]):
        group(48+76*i,52)
        shape('M-23 0l8 -4h30l8 4v2l-8 4h-30l-8 -4Z',deep)
        shape('M-23 0l8 -4h30l8 4-8 4h-30Z',c)
        shape('M-20 0l6 -3h28l6 3-6 3h-28Z','#191338')
        add(f'<ellipse cy="-4" rx="15" ry="5" fill="{c}" opacity=".32" class="pulse"/>')
        text(0,19,name,9.3,anchor='middle',attr='stroke="#140d3b" stroke-width="2" paint-order="stroke"')
        add(f'<g class="float" style="animation-delay:-{i*1.3:.1f}s">')
        group(0,-16)
        add(f'<circle r="15" fill="{c}" opacity=".10" class="pulse"/>')
        if i==0:
            shape('M0 -13L12 -6V7L0 14-12 7V-6Z',deep)
            shape('M0 -13L12 -6L0 1-12 7V-6Z',c)
            shape('M0 -8L7 -4V4L0 8-7 4V-4Z','#57208e')
            text(.5,4,'C#',12.5,'#fff','middle')
        if i==1:
            for n in range(3):
                add(f'<g transform="rotate({120*n})">')
                shape('M.6 -13.5L11.4 -7.2L7.8 -5.1L3.5 -7.5V-2L8.3 .8V-4L11.9 -6.1V6.2L.6 -.35Z',['#fbfdff','#42aff1','#87e7ff'][n])
                add('</g>')
        if i==2:
            add(f'<rect x="-12" y="-12" width="24" height="24" fill="{deep}" rx="4"/>')
            shape('M-11 -8h2v-2H8v-1H-9v1h-2Z',c)
            text(-.5,3.3,'.NET',8.6,'#fff','middle',attr='class="ui"')
        if i==3:
            shape('M-6 -12h4v5h4v-5h4v5h3v6H7v4H3v3H1v5h-4V6H-5V3H-8v-5H-9V-7h3Z',deep)
            shape('M-6 -12h3v5h5v-5h3v5h3v4H-9V-7h3ZM-7 -2H6V1H3V3h-7V1H-7Z',c)
            shape('M-6 -7H6v1H-6Z','#fff')
        if i==4:
            shape('M0 -13l13 13-13 13-13 -13Z','#fa5860')
            add('<path d="M-6 -8L5 3M-2 -4V6" fill="none" stroke="white" stroke-width="2"/>')
            for cx,cy in [(-2,-4),(-2,6),(5,3)]:
                add(f'<circle cx="{cx}" cy="{cy}" r="2.25" fill="#fff"/>')
        add(f'<use href="#spark" x="16" y="-7" fill="{c}" class="pulse" style="animation-delay:-{i*.9}s"/>')
        add('</g></g></g>')
    save('stack')

def city():
    days=sorted(DATA['days'].items())
    assert len(days)==365 and days[-1][0]==DATA['as_of']
    peak=max(n for _,n in days)
    total=sum(n for _,n in days)
    start(166,'Contribution City','#070825','#7c2aa8','#02beef',f'{total} contributions over 365 days. Each raised tower represents an active day, through {days[-1][0]}.')
    add('''<defs>
<radialGradient id="light"><stop stop-color="#ff47b7" stop-opacity=".9"/><stop offset="1" stop-color="#f6369c" stop-opacity="0"/></radialGradient>
<linearGradient id="moon" x2="0" y2="1"><stop stop-color="#fefff3"/><stop offset=".5" stop-color="#acfdff"/><stop offset="1" stop-color="#7c7af8"/></linearGradient>
<linearGradient id="fade" x2="0" y2="1"><stop stop-color="#0a0727" stop-opacity="0"/><stop offset="1" stop-color="#0a0727"/></linearGradient>
<style>
.traffic{animation:traffic 8s linear infinite}
@keyframes traffic{from{transform:translate(-50px,0)}to{transform:translate(420px,0)}}
.race{animation:race 27s linear -12s infinite}
@keyframes race{0%{transform:translateX(220px)}100%{transform:translateX(-300px)}}
.sparkle{animation:glint .95s ease-in-out infinite alternate}
</style></defs>''')
    glow(270,67,152,68,.82)
    add('<ellipse cx="108" cy="79" rx="148" ry="62" fill="url(#light)"/>')
    sky(53,169)
    glow(329,31,58,45,.62)
    group(332,33)
    add('''<circle r="22" fill="url(#moon)"/>
<path d="M-16 -10h6v3h5v3h-9v-3h-2ZM9 6h6v3h-4v4H5V9h4ZM2 -19h6v3h4v2H2Z" fill="#7787e5" opacity=".35"/>
<g transform="rotate(-18)"><path d="M-21 -6C-61 -4 -60 9 0 9S59 -4 21 -6" stroke="#f2e8ff" fill="none" stroke-width="1.3"/><path d="M-22 -4C-76 3 -32 12 0 12S78 2 22 -4" stroke="#84cfff" fill="none" stroke-width=".55"/></g>''')
    add('</g>')
    for i in range(2):
        pixels=defaultdict(list)
        x=-3
        while x<404:
            w=rand(4,13)
            h=rand(8,27)+round(sin(x*.15)*4)
            if x<175:h-=5
            if i==0:h+=6
            if x in range(181,201) or x in range(370,382):h+=14
            base=72+i*5
            y=base-h
            c=('#392976' if x>184 else '#522678') if not i else '#171646'
            side='#28194e' if i==0 else '#0d1136'
            edge=('#a678ec' if x<181 else '#52b3ee') if i==0 else '#653b9b'
            pixels[c].append(box(x,y,w,h))
            pixels[side].append(box(x,y,max(1,w//4),h))
            pixels[edge].append(box(x+1,y,w-1))
            if rand(0,3)==0:
                pixels[c].append(box(x+2,y-6,1,6))
                pixels['#ff9174'].append(box(x+2,y-7,1))
            if rand(0,5)==0:
                pixels['#f651a1' if x<186 else '#38c4e7'].append(box(x+w-1,y+2,1,max(2,h//2)))
            for wy in range(y+2,base,3):
                if rand(0,1):
                    pixels[rng.choice(['#8061cc','#489dcc','#f673cc' if x<195 else '#81e6ff'])].append(box(x+w//4+1,wy,max(1,rand(1,w-2)-w//4)))
            x+=w+rand(0,2)
        batch(pixels)
    for k,y in enumerate([58,66,48]):
        group(0,y)
        shape('M0 0h17v1H0Z','#ffdc98' if k==0 else '#9cf8ff',f'class="traffic" style="animation-delay:-{k*2.74+.5}s"')
        add('</g>')
    add('<rect y="71" width="400" height="95" fill="#090e2b"/><rect y="53" width="400" height="28" fill="url(#fade)"/>')
    add('<rect x="0" y="0" width="190" height="48" fill="url(#shade)" opacity=".55"/>')
    text(17,20,'CONTRIBUTION CITY',11,'#f7f1ff',attr='letter-spacing=".6" stroke="#0a0c2a" stroke-width="1.4" paint-order="stroke"')
    text(17,33,f'{total:,} contributions  /  365 days',7.6,'#73f8f6',attr='stroke="#090923" stroke-width="1" paint-order="stroke"')

    # Every tile is a day. Map the oldest Sunday to the first column.
    offset=(date.fromisoformat(days[0][0]).weekday()+1)%7
    cols=(len(days)+offset+6)//7
    step=348/cols
    def pos(slot):
        week,dow=divmod(slot,7)
        return 36+week*step-dow*2.4,77+week*.165+dow*4.3
    def tile(s,h,face,left,right):
        x,y=pos(s)
        group(round(x,2),round(y,2))
        w=round(step-.42,2)
        if h:
            shape(f'M-2.2 4l{w} .16v-{h}l-{w} -.16Z',left)
            shape(f'M{w} .16l-2.2 4v-{h}l2.2 -4Z',right)
            for wy in range(2,h-1,3):
                shape(box(-1,3-wy,1.3,.95)+box(1.4,3-wy,1.3,.95),face)
        else:
            shape(f'M-2.2 4l{w} .16v1.6l-{w} -.16Z','#171340')
        shape(f'M0 -{h}l{w} .16-2.2 4-{w} -.16Z',face)
        if h:
            add('<g class="sparkle">')
            glow(2,2-h,8,6,.78)
            if h>=21:
                add(f'<use href="#spark" x="2" y="{-h-3}" fill="#fff6ae"/>')
            add('</g>')
        add('</g>')
    add('<path d="M18 108L366 117L385 86L385 89L367 120L18 111Z" fill="#57349a"/>')
    add('<path d="M18 109L366 118L384 87" stroke="#cb69e9" fill="none" stroke-width=".56"/>')
    months=[]
    for i,(dt,n) in enumerate(days):
        x,y=pos(i+offset)
        if dt.endswith('-01') and i>5 and i<360:
            months.append((36+(i+offset)/7*step-2,date.fromisoformat(dt).strftime('%b')))
        tile(i+offset,0,(['#403172','#3e3277','#3b357a','#363777','#303877','#2d3972','#263e79'][(i+offset)%7]),'','')
    colors=[('#8dfff6','#078da6','#044f84'),('#ffe37c','#d3783b','#8b405d'),('#fff2fc','#e94d9b','#972092')]
    active=[]
    for i,(dt,n) in enumerate(days):
        if n:
            r=log1p(n)/log1p(peak)
            active.append(((i+offset)%7,(i+offset)//7,i+offset,round(6+29*r),colors[2 if r>.86 else 1 if r>.57 else 0]))
    for _,_,slot,h,colorset in sorted(active):
        tile(slot,h,*colorset)
    for x,month in months:
        text(round(x-10,1),round(114+x*.024,1),month,5.9,'#acb0e8','middle')
    # A side-scrolling road and two players with alternating feet.
    add('<rect y="153" width="400" height="14" fill="#241349"/>')
    shape(box(0,153,400),'#e56ddd')
    shape(box(0,155,400),'#973ba6')
    for x in range(0,400,19):
        shape(box(x,159,14),'#6552b9')
    for x in range(6,393,23):
        h=rand(4,14)
        shape(box(x,151-h,1,h+2)+box(x-2,151-h,5),'#3d2979')
        shape(box(x-1,151-h,3),'#ff9493','class="pulse"')
    add('<g class="race">')
    for x,who in [(206,'yellow'),(239,'white')]:
        group(x,153,.77)
        add(sprite(who,running=True))
        add('</g>')
    add('</g>')
    group(303,134)
    shape('M0 0H76L84 9 76 18H0L-3 15V3Z','#7affeb')
    shape('M1 1H75L82 9 75 17H1L-2 14V4Z','#142750')
    text(7,12,'ALL REPOS',8.5,'#8dfff9',attr='letter-spacing=".4"')
    shape('M61 8h8l-3-3h3l4 4-4 4h-3l3-3h-8Z','#fff')
    add('</g>')
    save('city')

if __name__=='__main__':
    project(0)
    project(1)
    stack()
    city()


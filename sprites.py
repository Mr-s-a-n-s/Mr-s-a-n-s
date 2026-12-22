"""Two original pixel players. Each function returns inline SVG, feet at (0, 0)."""
from collections import defaultdict

COLORS = {
    # Shared contours, sunny cheeks, webbed feet and beaks
    "k":"#150f31", "q":"#392039", "w":"#ffffff", "c":"#ff97a4",
    "y":"#ffdc47", "l":"#fff588", "z":"#ffb022", "u":"#eb7720",
    "r":"#fc5527", "o":"#ff932a", "b":"#a83723", "h":"#ffe058",
    # Cool hair, white feathers, gunmetal and fabric
    "f":"#fffefe", "v":"#e0e8ff", "t":"#a8bae5", "i":"#788ebf",
    "s":"#506083", "d":"#313853", "n":"#26223e", "a":"#828e9c",
    "j":"#ced5d5", "e":"#ffe8b5", "g":"#739c5a", "G":"#c1ed84",
    "m":"#376352", "M":"#224949", "p":"#d9679e", "A":"#69f6fc",
    "B":"#673522","X":"#bc4d21","O":"#f8751f","Y":"#ffb34b",
    "Z":"#833924",
}

def _paint(pixels, x, y, rows):
    for dy, line in enumerate(rows.strip().splitlines()):
        for dx, key in enumerate(line.strip()):
            if key != ".":
                pixels[x+dx, y+dy] = key

def _white():
    p = {}
    # White feather coat, round shoulders, straps and bib.
    _paint(p, 4, 4, """
        ...vvvvvvvvvvvvvttt
        ...wwwwwwwwwwwwvvtt
        ...wwwwwwwwwwwwvvtt
        ...wwwwwwwwwwwwvvtt
        ...wwwwwwwwwwwwvvtt
        ...wwwwwwwwwwwwvvtt
        ...wwwwwwwwwwwwvvtt
        ...wwwwwwwwwwwwvvtt
        ...wwwwwwwwwwwwvvtt
        ...wwwwwwwwwwwwvvtt
        ...wwwwwwwwwwwwvvtt
        ...wwwwwwwwwwwwvvtt
        ...wwwwwwwwwwwwvvtt
        ...wwwwwwwwwwwwvvtt
        ..wwdwwwwwwwwwwdvtit
        ..wwndwwwwwwwwdnvtivt
        .wwtvndwwwwwwdnvvtivt
        .wvvvknnnnnnnnkvtviiv
        wwvtvkwddddddwkvtvitt
        .wttvdsddddddsktttivt
        ..ttvdsddddddsktttiit
        ...tvdsdsssssdktttii
        ...tvdsdddddddktttii
        ...ttkdddddddnkttti
        ....itnnnnnnnkttti
        .....ttttttttttti
    """)
    # Center-parted silver fringe
    _paint(p, 5, 1, """
        .......tttt.tti...
        ....tvvwwvvttvttti.
        ..tvwwwwvtivwwvvtii
        .vwwwvvttidtvwwvvts
        vwwvttttids.vtwwviti
        vwvtttisd...ivtttts
        vvtissd.......siitti
        vtis...........dsss
        tt.................
    """)
    # Face
    _paint(p, 7, 11, """
        ..kkk....kkk...
        ..kwk....kwk...
        ..kkk....kkk...
        .cc........cc..
        ........k......
        .....kkk.......
    """)
    # Football
    _paint(p, 1, 21, """
        ...kkk...
        .kkwwwkk.
        .kkwwwkk.
        kwwkkkwwk
        kwvkkkvwk
        kvvvvvvvk
        .kkvvvkk.
        .kktvtkk.
        ...kkk...
    """)
    # Basketball with curved seams
    _paint(p, 19, 14, """
        ....kkkkk....
        ..kkYYBYOkk..
        .kBllYBYOOBk.
        .kYBYYBOOBOk.
        kYYOBOBOBOOOk
        kYOOBOBOBOOOk
        kBBBBBBBBBBBk
        kOOBOOBOXBOXk
        kOOBOOBOOBOXk
        .kBOOOBOOOBk.
        .kOOXXBXXXZk.
        ..kkXZBZZkk..
        ....kkkkk....
        ..ivvvvtk....
    """)
    return p

def _yellow():
    p = {}
    # Tactical duck and pack
    _paint(p, 5, 9, """
        ...yyyyyyyyyyyyyzz.
        ..yyyyyyyyyyyyyyzzz
        ..yyyyyyyyyyyyyyzzz
        ..yyyyyyyyyyyyyyzzz
        ..yyyyyyyyyyyyyyzzz
        ...yyyyyyyyyyyyzzzz
        ...yyyyyyyyyyyzzzzu
        ....zzzyyyyyzzzzzu
        .....uuuzzzzzzzuu...
        ....ggggggggggggg....
        ...GGggggggggggmmgggm
        ..aaajjjjjjjjgmmmammm
        .aajdddddddddmmiiddd
        .yjdajjjjjjjjasdyyyz
        lyjdajjjjjjjjaadyyyz
        yyjdjdddadddiddyyzzzz
        zzdjsssdasssdsyyyyyzu
        .udnsssdasdddsyyyyzzu
        ..zdnnnddnndddzzzzzzu
        ...zzzzyyyyyyyzzuzzu
        ....uuzzzzzzzzzzuuu
    """)
    # Face, orange bill
    _paint(p, 6, 11, """
        ...kkk....kkk...
        ...kwk....kwk...
        ...kkk....kkk...
        ..ooooo.....cc..
        .ohhhhho........
        koooooooook.....
        .kbbbbbbbk......
        ..rrrrrrr.......
        ....bbbb........
    """)
    # Tactical helmet, hard rim and ear guard
    _paint(p, 4, 3, """
        .......ssssssss....
        .....ajjjaassddnn..
        ....ajjasssdddddnn..
        ...ajaasssdddddddn..
        ..saassssddddddddnn.
        .jjjjjaaaaassssdsnnn.
        .asssssssssssssdkdddn
        .ddddddddddddddkkdsdn
        .dkk.........kk.kdsdn
        ................kddnk
        ................knnk.
    """)
    # A little crest
    _paint(p, 12, 0, """
        .......rrr
        ..r..roor.
        .rorroor..
        .roloor...
        .rooor....
        ..rrr.....
    """)
    # Pixel carbine, handguard, forewing and stock
    _paint(p, 0, 13, """
        .kk.kk....................
        kaskdk....................
        .kasskk...................
        ..kddssk..................
        ...kkdsskk................
        .....kkXXBkk..............
        ......kBXXXBk.kk..........
        .......kkBXXkkaakk........
        ......lykksjaasssdkk......
        .....lyyyzkkssdsdddnkk....
        .....yyyyzk.kdsadssddkkk..
        ......zzuk.kkssddkdddBBkk.
        ..........kdssdkkkkdyXBXXk
        .........kdssdkkBkkkzXBXXk
        ........kddsdk.kXk..kkBXXk
        .........kkk...kXk....kkBk
        ...............kkk......kk
    """)
    _paint(p, 17, 21, """
        ....kklyzz
        ...klyyyyz
        ..klyyyyyz
        .klyyyyyzu
        kyyyyyzzuk
        kzzzzzuuk
        .kuuuukk
        ..kkkk
    """)
    return p

def _encode(p):
    groups = defaultdict(list)
    for y in range(34):
        x = 0
        while x < 32:
            color = p.get((x,y))
            end = x+1
            while end < 32 and p.get((end,y)) == color:
                end += 1
            if color:
                groups[color].append(f'M{x} {y}h{end-x}v1H{x}Z')
            x = end
    return ''.join(f'<path fill="{COLORS[color]}" d="{"".join(ds)}"/>' for color,ds in groups.items())

def _outline(p):
    ring = {(x+dx,y+dy):"k" for x,y in p for dx,dy in [(1,0),(-1,0),(0,-1),(0,1)]}
    ring.update(p)
    return ring

def _blink(who):
    eyes = {}
    if who=='white':
        _paint(eyes, 9, 11, """
            www....www
            kkk....kkk
            www....www
        """)
    else:
        _paint(eyes, 9, 11, """
            yyy....yyy
            kkk....kkk
            yyy....yyy
        """)
    return _encode(eyes)

def _feet(walk=0):
    p = {}
    if walk==1:
        _paint(p, 3, 29, """
            ...................oorr
            oo...o..........ooorr..
            .ooooo..........rrr....
            ..rrru.................
        """)
    elif walk==2:
        _paint(p, 8, 29, """
            ...........o...
            ........oooorr.
            ...oo....rrru..
            .orrrr.........
        """)
    else:
        _paint(p, 6, 30, """
            ...oz......oz..
            .ooooo....oooo.
            rrrruu...rrruuu
        """)
    return _encode(_outline(p))

def sprite(who, running=False):
    """Draw Mr.sans ('white') or InitLoader ('yellow') in a 32 × 34 pixel box."""
    if who not in ('white', 'yellow'):
        raise ValueError("Choose 'white' or 'yellow'")
    pixels = _white() if who=='white' else _yellow()
    body = _encode(_outline(pixels))
    steps = _feet()
    motion = 'breathe'
    if running:
        steps = f'<g class="ms-duck-a">{_feet(1)}</g><g class="ms-duck-b">{_feet(2)}</g>'
        motion = 'run'
    pause = '-.7s' if who=='white' else '0s'
    return f'''<g shape-rendering="crispEdges">
    <style>
    .ms-duck-breathe{{animation:msDuckBreathe 3.2s steps(1,end) infinite}}
    .ms-duck-run{{animation:msDuckRun .24s steps(1,end) infinite}}
    .ms-duck-a{{animation:msDuckStride .48s steps(1,end) infinite}}
    .ms-duck-b{{animation:msDuckStride .48s steps(1,end) -.24s infinite;opacity:0}}
    .ms-duck-blink{{animation:msDuckBlink 4.1s steps(1,end) infinite;opacity:0}}
    @keyframes msDuckBlink{{0%,80%,100%{{opacity:0}}76%{{opacity:1}}}}
    @keyframes msDuckBreathe{{0%,62%,100%{{transform:scaleY(1)}}48%{{transform:scaleY(.966)}}}}
    @keyframes msDuckRun{{0%,100%{{transform:scaleY(1)}}50%{{transform:scaleY(.96)}}}}
    @keyframes msDuckStride{{0%,100%{{opacity:1}}50%{{opacity:0}}}}
    @media(prefers-reduced-motion:reduce){{.ms-duck-breathe,.ms-duck-run,.ms-duck-a,.ms-duck-b,.ms-duck-blink{{animation:none!important}}}}
    </style>
    <g transform="translate(-16 -34)">{steps}</g>
    <g class="ms-duck-{motion}" style="animation-delay:{pause}"><g transform="translate(-16 -34)">{body}<g class="ms-duck-blink" style="animation-delay:{pause}">{_blink(who)}</g></g></g></g>'''

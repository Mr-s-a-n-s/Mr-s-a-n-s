"""32 x 34 pixel treasures for the two project panels."""
from collections import defaultdict

PAL = dict(zip("ksbogylwqtdmahjpvcfrezuUMAVREZH",
   """150f31 4a2647 a3543f e6812c ffb63d ffdf68 fff3a0 ffffff
   131e2f 213c43 285347 4a7750 7da954 b8dc74 e2f693 396873 1e7a8f 15d9e3 9afff9 ef4d51 a62240 ff9f8b
   432276 6930ab a249e9 de75f2 301849 ef2542 9e2258 ff5b1c ff8a17""".split()))


def _paint(x,y,glyph):
    board = {(x+dx,y+dy):val for dy,row in enumerate(glyph.strip().splitlines())
             for dx,val in enumerate(row.strip()) if val != '.'}
    pixels = {(i+a,j+b):'k' for i,j in board for a,b in ((1,0),(-1,0),(0,-1),(0,1))}
    pixels.update(board)
    paths = defaultdict(list)
    for row in range(34):
        start=0
        while start<32:
            key = pixels.get((start,row))
            end=start+1
            while end<32 and pixels.get((end,row))==key:
                end+=1
            if key:
                paths[key].append(f'M{start} {row}h{end-start}v1H{start}Z')
            start=end
    return ''.join(f'<path fill="#{PAL[k]}" d="{"".join(v)}"/>' for k,v in paths.items())


def _glint(x,y,shade):
    return f'<path fill="{shade}" d="M{x} {y-2}h1v2h2v1h-2v2h-1v-2h-2v-1h2Z"/>'


def _loot():
    lid=_paint(2,6,"""
        ..jjjjjjjjjjjjjjjjjjjjjjhh
        .jhaaaaaaaaaaaaaaaaaaaaaaam
        .haammmmmmmmmmmmmmmmmmmmaad
        .hamttttttttttttttttttttmad
        .hamtpppppppppppppppppptmad
        .hamtpvvvvvvvvvvvvvvvvptmad
        .hamtpvccccccccccccccvptmad
        .hamtpvcffffffffffffcvptmad
        .hamtpvcffffffffffffcvptmad
        .hamtpvcffffffffffffcvptmad
        .hamtpvcffffffffffffcvptmad
        .hamtpvcffffffffffffcvptmad
    """)
    treasure=_paint(13,10,"""
        ....yy..g....
        ...ylyg.gyg..
        ...lyyg.glyo.
        ..ycgcggggyo.
        ..cyygcggoggo
        .fycgoyyoggyo
        cffccogoogoo.
    """)+_paint(6,11,"""
        .zzzzzzzz..
        zrrrrrrrree
        zrrrwwrrree
        zrrwwwwrree
        zrrrwwrrree
        rrrrrrrrree
        eeeeeeeeeee
    """)
    cover=_paint(1,17,"""
        ..jjfffffffwwwwwwwwwwfffffhh..
        .jhfcccccccccccccccccccccccca.
        jhfwwwwwwwwwwwwwwwwwwwwwwwwfha
        jhhaaaaaaaaaaaaaaaaaaaaaaaahad
        hhmmyyyymmmmmmmmmmmmmmyyyymmmd
        aaaalyygaaaaaaaaaaaaaalyygammd
        ttttgooottttqyyyytqtttgoootttt
        hhmmgyyymaaaqlyygqammaagyyymmd
        hammygygmmmdqgkkgqdmmmmygygmmd
        hammggggmmmdqgoogqdmmmmggggmmd
        hammoooommmddqqqqddmmmmoooommd
        hammdddmmmmmmmmmmmmmmmdddmmmmd
        aaamaddaaaaaaaaaaaaaaaaaddaaad
        mmmmmmdmmmmmmmmmmmmmmmmdmmmmmd
        .tttttttttttttttttttttttttttt.
        ..dddddd..............dddddd..
    """)
    return (lid + '<g class="ms-item-glow"><path fill="#36ecfc" d="M16 1h1v4h-1zM11 3h1v2h-1zM22 2h1v2h-1z"/>'
            + '<path fill="#35fcff" opacity=".45" d="M5 11h21v7H5zM7 10h17v1H7zM9 9h13v1H9z"/></g>'
            + treasure + cover
            + '<g class="ms-item-glow"><path fill="#95ffff" d="M4 18h24v1H4Z"/>'
            + _glint(6, 6, '#ddfffe') + _glint(24, 16, '#fff9bc') + '</g>'
            + '<g class="ms-item-flash">' + _glint(28, 4, '#59fbff')
            + _glint(8, 22, '#fffbd7') + '</g>')


def _core():
    altar=_paint(2,22,"""
        ....yl................yl....
        ...ygollllyyyyyyyyllllygo...
        ..yogobssboooooooobssbogo...
        ..gooMbuUUAwwwwwwAUUbboog...
        ..sogMMMMMuuuuuuuuMMMMMMos..
        ..ubllggggggooooggggggllbu..
        .UMUbbooobssbyybssbooobbUMU.
        .UuuUUsMMuVVgwwgVVuMMsUUuuU.
        lyggooUUuuuVgyygVuuuUUooggyg
        oggoobMMUUuuubbuuuUUMMbooggo
        sbbssVVVVVVVVVVVVVVVVVVssbbs
    """)
    gem=_paint(6,1,"""
        ...........Z........
        ..........HZ........
        .........yZZ........
        ........HyRZZ.......
        .......HZRRZZH......
        ......HZRRRZZ......R
        .Z....ZRRRHZZ....ZR.
        .HZ..ZRRRHylZH..ZR..
        .yZHRRRHHyyyZH.ZZR..
        .HZZRRHHyyyyHZyyZ...
        HZZRRHHyyllyyHHZR...
        HZZRZHllwwwwlyyZZR..
        .ZRZHHHylwwlyyHZRR..
        .RZRZHHyywyyHZZRR...
        ..RRRZHHyyyHZZRRE...
        ...ERRZHHyHZZRRE....
        .....ERRZHZRRE......
        .......ERRRE........
        .........E..........
    """)
    return (altar + '<g class="ms-item-float">' + gem
            + '<g class="ms-item-glow">' + _glint(15, 12, '#fff') + '</g></g>'
            + '<g class="ms-item-glow">' + _glint(5, 6, '#ffce63') + _glint(24, 25, '#fff5b9')
            + '<path d="M4 18h1v2H4zM22 4h2v1h-2zM10 2h1v2h-1z" fill="#ff6142"/></g>'
            + '<g class="ms-item-flash">' + _glint(27, 16, '#ffb53c') + _glint(8, 25, '#fff7af')
            + '<path fill="#ffb760" d="M7 2h1v1H7zM21 18h1v2h-1zM28 8h1v2h-1z"/></g>')


def item(kind):
    """Generate an SVG fragment for a 'loot' chest or a burning 'core'."""
    art = {'loot': _loot, 'core': _core}[kind]()
    return '''<g transform="translate(-16 -34)" shape-rendering="crispEdges">
    <style>
    .ms-item-glow{animation:msItemGlint 1.7s steps(4,end) infinite alternate}
    .ms-item-flash{animation:msItemGlint 1.7s steps(4,end) -.9s infinite alternate-reverse}
    .ms-item-float{animation:msItemHover 1.25s steps(2,end) infinite alternate}
    @keyframes msItemGlint{from{opacity:.28}to{opacity:1}}
    @keyframes msItemHover{from{transform:translateY(0)}to{transform:translateY(2px)}}
    @media(prefers-reduced-motion:reduce){.ms-item-glow,.ms-item-flash,.ms-item-float{animation:none!important}}
    </style>''' + art + '</g>'


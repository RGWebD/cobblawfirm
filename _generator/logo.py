import math, io
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen
import cairosvg, os
F='fonts/'
def inst(fn,w):
    f=TTFont(F+fn); return instantiateVariableFont(f,{'wght':w})
UP=inst('CormorantGaramond%5Bwght%5D.ttf',600)
UPB=inst('CormorantGaramond%5Bwght%5D.ttf',700)
IT=inst('CormorantGaramond-Italic%5Bwght%5D.ttf',600)
def glyph(font,ch):
    gs=font.getGlyphSet(); cmap=font.getBestCmap(); n=cmap[ord(ch)]
    return gs,n,gs[n].width
def text_path(font,s,x,y,size,track=0):
    """horizontal text, baseline at y, returns d and width"""
    upm=font['head'].unitsPerEm; sc=size/upm; ds=[]; cx=x
    for ch in s:
        gs,n,w=glyph(font,ch)
        pen=SVGPathPen(gs); tp=TransformPen(pen,(sc,0,0,-sc,cx,y)); gs[n].draw(tp); ds.append(pen.getCommands())
        cx+=w*sc+track
    return ' '.join(ds), cx-x-track
def width(font,s,size,track=0):
    upm=font['head'].unitsPerEm; return sum(glyph(font,c)[2] for c in s)*size/upm+track*(len(s)-1)
def ring_text(font,s,cx,cy,r,size,center_deg,track=0,bottom=False):
    upm=font['head'].unitsPerEm; sc=size/upm
    total=width(font,s,size,track); ang_total=total/r
    ds=[]
    # top: text runs clockwise, start angle
    a=math.radians(center_deg)-(ang_total/2 if not bottom else -ang_total/2)
    for ch in s:
        gs,n,w=glyph(font,ch); gw=w*sc
        if not bottom:
            mid=a+ (gw/2)/r
            px=cx+r*math.sin(mid); py=cy-r*math.cos(mid); rot=mid
            # glyph local: centre at x=-gw/2, baseline at 0; rotate by rot
            c,s_=math.cos(rot),math.sin(rot)
            # transform: [c -s; s c] * [sc*X - gw/2 ; -sc*Y]
            m=(c*sc, s_*sc, s_*sc, -c*sc, px - c*gw/2, py - s_*gw/2)
            m=(c*sc, s_*sc, -(-s_)*sc*0+ s_*sc, -c*sc, 0,0)
            # explicit
            a11,a12,a21,a22=c,-s_,s_,c
            m=(a11*sc, a21*sc, -a12*sc, -a22*sc, px+a11*(-gw/2), py+a21*(-gw/2))
            a+=gw/r+track/r
        else:
            mid=a-(gw/2)/r
            px=cx+r*math.sin(mid); py=cy-r*math.cos(mid); rot=mid-math.pi
            c,s_=math.cos(rot),math.sin(rot); a11,a12,a21,a22=c,-s_,s_,c
            m=(a11*sc, a21*sc, -a12*sc, -a22*sc, px+a11*(-gw/2), py+a21*(-gw/2))
            a-=gw/r+track/r
        pen=SVGPathPen(gs); tp=TransformPen(pen,m); gs[n].draw(tp); ds.append(pen.getCommands())
    return ' '.join(ds)
def bounds(font,ch,size):
    gs,n,w=glyph(font,ch); bp=BoundsPen(gs); gs[n].draw(bp); upm=font['head'].unitsPerEm
    return [v*size/upm for v in bp.bounds], w*size/upm

def seal(color='#1b2532',bg=None,full=True):
    S=512;cx=cy=256
    parts=[]
    if bg: parts.append(f'<circle cx="256" cy="256" r="254" fill="{bg}"/>')
    # scalloped outer edge (notary crimp)
    pts=[]
    N=72
    for i in range(N*2):
        ang=math.pi*2*i/(N*2); rr=250 if i%2==0 else 241
        pts.append(f'{cx+rr*math.sin(ang):.1f},{cy-rr*math.cos(ang):.1f}')
    parts.append(f'<polygon points="{" ".join(pts)}" fill="none" stroke="{color}" stroke-width="5" stroke-linejoin="round"/>')
    parts.append(f'<circle cx="256" cy="256" r="226" fill="none" stroke="{color}" stroke-width="6"/>')
    parts.append(f'<circle cx="256" cy="256" r="160" fill="none" stroke="{color}" stroke-width="3"/>')
    parts.append(f'<circle cx="256" cy="256" r="151" fill="none" stroke="{color}" stroke-width="1.6"/>')
    if full:
        d=ring_text(UPB,'THE COBB LAW FIRM, P.A.',cx,cy,178,36,0,track=3.2)
        parts.append(f'<path d="{d}" fill="{color}"/>')
        d=ring_text(UPB,'ORANGE PARK · FLORIDA',cx,cy,207,34,180,track=3.0,bottom=True)
        parts.append(f'<path d="{d}" fill="{color}"/>')
        for ang in (-105,105):
            a=math.radians(ang); x=cx+192*math.sin(a); y=cy-192*math.cos(a)
            parts.append(f'<path d="M{x:.1f} {y-7:.1f} L{x+7:.1f} {y:.1f} L{x:.1f} {y+7:.1f} L{x-7:.1f} {y:.1f}Z" fill="{color}"/>')
    # monogram C italic
    (x0,y0,x1,y1),w=bounds(IT,'C',250)
    gx=cx-(x0+x1)/2; gy=cy+(y0+y1)/2 - 6
    d,_=text_path(IT,'C',gx,gy,250)
    parts.append(f'<path d="{d}" fill="{color}"/>')
    # small 1984 under
    yy=cy+118
    if full:
        d,w2=text_path(UPB,'1984',0,0,30,2.5); d,_=text_path(UPB,'1984',cx-w2/2,yy,30,2.5)
        parts.append(f'<path d="{d}" fill="{color}"/>')
        parts.append(f'<path d="M{cx-74} {yy-10} h40 M{cx+34} {yy-10} h40" stroke="{color}" stroke-width="2"/>')
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512">{"".join(parts)}</svg>'

def wordmark(color='#1b2532',accent='#7a2e27'):
    d1,w1=text_path(UP,'The Cobb',0,0,92)
    d2,w2=text_path(UPB,'LAW FIRM, P.A.',0,0,26,7)
    W=max(w1,w2)+8
    d1,_=text_path(UP,'The Cobb',(W-w1)/2,80,92)
    d2,_=text_path(UPB,'LAW FIRM, P.A.',(W-w2)/2,128,26,7)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W:.0f} 136"><path d="{d1}" fill="{color}"/><path d="M{W/2-150:.0f} 98 H{W/2+150:.0f}" stroke="{accent}" stroke-width="2"/><path d="{d2}" fill="{color}"/></svg>'

if __name__=='__main__':
    os.makedirs('assets/brand',exist_ok=True)
    for name,svg in {'seal-ink':seal('#1b2532'),'seal-paper':seal('#f4eee2'),'seal-wax':seal('#f3e2c6',bg='#7a2e27'),'seal-brass':seal('#94753c'),
                     'mono-ink':seal('#1b2532',full=False),'wordmark-ink':wordmark(),'wordmark-paper':wordmark('#f4eee2','#c9a45f')}.items():
        open(f'assets/brand/{name}.svg','w').write(svg)
    fav=seal('#f4eee2',bg='#1b2532',full=False)
    open('assets/brand/favicon.svg','w').write(fav)
    for s in (16,32,180,512):
        cairosvg.svg2png(bytestring=fav.encode(),write_to=f'assets/brand/favicon-{s}.png',output_width=s,output_height=s)
    from PIL import Image
    Image.open('assets/brand/favicon-32.png').save('assets/brand/favicon.ico',sizes=[(16,16),(32,32)])
    cairosvg.svg2png(bytestring=seal('#f3e2c6',bg='#7a2e27').encode(),write_to='/workspace/cobblawfirm-work/logo_preview_a.png',output_width=600)
    cairosvg.svg2png(bytestring=wordmark().encode(),write_to='/workspace/cobblawfirm-work/word_preview_a.png',output_width=700,background_color='#f4eee2')
    print('ok')

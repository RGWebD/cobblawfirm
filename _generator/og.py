import cairosvg,re
from logo import seal, text_path, UP, UPB
s=seal('#f3e2c6',bg='#7a2e27'); inner=re.sub(r'^<svg[^>]*>|</svg>$','',s)
d1,w1=text_path(UP,'The Cobb Law Firm, P.A.',0,0,78)
d1,_=text_path(UP,'The Cobb Law Firm, P.A.',470,270,78)
d2,_=text_path(UPB,'PROBATE · WILLS & TRUSTS · ESTATE PLANNING',474,340,24,3)
d3,_=text_path(UPB,'431 STOWE AVE · ORANGE PARK, FLORIDA · (904) 269-5800',474,392,20,2.4)
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="630" viewBox="0 0 1200 630"><rect width="1200" height="630" fill="#f4eee2"/>
<g stroke="#a9bccd" stroke-width="1" opacity=".55">{''.join(f'<line x1="0" x2="1200" y1="{y}" y2="{y}"/>' for y in range(60,630,36))}</g><line x1="420" x2="420" y1="0" y2="630" stroke="#c9786d" stroke-width="2" opacity=".6"/>
<g transform="translate(70,155) scale(0.62)">{inner}</g><path d="{d1}" fill="#1b2532"/><path d="M474 300 H1120" stroke="#7a2e27" stroke-width="2"/><path d="{d2}" fill="#1b2532"/><path d="{d3}" fill="#5a6470"/></svg>'''
cairosvg.svg2png(bytestring=svg.encode(),write_to='assets/og.png'); print('og')

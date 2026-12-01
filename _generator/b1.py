import json, html as H
from data import *
E=H.escape
def ic(name):
    P={
    'probate':'<path d="M14 6h22l8 8v28H14z"/><path d="M36 6v8h8"/><path d="M20 22h16M20 28h16M20 34h10"/><circle cx="38" cy="38" r="6"/><path d="M35 43l-2 6 5-2 5 2-2-6"/>',
    'wills':'<path d="M12 10h24v32H12z"/><path d="M36 14c4 0 6 2 6 6v22H16"/><path d="M17 18h14M17 24h14M17 30h9"/><path d="M18 37c3-3 5 2 8-1s4 1 6-1"/>',
    'planning':'<path d="M8 40V18l16-10 16 10v22"/><path d="M8 40h32"/><path d="M19 40V28h10v12"/><path d="M40 40l4-14 3 1-4 14z"/><path d="M40 40l1 4 2-3"/>',
    'alternatives':'<path d="M10 40V28c0-6 4-10 10-10h18"/><path d="M32 12l6 6-6 6"/><path d="M10 40h4"/><path d="M24 40V30c0-3 2-5 5-5h9"/><path d="M34 21l4 4-4 4"/>',
    'lifetime':'<path d="M10 42l6-2L40 16l-4-4L12 36z"/><path d="M33 15l4 4"/><path d="M10 42c6 2 10-3 16-1s10 2 14-1"/>',
    'guardian':'<path d="M6 24L24 10l18 14"/><path d="M11 21v21h26V21"/><circle cx="20" cy="27" r="3"/><circle cx="29" cy="29" r="2.4"/><path d="M15 40c0-5 2-8 5-8s5 3 5 8M25 40c0-4 2-6 4-6s4 2 4 6"/>',
    'seal':'<circle cx="24" cy="24" r="16"/><circle cx="24" cy="24" r="11"/><path d="M20 20c2-2 7-2 8 1M18 27c3 3 9 3 11 0"/>',
    'pen':'<path d="M30 6l12 12-18 18-10 2 2-10z"/><path d="M14 28l6 6"/><circle cx="27" cy="21" r="2.5"/>',
    'phone':'<path d="M14 6l7 2 2 9-5 3c2 5 6 9 11 11l3-5 9 2 2 7c-2 4-6 6-10 5C20 37 11 28 8 16c-1-4 1-8 6-10z"/>',
    'pin':'<path d="M24 44s14-14 14-24a14 14 0 10-28 0c0 10 14 24 14 24z"/><circle cx="24" cy="20" r="5"/>',
    'arrow':'<path d="M8 24h30M28 14l10 10-10 10"/>',
    'check':'<path d="M10 25l9 9 19-20"/>',
    'doc':'<path d="M14 6h22l8 8v28H14z"/><path d="M36 6v8h8"/><path d="M20 22h16M20 28h16M20 34h10"/>',
    'key':'<circle cx="16" cy="24" r="8"/><path d="M24 24h18M36 24v6M41 24v5"/>',
    'access':'<circle cx="22" cy="9" r="3.5"/><path d="M22 14v14h12l4 10"/><path d="M15 22a11 11 0 1017 13"/>',
    'car':'<path d="M8 32v-8l5-10h22l5 10v8z"/><path d="M8 24h32"/><circle cx="15" cy="33" r="3"/><circle cx="33" cy="33" r="3"/>',
    'cal':'<rect x="8" y="10" width="32" height="30" rx="2"/><path d="M8 18h32M16 6v8M32 6v8M15 26h5M23 26h5M31 26h3M15 32h5M23 32h5"/>',
    }
    return f'<svg class="ic" viewBox="0 0 48 48" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">{P[name]}</svg>'
SEAL=open('assets/brand/seal-ink.svg').read().replace('<svg ','<svg aria-hidden="true" class="seal-svg" ').replace('#1b2532','currentColor')
MONO=open('assets/brand/mono-ink.svg').read().replace('<svg ','<svg aria-hidden="true" class="seal-svg" ').replace('#1b2532','currentColor')
NAV=[('index.html','Home'),('practice-areas.html','Practice Areas'),('our-history.html','Our History'),('visit.html','Visit')]
from areas import PAGES
AREA_LINKS=[(PAGES[a[0]]['slug'],a[1]) for a in AREAS]
def chip(t): return ''  # source chips removed: demos read as the finished site
CHEV='<svg viewBox="0 0 12 12" aria-hidden="true"><path d="M2.5 4.5L6 8l3.5-3.5" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>'
def callbtn(cls='',label=None):
    return f'<a class="btn call {cls}" href="tel:{TEL}">{ic("phone")}<span>{label or "Call "+PHONE}</span></a>'
def dirbtn(cls='ghost'):
    return f'<a class="btn {cls}" href="{DIR}" target="_blank" rel="noopener">{ic("pin")}<span>Directions</span></a>'
def sec_h(kicker,title,lead='',center=False):
    return f'<div class="sh{" c" if center else ""}" data-r><p class="kick">{kicker}</p><h2>{title}</h2>{f"<p class=lead>{lead}</p>" if lead else ""}</div>'
def ldg(val,label,note):
    digs=''.join(f'<span class="dg" aria-hidden="true"><span>0123456789</span></span>' if c.isdigit() else f'<span class="nd" aria-hidden="true">{c}</span>' for c in val)
    return f'<div class="lrow" data-v="{val}"><span class="lab">{E(label)}<small>{E(note)}</small></span><span class="dots" aria-hidden="true"></span><span class="lnum">{digs}<span class="sr">{val} {E(label)}</span></span></div>'
def cta_band(title,sub,kicker='Let’s open your file'):
    return f'''<section class="cta" aria-labelledby="cta-h"><div class="cta-paper" aria-hidden="true"></div><div class="wrap cta-in">
<div class="stamp" aria-hidden="true">{SEAL}</div>
<div class="cta-tx"><p class="kick light">{kicker}</p><h2 id="cta-h">{title}</h2><p>{sub}</p>
<div class="ctas">{callbtn("xl")}{dirbtn("ghost light")}</div><p class="fine">Consultations by appointment only · No text messages, please call</p></div></div></section>'''
def head(title,desc,path,ld,extra=''):
    url=BASE+('' if path=='index.html' else path)
    lds=''.join(f'<script type="application/ld+json">{json.dumps(x,ensure_ascii=False)}</script>' for x in ld)
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(title)}</title><meta name="description" content="{E(desc)}"><link rel="canonical" href="{url}">
<meta property="og:type" content="website"><meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}"><meta property="og:url" content="{url}"><meta property="og:image" content="{BASE}assets/og.png"><meta property="og:site_name" content="{NAME}">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{E(title)}"><meta name="twitter:description" content="{E(desc)}"><meta name="twitter:image" content="{BASE}assets/og.png">
<meta name="theme-color" content="#1b2532"><link rel="icon" href="assets/brand/favicon.svg" type="image/svg+xml"><link rel="icon" href="assets/brand/favicon.ico" sizes="32x32"><link rel="apple-touch-icon" href="assets/brand/favicon-180.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;0,600;0,700;1,500;1,600&family=IBM+Plex+Mono:wght@400;500&family=Source+Serif+4:ital,opsz,wght@0,8..60,400;0,8..60,600;1,8..60,400&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/styles.css">{lds}{extra}</head>'''
def header(cur):
    in_pa = cur=='practice-areas.html' or cur in [h for h,_ in AREA_LINKS]
    sub=''.join(f'<a href="{h}"{" aria-current=page" if h==cur else ""}>{t}</a>' for h,t in AREA_LINKS)
    def item(h,t):
        if h!='practice-areas.html': return f'<a href="{h}"{" aria-current=page" if h==cur else ""}>{t}</a>'
        return f'<div class="dd{" cur" if in_pa else ""}"><a href="{h}"{" aria-current=page" if h==cur else ""}>{t}</a><button type="button" class="dd-btn" aria-expanded="false" aria-controls="dd-pa" aria-label="Show practice areas">{CHEV}</button><div class="dd-menu" id="dd-pa"><p class="dd-h">RE: Practice areas</p>{sub}<a class="dd-all" href="practice-areas.html">All six, on one page</a></div></div>'
    def mitem(h,t):
        if h!='practice-areas.html': return f'<a href="{h}"{" aria-current=page" if h==cur else ""}>{t}</a>'
        return f'<div class="mdd"><div class="mdd-row"><a href="{h}"{" aria-current=page" if h==cur else ""}>{t}</a><button type="button" class="mdd-btn" aria-expanded="false" aria-controls="mdd-pa" aria-label="Show practice areas">{CHEV}</button></div><div class="mdd-menu" id="mdd-pa" hidden>{sub}</div></div>'
    links=''.join(item(h,t) for h,t in NAV)
    mlinks=''.join(mitem(h,t) for h,t in NAV)
    return f'''<a class="skip" href="#main">Skip to content</a><div class="meter" aria-hidden="true"><span class="ink"></span><svg class="nib" viewBox="0 0 24 24"><path d="M12 2l6 9-6 11-6-11z" fill="currentColor"/><path d="M12 9v7" stroke="#f4eee2" stroke-width="1.4"/><circle cx="12" cy="10" r="1.6" fill="#f4eee2"/></svg></div>
<header class="top"><div class="wrap top-in"><a class="brand" href="index.html" aria-label="{NAME} home"><span class="bseal">{MONO}</span><span class="bword"><b>The Cobb</b><i>Law Firm, P.A.</i></span></a>
<nav class="nav" aria-label="Main">{links}</nav><div class="top-cta">{callbtn("sm")}</div>
<button class="burger" aria-expanded="false" aria-controls="mnav" aria-label="Open menu"><span></span><span></span><span></span></button></div>
<div id="mnav" class="mnav" hidden><nav aria-label="Mobile">{mlinks}</nav><div class="mnav-cta">{callbtn()}{dirbtn()}</div></div></header>'''
def footer():
    links=''.join(f'<a href="{h}">{t}</a>' for h,t in NAV)
    alinks=''.join(f'<a href="{h}">{t}</a>' for h,t in AREA_LINKS)
    return f'''<footer class="foot"><div class="wrap foot-in">
<div class="f-brand"><span class="fseal">{SEAL}</span><p class="f-name">{NAME}</p><p>Successor to Cobb &amp; Cobb, P.A. and to the practice Richard W. Cobb opened in 1984.</p></div>
<div><p class="f-h">The office</p><p>{STREET}<br>{CITY}, Florida {ZIP}</p><p><a href="tel:{TEL}">{PHONE}</a> · no texts</p><p>By appointment · Mon–Thu, 9 AM–2 PM</p></div>
<div><p class="f-h">Practice areas</p><p class="f-links">{alinks}</p></div>
<div><p class="f-h">Pages</p><p class="f-links">{links}<a href="llms.txt">llms.txt</a></p></div>
<div><p class="f-h">Responsible attorney</p><p>{ATTY}<br>Florida Bar #23972<br><a href="{BAR}" target="_blank" rel="noopener">Florida Bar profile ↗</a></p></div></div>
<div class="wrap legal"><p><b>Attorney advertising.</b> The hiring of a lawyer is an important decision that should not be based solely upon advertisements.</p>
<p>This website is for general information only and is not legal advice. Contacting the firm does not create an attorney–client relationship. Please do not send confidential information until the firm has agreed to represent you.</p>
<p class="f-bot"><span>© 2026 {NAME}</span><span class="egg-hint" title="A note from the ledger">Ledger note: type the year it all began.</span><span>Design preview by RGWebD</span></p></div></footer>
<div class="mbar" aria-label="Quick actions">{callbtn("", "Call the office")}{dirbtn("ghost")}</div>
<aside class="demo" aria-label="Design preview notice"><span>Design preview by RGWebD</span><button aria-label="Dismiss preview notice">×</button></aside>
<script src="assets/script.js" defer></script>'''
def phero(kind,label,h1,sr,lead,kicker,extra=''):
    return f'''<section class="phero {kind}"><div class="wrap phero-in"><div class="phero-tx"><nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a><span aria-hidden="true">/</span><span aria-current="page">{label}</span></nav>
<p class="kick">{kicker}</p><h1><span class="sr">{sr}</span><span aria-hidden="true">{h1}</span></h1><p class="lead">{lead}</p><div class="ctas">{callbtn()}{dirbtn()}</div></div>
<div class="phero-prop" aria-hidden="true">{extra}</div></div></section>'''
def crumbs_ld(items):
    return {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i+1,"name":n,"item":BASE+u} for i,(n,u) in enumerate(items)]}
ORG={"@context":"https://schema.org","@type":"LegalService","@id":BASE+"#firm","name":NAME,"alternateName":GNAME,
 "description":"Probate and estate planning law firm in Orange Park, Florida: probate, wills and trusts, estate planning, probate alternatives, lifetime documents and guardian advocacy. Successor to Cobb & Cobb, P.A. and to the solo practice Richard W. Cobb opened in 1984.",
 "url":BASE,"telephone":"+1-904-269-5800","image":BASE+"assets/og.png","logo":BASE+"assets/brand/seal-ink.svg",
 "address":{"@type":"PostalAddress","streetAddress":"431 Stowe Ave","addressLocality":"Orange Park","addressRegion":"FL","postalCode":"32073","addressCountry":"US"},
 "geo":{"@type":"GeoCoordinates","latitude":LAT,"longitude":LNG},"hasMap":GMAPS,
 "knowsAbout":[a[1] for a in AREAS],
 "amenityFeature":[{"@type":"LocationFeatureSpecification","name":n,"value":True} for n in ("Wheelchair-accessible entrance","Parking lot","Restroom")],
 "employee":{"@type":"Person","@id":BASE+"our-history.html#mary","name":"Mary C. Cobb","jobTitle":"Attorney","worksFor":{"@id":BASE+"#firm"},
   "alumniOf":[{"@type":"CollegeOrUniversity","name":"University of Florida"},{"@type":"CollegeOrUniversity","name":"University of Florida Levin College of Law"}],
   "memberOf":[{"@type":"Organization","name":"The Florida Bar"},{"@type":"Organization","name":"Clay County Bar Association"}],
   "sameAs":[BAR]},
 "sameAs":[BAR,GMAPS]}

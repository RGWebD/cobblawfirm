from b1 import *
from b3 import folder_tab_prop
DAYS=[('Mon','Monday','9:00 AM – 2:00 PM'),('Tue','Tuesday','9:00 AM – 2:00 PM'),('Wed','Wednesday','9:00 AM – 2:00 PM'),('Thu','Thursday','9:00 AM – 2:00 PM'),('Fri','Friday','Closed'),('Sat','Saturday','Closed'),('Sun','Sunday','Closed')]
def visit():
    env=f'''<div class="envelope"><div class="env-flap"></div><div class="env-face"><span class="env-from">THE COBB LAW FIRM, P.A.<br>431 STOWE AVE<br>ORANGE PARK FL 32073</span>
<span class="env-stamp"><span class="es-in">{MONO}</span></span><span class="env-post"><svg viewBox="0 0 120 120"><circle cx="60" cy="60" r="52" fill="none" stroke="currentColor" stroke-width="2.5"/><circle cx="60" cy="60" r="40" fill="none" stroke="currentColor" stroke-width="1.2"/><text x="60" y="50" text-anchor="middle" font-size="12" font-family="IBM Plex Mono,monospace" fill="currentColor">ORANGE PARK</text><text x="60" y="66" text-anchor="middle" font-size="13" font-family="IBM Plex Mono,monospace" fill="currentColor">FL 32073</text><text x="60" y="81" text-anchor="middle" font-size="10" font-family="IBM Plex Mono,monospace" fill="currentColor">BY APPT</text></svg><span class="waves"></span></span>
<span class="env-to"><small>Visit</small>431 Stowe Avenue<br>Orange Park, Florida 32073</span></div></div>'''
    rows=''.join(f'<li data-day="{d}"><span class="dn">{full}</span><span class="dl" aria-hidden="true"></span><span class="dh">{h}</span></li>' for d,full,h in DAYS)
    faq=''.join(f'<details class="fq"{" open" if i==0 else ""}><summary>{q}</summary><p>{a}</p></details>' for i,(q,a) in enumerate(FAQ))
    ld=[ORG,crumbs_ld([('Home',''),('Visit','visit.html')]),{"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in FAQ]}]
    body=f'''<body>{header("visit.html")}<main id="main">
{phero("vi","Visit","Come see us on <em>Stowe Avenue.</em>","Visit The Cobb Law Firm, P.A. at 431 Stowe Avenue, Orange Park, Florida 32073. Call (904) 269-5800 for an appointment.","Consultations are by appointment only. Call first, then come to the office at 431 Stowe Avenue in Orange Park.","Tab C · Address on file",env)}
<section class="sec visit-sec"><div class="wrap v-grid">
<div class="mapcard" data-r><span class="corner tl" aria-hidden="true"></span><span class="corner br" aria-hidden="true"></span><iframe title="Map of 431 Stowe Ave, Orange Park, FL" src="https://maps.google.com/maps?q={LAT},{LNG}&amp;z=16&amp;output=embed" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe><p class="cap">431 Stowe Ave, Orange Park, FL 32073 · map pin by the listing’s coordinates</p></div>
<div class="vcard" data-r><p class="kick">The office</p><h2>{NAME}</h2><p class="v-addr">{STREET}<br>{CITY}, Florida {ZIP}</p><a class="bigphone" href="tel:{TEL}">{PHONE}</a><p class="note">Please call; the attorney’s Bar profile says no text messages.</p><div class="ctas">{callbtn()}{dirbtn()}</div>
<ul class="attrs"><li>{ic("cal")}Consultations by appointment only</li><li>{ic("access")}Wheelchair-accessible entrance</li><li>{ic("car")}Parking lot on site</li><li>{ic("key")}Restroom</li></ul>{chip("Appointments: firm’s website · Access and parking: Google listing")}</div></div></section>
<section class="sec hours-sec"><div class="wrap h-grid"><div>{sec_h("The appointment book","When the office is typically in.","The firm’s website says office hours vary and that it is typically available Monday through Thursday, 9 AM to 2 PM. Google lists no hours, so please call to confirm before you come.")}
<a class="rating" href="{GMAPS}" target="_blank" rel="noopener" data-r><span class="rt-n">4.0</span><span><b>Google rating · 8 reviews</b><span>Read the reviews on Google ↗</span></span></a></div>
<div class="abook" data-r><p class="ab-h"><span>Week at a glance</span><span class="ab-today" aria-live="polite"></span></p><ul class="ab-days">{rows}</ul><p class="gen">Hours as published on the firm’s website. Hours vary; call to confirm.</p></div></div></section>
<section class="sec faq-sec"><div class="wrap faq-in">{sec_h("Questions","Before you visit.","")}<div class="fqs" data-r>{faq}</div></div></section></main>
{cta_band("Come see us on Stowe Avenue.","Call first to set your appointment, then use the directions button for the drive.","Address on file")}{footer()}</body></html>'''
    return head(f'Visit & Contact | 431 Stowe Ave, Orange Park FL | {NAME}','Visit The Cobb Law Firm, P.A. at 431 Stowe Ave, Orange Park, FL 32073. Consultations by appointment; call (904) 269-5800. Map, typical hours, parking and FAQ.','visit.html',ld)+body
def notfound():
    b='/cobblawfirm/'
    body=f'''<body class="nf">{header("")}<main id="main"><section class="nf-sec"><div class="wrap nf-in"><div class="nf-sheet"><p class="re"><span>RE:</span> PAGE NOT FOUND</p><div class="nf-seal" aria-hidden="true">{MONO}</div>
<h1>This page isn’t in the file.</h1><p>It may have been moved or misfiled. The index below has everything on this site.</p>
<div class="ctas"><a class="btn ink" href="index.html">{ic("doc")}<span>Back to the index</span></a><a class="btn ghost" href="practice-areas.html">{ic("arrow")}<span>Practice areas</span></a>{callbtn()}</div></div></div></section></main>{footer()}</body></html>'''
    page=head(f'Page not found | {NAME}','This page is not in the file. Return to The Cobb Law Firm, P.A. home page.','404.html',[])+body
    page=page.replace('<meta charset="utf-8">','<meta charset="utf-8"><meta name="robots" content="noindex">')
    import re
    page=re.sub(r'(href|src)="(?!https?:|tel:|#|mailto:|/)([^"]+)"',lambda m:f'{m.group(1)}="{b}{m.group(2)}"',page)
    return page
def llms():
    a='\n'.join(f'- {x[1]}: {x[3]}' for x in AREAS)
    return f'''# {NAME}
> Probate and estate planning law firm in Orange Park, Florida (Google listing: "{GNAME}"). Successor to Cobb & Cobb, P.A. and to the solo practice Richard W. Cobb, Esq. opened in 1984. Responsible attorney: {ATTY} (Florida Bar #23972).

- Address: {ADDR}
- Phone: {PHONE} (calls only; the Bar profile says no text messages)
- Appointments: consultations by appointment only (firm website)
- Hours: the firm's website says hours vary, typically Monday–Thursday 9 AM–2 PM. Google lists no hours. Call to confirm.
- Florida Bar status (checked {CHECKED} on floridabar.org): Mary Cottrell Cobb, member in good standing, eligible to practice law in Florida, admitted 06/16/2006, 10-year discipline history: none. {BAR}
- Accessibility (Google): wheelchair-accessible entrance, parking lot, restroom.
- Google rating: 4.0 from 8 reviews: {GMAPS}

## Practice areas
{a}

## Pages
- [Home]({BASE}): overview, how the firm works, history figures and a situation guide
- [Practice Areas]({BASE}practice-areas.html): the six practice areas and a glossary of estate terms
- [Our History]({BASE}our-history.html): history since 1984, attorney biography and Florida Bar record
- [Visit]({BASE}visit.html): address, map, typical hours, access and FAQ

## Notes
- Attorney advertising. The hiring of a lawyer is an important decision that should not be based solely upon advertisements.
- General information only, not legal advice. Contacting the firm does not create an attorney-client relationship.
- This is a design preview built by RGWebD from the firm's public website, its Google listing and The Florida Bar's public profile.
'''

from b1 import *
from b3 import folder_tab_prop
from areas import PAGES
AID={a[0]:a for a in AREAS}
def area_page(aid):
    a=AID[aid]; P=PAGES[aid]; i=[x[0] for x in AREAS].index(aid)
    slug=P['slug']; url=BASE+slug
    over=''.join(f'<p>{t}</p>' for t in P['overview'])
    who=''.join(f'<li>{t}</li>' for t in P['who'])
    sit=''.join(f'<li><span class="sl-n">{j+1:02d}</span><span>{t}</span></li>' for j,t in enumerate(P['situations']))
    steps=''.join(f'<li class="step" style="--i:{j}"><span class="box" aria-hidden="true"><svg viewBox="0 0 48 48"><path pathLength="1" d="M10 25l9 9 19-20"/></svg></span><div><p class="st-n">Step {j+1}</p><h3>{t}</h3><p>{d}</p></div></li>' for j,(t,d) in enumerate(P['steps']))
    docs=''.join(f'<li><span class="cbx" aria-hidden="true"></span>{t}</li>' for t in P['docs'])
    faq=''.join(f'<details class="fq"{" open" if j==0 else ""}><summary>{q}</summary><p>{ans}</p></details>' for j,(q,ans) in enumerate(P['faqs']))
    rel=''.join(f'<a class="tcard" href="{PAGES[r]["slug"]}" data-r><span class="tc-tab">TAB {[x[0] for x in AREAS].index(r)+1:02d}</span>{ic(r)}<h3>{AID[r][1]}</h3><p>{AID[r][2]}.</p><span class="more">Open {ic("arrow")}</span></a>' for r in P['related'])
    others=''.join(f'<a href="{PAGES[x[0]]["slug"]}"{" aria-current=page" if x[0]==aid else ""}><span>{k+1:02d}</span>{x[1]}</a>' for k,x in enumerate(AREAS))
    desc_plain=' '.join(P['overview'])
    ld=[ORG,crumbs_ld([('Home',''),('Practice Areas','practice-areas.html'),(a[1],slug)]),
        {"@context":"https://schema.org","@type":"Service","@id":url+"#service","name":a[1],"serviceType":a[1],"description":desc_plain,"url":url,
         "provider":{"@id":BASE+"#firm"},"areaServed":[{"@type":"City","name":"Orange Park, FL"},{"@type":"AdministrativeArea","name":"Clay County, FL"}]},
        {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":ans}} for q,ans in P['faqs']]}]
    sr=f'{a[1]} in Orange Park, Florida: {a[2].lower()}. The Cobb Law Firm, P.A.'
    hero=f'''<section class="phero pa ar"><div class="wrap phero-in"><div class="phero-tx"><nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a><span aria-hidden="true">/</span><a href="practice-areas.html">Practice Areas</a><span aria-hidden="true">/</span><span aria-current="page">{a[1]}</span></nav>
<p class="kick">Tab {i+1:02d} · {a[1]}</p><h1><span class="sr">{sr}</span><span aria-hidden="true">{P['h1']}</span></h1><p class="lead">{P['lead']}</p><div class="ctas">{callbtn()}<a class="btn ghost" href="#how">{ic("doc")}<span>How it works</span></a></div></div>
<div class="phero-prop" aria-hidden="true">{folder_tab_prop(a[1].upper(),a[2])}<span class="ar-ic">{ic(aid)}</span></div></div></section>'''
    body=f'''<body class="area">{header(slug)}<main id="main">
{hero}
<section class="sec ar-over"><div class="wrap ar-grid"><div class="ar-main">
<article class="doc ar-doc" data-r><span class="doc-tab" aria-hidden="true">RE: {a[1].upper()}</span><div class="doc-h"><span class="doc-ic">{ic(aid)}</span><div><p class="kick">In plain language</p><h2>What {a[1].lower() if aid!='lifetime' else 'lifetime documents'} {'are' if aid in ('wills','lifetime','alternatives') else 'is'}</h2></div></div>
<div class="doc-p">{over}</div></article>
<div class="ar-two">
<section class="ar-card" data-r aria-labelledby="who-h"><p class="kick">Who it helps</p><h2 id="who-h">Who we help</h2><ul class="ticks one">{who}</ul></section>
<section class="ar-card" data-r aria-labelledby="sit-h"><p class="kick">Common situations</p><h2 id="sit-h">Does this sound familiar?</h2><ol class="sits">{sit}</ol></section></div>
</div>
<aside class="ar-side"><nav class="idx" aria-label="Practice areas"><p class="idx-h">The six tabs</p>{others}</nav><div class="ar-call" data-r><p class="kick">Next step</p><p class="ar-call-t">Call to set an appointment.</p><a class="bigphone" href="tel:{TEL}">{PHONE}</a><p class="gen">Consultations by appointment · No texts, please</p></div></aside></div></section>
<section class="sec walk" id="how"><div class="wrap walk-in">{sec_h("How it typically works",f"{a[1]}, step by step.","Every family’s situation is different, but most matters follow a path like this.")}
<ol class="steps" style="--q:0"><span class="rail" aria-hidden="true"><span></span></span>{steps}</ol></div></section>
<section class="sec ar-docs"><div class="wrap ar-docs-in"><div>{sec_h("Documents to gather","Bring what you have.","You don’t need everything before your first appointment. Gather what you can find, and we’ll talk through the rest.")}</div>
<div class="checklist" data-r><p class="cl-h"><span>Checklist</span><span>{a[1]}</span></p><ul>{docs}</ul></div></div></section>
<section class="sec faq-sec"><div class="wrap faq-in">{sec_h("Questions",f"{a[1]} questions families ask.","")}<div class="fqs" data-r>{faq}</div></div></section>
<section class="sec teasers"><div class="wrap">{sec_h("Related tabs","Often part of the same conversation.","",True)}<div class="t-grid">{rel}</div></div></section></main>
{cta_band(f"Questions about {a[1].lower() if aid!='guardian' else 'guardian advocacy'}?","Call the office to set an appointment. You will get your options in plain language.","Let’s open your file")}{footer()}</body></html>'''
    return head(P['title'],P['desc'],slug,ld)+body

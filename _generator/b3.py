from b1 import *
from areas import PAGES
def folder_tab_prop(label,sub):
    return f'<div class="ptab"><div class="pt-back"><span>{label}</span></div><div class="pt-sheet"><p class="re"><span>RE:</span> {label}</p><span class="pt-lines"></span><span class="pt-lines s"></span><span class="pt-lines"></span><span class="pt-sub">{sub}</span><div class="emboss">{MONO}</div></div><div class="pt-front"></div></div>'
def practice():
    idx=''.join(f'<a href="#{a[0]}"><span>{i+1:02d}</span>{a[1]}</a>' for i,a in enumerate(AREAS))
    docs=''.join(f'''<article class="doc" id="{a[0]}" data-r><span class="doc-tab" aria-hidden="true">TAB {i+1:02d}</span><div class="doc-h"><span class="doc-ic">{ic(a[0])}</span><div><p class="kick">{a[2]}</p><h2>{a[1]}</h2></div></div>
<p class="doc-p">{a[3]}</p><p class="doc-l">Conversations often cover</p><ul class="ticks">{"".join(f"<li>{x}</li>" for x in a[4])}</ul><p class="doc-more"><a class="txtlink" href="{PAGES[a[0]]['slug']}">Open the {a[1]} page {ic("arrow")}</a></p></article>''' for i,a in enumerate(AREAS))
    gl=''.join(f'<div class="icard" data-r><dt>{t}</dt><dd>{d}</dd></div>' for t,d in GLOSSARY)
    ld=[ORG,crumbs_ld([('Home',''),('Practice Areas','practice-areas.html')]),
        {"@context":"https://schema.org","@type":"ItemList","name":"Practice areas","itemListElement":[{"@type":"ListItem","position":i+1,"item":{"@type":"Service","name":a[1],"description":a[3],"provider":{"@id":BASE+"#firm"},"url":BASE+PAGES[a[0]]["slug"]}} for i,a in enumerate(AREAS)]},
        {"@context":"https://schema.org","@type":"DefinedTermSet","name":"Probate and estate planning terms","hasDefinedTerm":[{"@type":"DefinedTerm","name":t,"description":d} for t,d in GLOSSARY]}]
    body=f'''<body>{header("practice-areas.html")}<main id="main">
{phero("pa","Practice Areas","Six tabs, <em>one file.</em>","Practice areas: probate, wills and trusts, estate planning, probate alternatives, lifetime documents and guardian advocacy in Orange Park, Florida.","Six practice areas, each explained in plain language, with a full page for every one.","Tab A · Practice areas",folder_tab_prop("PRACTICE AREAS","Six practice areas, explained in plain language"))}
<section class="sec docs-sec"><div class="wrap docs-wrap"><nav class="idx" aria-label="Practice areas index"><p class="idx-h">Index</p>{idx}</nav><div class="docs">{docs}</div></div></section>
<section class="sec gloss"><div class="wrap">{sec_h("Words you’ll hear","A plain-language index of estate terms.","Short definitions of words that come up in probate and estate planning. Every family is different, so bring your questions.")}
<dl class="cards">{gl}</dl></div></section></main>
{cta_band("Questions about probate or a will?","Call the office to set an appointment. You will get your options in plain language.","Next step")}{footer()}</body></html>'''
    return head(f'Practice Areas | Probate, Wills & Trusts, Estate Planning | {NAME}','Probate, wills and trusts, estate planning, probate alternatives, lifetime documents and guardian advocacy at The Cobb Law Firm, P.A. in Orange Park, Florida.','practice-areas.html',ld)+body
def history():
    L=[('1984','Richard W. Cobb, Esq. opens his solo law practice.','The practice the firm grew from.',''),
       ('1996','Mary C. Cobb earns her Bachelor of Arts at the University of Florida.','',''),
       ('2005','Juris Doctor, University of Florida Levin College of Law.','During law school: an externship with the Alachua County Probate Court and part-time work for a probate attorney.',''),
       ('2006','Admitted to The Florida Bar.','Admitted 06/16/2006. She was also formerly a member of the Georgia Bar.',''),
       ('2007','LL.M. in Taxation, University of Florida Levin College of Law.','Then Atlanta: federal tax work at an international accounting firm, and mass tort litigation at an international law firm.',''),
       ('2014','Mary returns to her native Orange Park to practice with her father.','Cobb &amp; Cobb, P.A. was made up of attorneys Richard W. Cobb and Mary C. Cobb.',''),
       ('Today','The Cobb Law Firm, P.A., at 431 Stowe Avenue.','Successor firm to Cobb &amp; Cobb, P.A. and to Richard W. Cobb’s practice. Focus: basic estate planning, including wills and trusts, probate and guardian advocacy.','')]
    rows=''.join(f'<li class="lent"><span class="ly">{y}</span><div><h3>{t}</h3>{f"<p>{n}</p>" if n else ""}</div></li>' for y,t,n,s in L)
    cover=f'<div class="ledger-cover"><div class="lc-spine"></div><div class="lc-face"><span class="lc-rule"></span><span class="lc-t">LEDGER</span><span class="lc-seal">{MONO}</span><span class="lc-y">EST. 1984</span><span class="lc-rule"></span></div></div>'
    ld=[ORG,crumbs_ld([('Home',''),('Our History','our-history.html')]),
        {"@context":"https://schema.org","@type":"ProfilePage","mainEntity":ORG["employee"]|{"description":"Florida Bar member since 2006 (Bar #23972). BA, University of Florida, 1996; JD, University of Florida Levin College of Law, 2005; LL.M. in Taxation, 2007."}}]
    body=f'''<body>{header("our-history.html")}<main id="main">
{phero("hi","Our History","A family practice, <em>kept since 1984.</em>","Our history: The Cobb Law Firm, P.A. and attorney Mary C. Cobb, carrying on the Orange Park practice Richard W. Cobb opened in 1984.","The Cobb Law Firm, P.A. is the successor firm to Cobb &amp; Cobb, P.A. and to the solo practice of Richard W. Cobb, Esq., who opened the practice in 1984.","Tab B · The heritage ledger",cover)}
<section class="sec hist"><div class="wrap">{sec_h("The heritage ledger","From one practice to the next generation.","Four decades of entries, one family practice.")}
<ol class="lbook" style="--q:0"><span class="lrail" aria-hidden="true"><span></span></span>{rows}</ol></div></section>
<section class="sec atty" id="mary"><div class="wrap atty-in"><article class="memo" data-r><p class="memo-h"><span>MEMORANDUM</span><span>Attorney profile</span></p>
<dl class="memo-meta"><div><dt>Name</dt><dd>Mary C. Cobb, Esq.</dd></div><div><dt>Practice</dt><dd>Wills and trusts, probate, guardian advocacy</dd></div><div><dt>Office</dt><dd>431 Stowe Ave, Orange Park</dd></div></dl>
<h2>Mary C. Cobb, Esq.</h2>
<p>Mary C. Cobb received her Bachelor of Arts from the University of Florida in 1996 and her Juris Doctor from the University of Florida Levin College of Law in 2005. In 2007, Mary received an LL.M. in Taxation from the University of Florida Levin College of Law. She has been a member of the Florida Bar since 2006 and was formerly a member of the Georgia Bar.</p>
<p>While in law school, Mary completed an externship with the Alachua County Probate Court and worked part-time assisting a probate attorney. Following her graduation from her Master’s program, Mary worked in Atlanta, Ga. for an international accounting firm on areas of federal tax law and then for an international law firm, where she primarily focused on mass tort litigation.</p>
<p>Since she returned to her native Orange Park, Florida in 2014 to practice law with her late father, Mary focuses her practice on basic estate planning including wills and trusts, probate and guardian advocacy. She is a member of the Clay County Bar Association and of the Real Property Probate and Trusts Law section of the Florida Bar.</p>
<p>Mary believes involvement in her local community is important. She actively volunteers with Waste Not Want Not, a local non-profit organization, and served on the Planning and Zoning Board for the Town of Orange Park for several years.</p></article>
<aside class="barcard" data-r aria-labelledby="bar-h"><div class="bc-stamp" aria-hidden="true"><span>GOOD STANDING</span><small>Florida Bar</small></div><h2 id="bar-h">Florida Bar record</h2>
<dl><div><dt>Name on record</dt><dd>Mary Cottrell Cobb</dd></div><div><dt>Status</dt><dd>Member in good standing · Eligible to practice law in Florida</dd></div><div><dt>Bar number</dt><dd>23972</dd></div><div><dt>Admitted</dt><dd>06/16/2006</dd></div><div><dt>County · circuit</dt><dd>Clay · 4th</dd></div><div><dt>Bar sections</dt><dd>Elder Law; Real Property, Probate &amp; Trust</dd></div><div><dt>10-year discipline history</dt><dd>None</dd></div></dl>
<p><a class="btn ghost" href="{BAR}" target="_blank" rel="noopener">{ic("seal")}<span>See the Bar’s profile</span></a></p></aside></div></section>
<section class="sec comm"><div class="wrap">{sec_h("In the community","Orange Park, close to home.","",True)}
<div class="t-grid"><div class="tcard flat" data-r>{ic("planning")}<h3>Town of Orange Park</h3><p>Served on the Planning and Zoning Board for several years.</p></div>
<div class="tcard flat" data-r>{ic("guardian")}<h3>Waste Not Want Not</h3><p>Actively volunteers with this local non-profit organization.</p></div>
<div class="tcard flat" data-r>{ic("seal")}<h3>Clay County Bar Association</h3><p>A member, and part of The Florida Bar’s Real Property, Probate &amp; Trust Law section.</p></div></div></div></section></main>
{cta_band("Ready to put it in writing?","Call the office to set an appointment with Mary C. Cobb, Esq.","Add your entry")}{footer()}</body></html>'''
    return head(f'Our History & Attorney Mary C. Cobb | {NAME}','The Cobb Law Firm, P.A. is the successor to Cobb & Cobb, P.A. and to the Orange Park practice Richard W. Cobb opened in 1984. Meet attorney Mary C. Cobb, Esq.','our-history.html',ld)+body

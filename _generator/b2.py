from b1 import *
def file_prop():
    tabs=''.join(f'<button role="tab" id="ft-{a[0]}" aria-controls="fp-{a[0]}" aria-selected="{"true" if i==0 else "false"}" tabindex="{0 if i==0 else -1}" class="ftab" style="--i:{i}"><span class="tn">{i+1:02d}</span><span class="tl">{a[1]}</span></button>' for i,a in enumerate(AREAS))
    panels=''.join(f'''<div role="tabpanel" id="fp-{a[0]}" aria-labelledby="ft-{a[0]}" class="fpanel"{"" if i==0 else " hidden"} tabindex="0">
<p class="re"><span>RE:</span> {a[1].upper()}</p><div class="fp-ic">{ic(a[0])}</div><h3>{a[2]}</h3><p>{a[3]}</p>
<p class="fp-more"><a href="practice-areas.html#{a[0]}">Read about {a[1].lower() if a[0]!='guardian' else 'guardian advocacy'} {ic("arrow")}</a></p><p class="gen">General information, not legal advice</p></div>''' for i,a in enumerate(AREAS))
    return f'''<div class="file" role="region" aria-label="Practice areas, shown as tabs in a client file" data-auto>
<div class="f-back" aria-hidden="true"><span class="f-backtab">CLIENT FILE</span></div>
<div class="ftabs" role="tablist" aria-label="Practice areas">{tabs}</div>
<div class="sheet"><div class="sheet-head" aria-hidden="true"><span>THE COBB LAW FIRM, P.A.</span><span>431 STOWE AVE · ORANGE PARK, FL</span></div>{panels}
<div class="emboss" aria-hidden="true">{MONO}</div></div>
<div class="f-front" aria-hidden="true"><span class="f-label"><b>FILE</b> Est. 1984 · Plain-language law</span></div></div>'''
def home():
    ld=[ORG,{"@context":"https://schema.org","@type":"WebSite","name":NAME,"url":BASE}]
    picks=''.join(f'<button type="button" class="pick" aria-pressed="false" data-area="{p[1]}" data-name="{p[2]}">{p[0]}</button>' for p in PICKS)
    areas_json=E(json.dumps({a[0]:[a[1],a[2]] for a in AREAS}))
    ribbon=' · '.join(['Last will and testament','Revocable trust','Durable power of attorney','Designation of health care surrogate','Living will','Petition for administration','Summary administration','Guardian advocacy'])
    steps=[('Call to set an appointment','“Consultations by appointment only.” One call to the office on Stowe Avenue is the first step.','From the firm’s website'),
           ('We listen first','“The first step is for us to listen to your concerns so that we can come up with a plan…”','From the firm’s website'),
           ('Your options, in plain language','“…analysis and options in language that you can understand.” No legalese you have to decode alone.','From the firm’s website'),
           ('A plan that fits your family','“Every client situation is unique.” The aim is a cost-effective, efficient solution for your needs and wants.','From the firm’s website')]
    st=''.join(f'<li class="step" style="--i:{i}"><span class="box" aria-hidden="true"><svg viewBox="0 0 48 48"><path pathLength="1" d="M10 25l9 9 19-20"/></svg></span><div><p class="st-n">Step {i+1}</p><h3>{a}</h3><p>{b}</p>{chip(c)}</div></li>' for i,(a,b,c) in enumerate(steps))
    body=f'''<body class="home">{header("index.html")}
<div class="intro" hidden aria-hidden="true"><div class="i-folder"><div class="i-back"><div class="i-sheet"><span>RE: YOUR FAMILY’S FILE</span><b>Law you can understand.</b><i></i><i></i><i class="s"></i></div></div><div class="i-cover"><span class="i-lab">THE COBB LAW FIRM, P.A.</span><span class="i-seal">{SEAL}</span><span class="i-est">Est. 1984 · Orange Park</span></div></div><p class="i-skip">Click or press any key to skip</p></div>
<main id="main">
<section class="hero"><div class="paper-lines" aria-hidden="true"></div><div class="wrap hero-in">
<div class="hero-tx"><p class="kick" data-r>File no. 1984 · Orange Park, Florida</p>
<h1 data-r><span class="sr">The Cobb Law Firm, P.A.: probate, wills and trusts and estate planning attorney in Orange Park, Florida.</span><span aria-hidden="true" class="h1v">Law you can <em>understand.</em></span></h1>
<p class="lead" data-r>Probate, wills, trusts and estate planning, explained in plain language. {ATTY} carries on the Orange Park practice her late father, Richard W. Cobb, opened in 1984.</p>
<div class="ctas" data-r>{callbtn("xl")}<a class="btn ghost" href="practice-areas.html">{ic("doc")}<span>Practice areas</span></a></div>
<a class="barslip" data-r href="{BAR}" target="_blank" rel="noopener"><span class="bs-seal">{ic("seal")}</span><span><b>The Florida Bar · Mary C. Cobb, #23972</b><span>Member in good standing · Eligible to practice in Florida</span><small>Checked on the Bar’s public profile, {CHECKED} ↗</small></span></a></div>
<div class="hero-prop" data-r>{file_prop()}</div></div></section>
<div class="ribbon" aria-label="Common estate papers"><div class="rb-track"><span>{ribbon} · </span><span aria-hidden="true">{ribbon} · </span></div></div>
<section class="sec clauses"><div class="wrap">{sec_h("§ How the firm works","Plain language. Individual plans.","Three promises the firm makes on its own website, set down like the clauses of a well-drafted document.")}
<div class="cl-grid">
<article class="clause" data-r><p class="cn">§ 1</p><h3>Law you can understand</h3><p>“We know that addressing your legal needs can sometimes feel overwhelming. We are dedicated to providing you with analysis and options in language that you can understand.”</p>{chip("From the firm’s website")}</article>
<article class="clause" data-r><p class="cn">§ 2</p><h3>Focus on individual solutions</h3><p>“The first step is for us to listen to your concerns so that we can come up with a plan…”</p>{chip("From the firm’s website")}</article>
<article class="clause" data-r><p class="cn">§ 3</p><h3>Cost-effective and efficient</h3><p>“…we take the time to listen to each client’s questions and concerns to determine a cost-effective and efficient solution to meet the client’s needs and wants.”</p>{chip("From the firm’s website")}</article></div></div></section>
<section class="sec ledger-sec"><div class="wrap ledger-wrap"><div>{sec_h("The family ledger","Four entries, one Orange Park practice.","Every figure below comes from the firm’s own website or The Florida Bar’s public profile.")}<p data-r><a class="txtlink" href="our-history.html">Read the full history {ic("arrow")}</a></p></div>
<div class="ledger" data-r><p class="lg-h" aria-hidden="true"><span>Entry</span><span>Figure</span></p>
{ldg("1984","Practice opened","Richard W. Cobb, Esq. opens his solo practice")}
{ldg("2006","Admitted to The Florida Bar","Mary C. Cobb · Bar profile: 06/16/2006")}
{ldg("2014","Returned home to Orange Park","To practice with her father")}
{ldg("6","Practice areas","Probate through guardian advocacy")}</div></div></section>
<section class="sec walk"><div class="wrap walk-in">{sec_h("We’ll walk you through it","What working with the firm looks like.","Often people call during a hard week. Here is the path, one step at a time.")}
<ol class="steps" style="--q:0"><span class="rail" aria-hidden="true"><span></span></span>{st}</ol></div></section>
<section class="sec tool" id="open-a-file"><div class="wrap tool-in"><div>{sec_h("Open a file","Not sure where your situation fits?","Choose the line that sounds closest. You will see the matching practice area and what to say when you call. Nothing you choose here is sent or saved.")}
<div class="picks" role="group" aria-label="Your situation">{picks}</div></div>
<div class="folder-card" data-areas="{areas_json}" aria-live="polite"><div class="fc-tab" aria-hidden="true">NEW FILE</div><div class="fc-body">
<p class="fc-re"><span>RE:</span> <span class="fc-area">Choose a situation</span></p><p class="fc-sub">The matching practice area appears here.</p>
<p class="fc-say">When you call, you can simply say: <span class="fc-q">“I’d like to make an appointment.”</span></p>
<div class="ctas">{callbtn()}<a class="btn ghost fc-link" href="practice-areas.html">{ic("doc")}<span>Read more</span></a></div>
<p class="gen">Please don’t share case details here or by text. The office takes calls at {PHONE}.</p></div></div></div></section>
<section class="sec teasers"><div class="wrap">{sec_h("In this file","Three more pages, kept simple.","",True)}
<div class="t-grid">
<a class="tcard" href="practice-areas.html" data-r><span class="tc-tab">TAB A</span>{ic("doc")}<h3>Practice areas</h3><p>Probate, wills and trusts, estate planning, probate alternatives, lifetime documents and guardian advocacy, plus the words you’ll hear.</p><span class="more">Open {ic("arrow")}</span></a>
<a class="tcard" href="our-history.html" data-r><span class="tc-tab">TAB B</span>{ic("pen")}<h3>Our history</h3><p>From Richard W. Cobb’s practice in 1984 to Cobb &amp; Cobb, P.A. to The Cobb Law Firm today.</p><span class="more">Open {ic("arrow")}</span></a>
<a class="tcard" href="visit.html" data-r><span class="tc-tab">TAB C</span>{ic("pin")}<h3>Visit the office</h3><p>431 Stowe Avenue in Orange Park. By appointment; typical hours, parking and access.</p><span class="more">Open {ic("arrow")}</span></a></div></div></section>
</main>{cta_band("Let’s open your file.","One phone call starts it. Consultations are by appointment at the office on Stowe Avenue.")}{footer()}</body></html>'''
    return head(f'{NAME} | Probate & Estate Planning Attorney, Orange Park FL','The Cobb Law Firm, P.A. (Mary Cobb Attorney at Law) helps Orange Park families with probate, wills and trusts, estate planning, probate alternatives, lifetime documents and guardian advocacy. Call (904) 269-5800.','index.html',ld)+body

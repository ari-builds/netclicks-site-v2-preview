#!/usr/bin/env python3
"""Builds every page of the NetClicks v2 preview from shared parts."""
FONTS = '<link href="https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">'
NAV = [('index.html', 'Home'), ('platforms.html', 'Platforms'), ('services.html', 'Services'), ('work.html', 'Work'), ('partners.html', 'Partners'), ('giving-back.html', 'Giving back'), ('how-it-works.html', 'How it works'),
       ('who-we-help.html', 'Who we help'), ('about.html', 'About'), ('dashboard-builder.html', 'Dashboard')]

EXTRA = r"""
.phero{padding:76px 0 36px}.phero h1{font-size:clamp(2.8rem,6vw,4.8rem);max-width:15ch}.phero p{color:var(--mute);font-size:1.18rem;max-width:56ch;margin-top:16px}
.crumb{font-size:.85rem;color:var(--mute);margin-bottom:14px}.nl a.on{color:var(--ink);font-weight:600}
.two{display:grid;grid-template-columns:1fr 1fr;gap:56px;align-items:center}@media(max-width:860px){.two{grid-template-columns:1fr}}
/* before/after drag slider */
.ba{position:relative;border-radius:18px;overflow:hidden;border:1px solid var(--line);aspect-ratio:16/10;user-select:none;cursor:ew-resize;box-shadow:0 30px 60px -36px rgba(0,0,0,.45)}
.ba img,.ba .dead2{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:top}
.ba .top{position:absolute;inset:0;clip-path:inset(0 50% 0 0)}
.ba .h{position:absolute;top:0;bottom:0;left:50%;width:3px;background:#fff;box-shadow:0 0 0 1px rgba(0,0,0,.1)}
.ba .h::after{content:"⇆";position:absolute;top:50%;left:50%;transform:translate(-50%,-50%);width:44px;height:44px;border-radius:50%;background:#fff;display:grid;place-items:center;font-size:1.1rem;box-shadow:0 6px 18px rgba(0,0,0,.25)}
.ba .lab{position:absolute;top:12px;font-size:.72rem;font-weight:700;letter-spacing:.08em;padding:.35em .8em;border-radius:999px;color:#fff;z-index:2}
.ba .l1{left:12px;background:#d64545}.ba .l2{right:12px;background:var(--green)}
.dead2{display:grid;place-items:center;text-align:center;background:#f7f7f7;color:#5f6368;font-family:system-ui}.dead2 b{display:block;font-size:1.4rem;color:#202124;margin:10px 0 4px;font-weight:500}
/* case blocks */
.case{padding:60px 0;border-bottom:1px solid var(--line)}
.case .meta{display:flex;gap:10px;flex-wrap:wrap;margin:16px 0}.case .meta span{border:1px solid var(--line);background:#fff;border-radius:999px;padding:.35em .9em;font-size:.85rem}
.case ul{list-style:none;margin-top:14px}.case li{padding:10px 0 10px 28px;position:relative;border-bottom:1px dashed var(--line);color:var(--mute)}
.case li::before{content:"✓";position:absolute;left:0;color:var(--green);font-weight:700}
/* lead flow */
.lf{background:#fff;border:1px solid var(--line);border-radius:26px;padding:22px}.lf svg{width:100%;height:auto}
.lf .src rect{fill:var(--paper);stroke:var(--line)}.lf text{font:600 13px Inter;fill:var(--ink)}.lf .sm{font:400 11px Inter;fill:var(--mute)}
.lf .pth{fill:none;stroke:var(--line);stroke-width:2}.lf .dot{fill:var(--acc)}.lf .dot.b{fill:var(--acc2)}.lf .dot.c{fill:var(--green)}
.lf .cal rect{fill:var(--ink)}.lf .cal text{fill:#fff}
/* sticky steps */
.ss{display:grid;grid-template-columns:.9fr 1.1fr;gap:60px}.ss .stick{position:sticky;top:110px;align-self:start}
.ss .st{padding:70px 0;border-bottom:1px solid var(--line);opacity:.3;transition:opacity .4s}.ss .st.on{opacity:1}
.ss .n{font-family:"Instrument Serif",serif;font-size:4rem;color:var(--acc);line-height:1}
.screenx{background:#fff;border:1px solid var(--line);border-radius:20px;overflow:hidden;aspect-ratio:4/3;position:relative}
.screenx>div{position:absolute;inset:0;padding:28px;opacity:0;transform:translateY(16px);transition:all .5s}.screenx>div.on{opacity:1;transform:none}
@media(max-width:860px){.ss{grid-template-columns:1fr}.ss .stick{position:relative;top:0}}
.mini{display:grid;gap:10px}.mini div{background:var(--paper);border-radius:12px;padding:12px 14px;font-size:.92rem;display:flex;justify-content:space-between}
.mini b{font-weight:600}.mini i{font-style:normal;color:var(--green);font-weight:600}
/* services */
.svc{display:grid;grid-template-columns:1fr 1fr 1fr;gap:20px}@media(max-width:860px){.svc{grid-template-columns:1fr}}
.sv{background:#fff;border:1px solid var(--line);border-radius:24px;padding:32px;position:relative;overflow:hidden;transition:transform .3s}
.sv:hover{transform:translateY(-6px)}.sv .big{font-family:"Instrument Serif",serif;font-size:3.6rem;line-height:1;color:var(--acc)}
.sv ul{list-style:none;margin-top:18px}.sv li{padding:9px 0;border-top:1px solid var(--line);font-size:.95rem}
.sv::before{content:"";position:absolute;width:220px;height:220px;border-radius:50%;background:radial-gradient(var(--acc2),transparent 65%);opacity:.12;right:-70px;top:-70px;transition:transform .6s}
.sv:hover::before{transform:scale(1.5)}
/* who we help */
.who{display:grid;grid-template-columns:repeat(3,1fr);gap:18px}@media(max-width:860px){.who{grid-template-columns:1fr}}
.wh{background:#fff;border:1px solid var(--line);border-radius:22px;padding:28px;text-decoration:none}
.wh .e{font-size:2rem}.wh p{color:var(--mute);margin-top:8px;font-size:.96rem}.wh span{display:block;margin-top:14px;color:var(--acc);font-weight:600}
/* word swap */
.swap{display:inline-block;position:relative;color:var(--acc);font-style:italic}
.swap span{position:absolute;left:0;top:0;opacity:0;transform:translateY(40%);transition:all .5s;white-space:nowrap}.swap span.on{opacity:1;transform:none;position:relative}
.vals{display:grid;grid-template-columns:repeat(3,1fr);gap:18px}@media(max-width:860px){.vals{grid-template-columns:1fr}}
.vals div{border-top:2px solid var(--ink);padding-top:16px}.vals p{color:var(--mute);margin-top:8px}
"""

JS = r"""
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{threshold:.1});
document.querySelectorAll('.rv').forEach(el=>io.observe(el));
// drag sliders
document.querySelectorAll('.ba').forEach(b=>{const top=b.querySelector('.top'),h=b.querySelector('.h');let auto=true,t0=performance.now();
const set=p=>{p=Math.max(2,Math.min(98,p));top.style.clipPath=`inset(0 ${100-p}% 0 0)`;h.style.left=p+'%'};
const mv=e=>{auto=false;const r=b.getBoundingClientRect();const x=(e.touches?e.touches[0].clientX:e.clientX)-r.left;set(x/r.width*100)};
b.addEventListener('pointermove',e=>{if(e.buttons||e.pointerType==='mouse')mv(e)});b.addEventListener('touchmove',mv,{passive:true});
const loop=t=>{if(auto)set(50+38*Math.sin((t-t0)/1400));requestAnimationFrame(loop)};requestAnimationFrame(loop)});
// word swap
document.querySelectorAll('.swap').forEach(s=>{const w=[...s.children];let i=0;setInterval(()=>{w[i].classList.remove('on');i=(i+1)%w.length;w[i].classList.add('on')},2000)});
// sticky steps
const sts=[...document.querySelectorAll('.ss .st')],scrx=[...document.querySelectorAll('.screenx>div')];
if(sts.length){addEventListener('scroll',()=>{let k=0;sts.forEach((s,i)=>{if(s.getBoundingClientRect().top<innerHeight*.55)k=i});sts.forEach((s,i)=>s.classList.toggle('on',i===k));scrx.forEach((s,i)=>s.classList.toggle('on',i===k))},{passive:true});sts[0].classList.add('on');scrx[0]&&scrx[0].classList.add('on')}
// lead flow dots
const lf=document.querySelector('.lf svg');if(lf){const ps=[...lf.querySelectorAll('.pth')],g=lf.querySelector('#dots');const cls=['','b','c'];
ps.forEach((p,k)=>{for(let j=0;j<4;j++){const c=document.createElementNS('http://www.w3.org/2000/svg','circle');c.setAttribute('r',5);c.setAttribute('class','dot '+cls[k]);c.dataset.k=k;c.dataset.o=j/4+k*.1;g.appendChild(c)}});
const cnt=lf.querySelector('#booked');let n=0,last=0;
const tk=t=>{[...g.children].forEach(c=>{const p=ps[c.dataset.k],L=p.getTotalLength(),u=((t/3200)+ +c.dataset.o)%1,pt=p.getPointAtLength(u*L);c.setAttribute('cx',pt.x);c.setAttribute('cy',pt.y)});if(t-last>800){last=t;n++;cnt.textContent=n+' booked'}requestAnimationFrame(tk)};requestAnimationFrame(tk)}
"""

def page(fn, title, desc, body, js=''):
    nav = ''.join(f'<a href="{h}"{" class=on" if h == fn else ""}>{t}</a>' for h, t in NAV if h != 'index.html')
    open(fn, 'w').write(f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,nofollow"><title>{title}</title><meta name="description" content="{desc}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>{FONTS}
<link rel="stylesheet" href="assets/site.css"><link rel="stylesheet" href="assets/extra.css"><link rel="stylesheet" href="assets/magic.css"><link rel="stylesheet" href="assets/ui.css"><link rel="stylesheet" href="assets/mobile-menu.css"><script async src="https://news.google.com/swg/js/v1/publisher.js"></script></head><body data-site="netclicks">
<div class="preview">Preview of the new netclicksbyari.tech. The live site is unchanged.</div>
<header><div class="wrap"><nav><a class="logo" href="index.html">NetClicks <i>by Ari</i></a><div class="nl">{nav}</div>
<a class="btn btn-ink" href="apply.html" style="padding:.6em 1.15em;font-size:.9rem">Apply</a></nav></div></header>
{body}
<footer><div class="wrap">NetClicks by Ari · <a href="mailto:netclicksbyari@gmail.com">netclicksbyari@gmail.com</a> · Simple. Honest. Effective.<br>
<span style="display:inline-flex;gap:16px;flex-wrap:wrap;margin-top:10px">{''.join(f'<a href="{h}">{t}</a>' for h,t in NAV)}<a href="faq.html">FAQ</a><a href="apply.html">Apply</a></span><div class="pref-source" style="margin-top:14px;min-height:40px"><div google-add-preferred-source-btn data-theme="dark"></div><a class="pref-fallback" href="https://www.google.com/preferences/source?q=netclicksbyari.tech" target="_blank" rel="noopener" style="display:inline-flex;align-items:center;gap:8px;min-height:44px;font-size:14px;color:inherit;text-decoration:underline;text-underline-offset:4px">Add us as a preferred source on Google</a></div></div></footer>
<script src="assets/magic.js"></script><script>{JS}{js}</script><script src="assets/mobile-menu.js" defer></script><script src="assets/menu-init.js" defer></script><script src="assets/ui.js" defer></script><script src="assets/pref.js" data-domain="netclicksbyari.tech" defer></script></body></html>""")

CTA = """<section style="padding-top:0"><div class="wrap"><div class="ask rv" style="grid-template-columns:1fr auto;align-items:center">
<div><div class="eyebrow" style="color:#a9a090">Ready?</div><h2 style="margin-top:10px">Two questions. <em>Then we talk.</em></h2></div>
<a class="btn shine" style="background:var(--paper);color:var(--ink)" href="apply.html">Apply now</a></div></div></section>"""

def slider(before, after, l1='BEFORE', l2='NOW'):
    b = before if before.startswith('<') else f'<img src="img/{before}" alt="Before">'
    return f'<div class="ba rv"><img src="img/{after}" alt="After"><div class="top">{b}</div><div class="h"></div><span class="lab l1">{l1}</span><span class="lab l2">{l2}</span></div>'
DEAD = '<div class="dead2"><div><div style="font-size:2.6rem">⚠︎</div><b>This site can\'t be reached</b>blumerhomes.ca took too long to respond.</div></div>'

# ---------- index ----------
b = open('src/nc_body.html').read()
b = b.replace('<section id="rebuild"', open('src/flow_sec.html').read()+'<section id="rebuild"',1) + '<script src="https://cdn.jsdelivr.net/npm/gsap@3.12.5/dist/gsap.min.js"></script><script src="https://cdn.jsdelivr.net/npm/gsap@3.12.5/dist/ScrollTrigger.min.js"></script><script src="assets/flow.js"></script>'
b = b.replace('href="#apply"', 'href="apply.html"').replace('href="#work">See the work', 'href="work.html">See the work')
b = b.replace('<section id="work" style="padding-top:0"><div class="wrap">\n<div class="head rv"><div class="eyebrow">The work</div>',
              f'<section style="padding-top:0"><div class="wrap two"><div class="rv"><div class="eyebrow">Drag it</div><h2 style="margin:10px 0 14px">Same business. <em>New first impression.</em></h2><p style="color:var(--mute)">Grand Ascension\'s current site on the left, the upgrade we\'re building on the right.</p><a class="btn btn-line" style="margin-top:20px" href="work.html">See the case studies</a></div>{slider("before-ga.jpg","after-ga.jpg","NOW","UPGRADE")}</div></section>\n<section id="work" style="padding-top:0"><div class="wrap">\n<div class="head rv"><div class="eyebrow">The work</div>')
_i=b.index('</section>')+10
b=b[:_i]+open('src/flow_sec.html').read()+b[_i:]+'<script src="https://cdn.jsdelivr.net/npm/gsap@3.12.5/dist/gsap.min.js"></script><script src="https://cdn.jsdelivr.net/npm/gsap@3.12.5/dist/ScrollTrigger.min.js"></script><script src="assets/flow.js"></script>'
page('index.html', 'NetClicks by Ari | Websites, leads and ads for service businesses', 'We build the site, fill your calendar with qualified leads, and run ads that only get paid when you do.', b, open('src/nc.js').read())

# ---------- services ----------
page('services.html', 'Services | NetClicks by Ari', 'Websites that convert, lead gen and outreach, and result-based ads for service businesses.', f"""
<section class="phero"><div class="wrap"><div class="crumb"><a href="index.html">Home</a> / Services</div><div class="eyebrow">Services</div>
<h1>Everything between a stranger and <span class="swap"><span class="on">a booked job.</span><span>a signed deal.</span><span>a paid invoice.</span></span></h1>
<p>Three things, done properly. Pick one or run all three.</p></div></section>
<section style="padding-top:10px"><div class="wrap svc">
<div class="sv rv"><div class="eyebrow">01</div><div class="big">Websites</div><p style="color:var(--mute);margin-top:12px">Sites that load fast, look like you, and make it easy to call.</p><ul><li>Fixed price, clear scope</li><li>Phone on every screen, text and call buttons</li><li>Real local pages, not copy-paste</li><li>You own the domain and content</li></ul></div>
<div class="sv rv"><div class="eyebrow">02</div><div class="big">Leads</div><p style="color:var(--mute);margin-top:12px">Qualified leads and personal outreach on your behalf.</p><ul><li>Lists built from real signals, like permits</li><li>Postcards and personal outreach</li><li>Follow-up sequences</li><li>Live client dashboard</li></ul></div>
<div class="sv rv"><div class="eyebrow">03</div><div class="big">Ads</div><p style="color:var(--mute);margin-top:12px">Result-based ads for high-ticket service work.</p><ul><li>We earn when you earn</li><li>Spend approved by you in writing</li><li>Right industries only</li><li>Every lead tracked to a job</li></ul></div>
</div></section>
<section style="padding-top:0"><div class="wrap two"><div class="rv"><div class="eyebrow">Plus the system</div><h2 style="margin:10px 0 14px">Leads you keep.</h2><p style="color:var(--mute)">Most leads die in the follow-up. Missed calls get a text back, every lead gets a sequence, and you see what's working on one dashboard.</p></div>
<div class="lf rv"><svg viewBox="0 0 600 300">
<g class="src"><rect x="10" y="20" width="150" height="56" rx="12"/><text x="24" y="44">Ads</text><text class="sm" x="24" y="62">leads you buy</text></g>
<g class="src"><rect x="10" y="122" width="150" height="56" rx="12"/><text x="24" y="146">Search + outreach</text><text class="sm" x="24" y="164">leads you earn</text></g>
<g class="src"><rect x="10" y="224" width="150" height="56" rx="12"/><text x="24" y="248">Follow-up</text><text class="sm" x="24" y="266">leads you keep</text></g>
<path class="pth" d="M160 48 C 300 48, 330 150, 430 150"/><path class="pth" d="M160 150 C 280 150, 330 150, 430 150"/><path class="pth" d="M160 252 C 300 252, 330 150, 430 150"/>
<g class="cal"><rect x="430" y="110" width="160" height="80" rx="16"/><text x="450" y="142">Your calendar</text><text x="450" y="168" id="booked" style="font:400 13px Inter;fill:#cfc6b6">0 booked</text></g><g id="dots"></g></svg>
<p style="font-size:.78rem;color:var(--mute);text-align:center">Illustration of how leads flow, not real numbers.</p></div></div></section>{CTA}""")

# ---------- work ----------
page('work.html', 'Work | NetClicks by Ari', 'Case studies and sites built by NetClicks by Ari.', f"""
<section class="phero"><div class="wrap"><div class="crumb"><a href="index.html">Home</a> / Work</div><div class="eyebrow">Work</div><h1>Real businesses. <em>Drag to compare.</em></h1></div></section>
<section style="padding-top:0"><div class="wrap">
<div class="case two"><div>{slider(DEAD,'after-blumer.jpg','BEFORE','CONCEPT')}</div><div class="rv"><div class="eyebrow">Blumer Homes · Calgary</div><h2 style="margin-top:8px">A builder with 34 years of work <em>and no website.</em></h2>
<div class="meta"><span>Home builder</span><span>Client acquisition</span><span>Concept site</span></div>
<p style="color:var(--mute)">Steve's site went down, and his ads pointed at it. We pulled 34 years of his real projects, photos and reviews out of old web archives and rebuilt the whole site.</p>
<ul><li>10 pages, including Fort McMurray and inner-city pages</li><li>"Watch where the money goes" animation explaining his 3 ways to build</li><li>Every photo is his, every review is real</li></ul></div></div>
<div class="case two"><div>{slider('before-ga.jpg','after-ga.jpg','NOW','UPGRADE')}</div><div class="rv"><div class="eyebrow">Grand Ascension · Quincy, MA</div><h2 style="margin-top:8px">Credit repair that <em>texts you back.</em></h2>
<div class="meta"><span>Credit consultant</span><span>Website + content</span><span>Live + upgrade</span></div>
<p style="color:var(--mute)">We built Jelinsky's site and run his organic content. The upgrade adds a 20-second report check that texts the answers straight to him, and pages for Quincy, Boston and Brockton.</p>
<ul><li>"What's on your report?" checker</li><li>Dispute letter that writes itself as you scroll</li><li>"Pay last" explained with the actual law</li></ul></div></div>
</div></section>
<section style="padding-top:0"><div class="wrap"><div class="head rv"><div class="eyebrow">More sites</div><h2>Built for <em>real businesses.</em></h2></div>
<div class="who">{''.join(f'<div class="wh rv" style="padding:0;overflow:hidden"><img src="img/{f}.jpg" alt="{n}" style="aspect-ratio:4/3;object-fit:cover;object-position:top;width:100%"><div style="padding:18px"><b>{n}</b></div></div>' for f,n in [('shay-crawford','Shay Crawford'),('alameda-landscaping','Alameda Landscaping'),('lp-sealcoating','LP Sealcoating'),('js-barber-shop','JS Barber Shop'),('masterpiece-hfs','Masterpiece HFS'),('made-by-la','Made by LA')])}</div></div></section>{CTA}""")

# ---------- how it works ----------
steps = [('Apply', 'Two questions so we know we can actually help.', '<div class="mini"><div><b>Business</b><i>Builder or contractor</i></div><div><b>Need</b><i>More leads</i></div><div><b>Fit</b><i>Yes</i></div></div>'),
         ('Free audit call', 'I come with a quick audit of your site and your market. You leave with a plan either way.', '<div class="mini"><div><b>Site speed</b><i>Needs work</i></div><div><b>Phone visible</b><i>Only on contact page</i></div><div><b>Google reviews</b><i>Not on site</i></div><div><b>Local pages</b><i>None</i></div></div>'),
         ('Written scope', 'Fixed price, clear scope, and for ads, spend approved by you in writing.', '<div class="mini"><div><b>Website</b><i>Fixed price</i></div><div><b>Ads</b><i>Pay on results</i></div><div><b>Contract</b><i>Month to month</i></div></div>'),
         ('Build and launch', 'Site, outreach and follow-up go live. You own every account.', '<div class="mini"><div><b>Site</b><i>Live</i></div><div><b>Missed-call text back</b><i>On</i></div><div><b>Follow-up sequence</b><i>On</i></div></div>'),
         ('Leads and reports', 'You see every lead and where it came from on a live dashboard.', '<div class="mini"><div><b>Source</b><i>Postcard batch</i></div><div><b>Lead</b><i>Basement suite</i></div><div><b>Status</b><i>Booked</i></div></div>')]
left = ''.join(f'<div class="st"><div class="n">0{i+1}</div><h2 style="margin:8px 0 10px">{t}</h2><p style="color:var(--mute);font-size:1.1rem">{d}</p></div>' for i, (t, d, _) in enumerate(steps))
right = ''.join(f'<div><div class="eyebrow">Step 0{i+1}</div><h3 style="margin:8px 0 16px">{t}</h3>{m}</div>' for i, (t, _, m) in enumerate(steps))
page('how-it-works.html', 'How it works | NetClicks by Ari', 'From application to booked jobs: apply, free audit call, written scope, build, live dashboard.', f"""
<section class="phero"><div class="wrap"><div class="crumb"><a href="index.html">Home</a> / How it works</div><div class="eyebrow">How it works</div><h1>Five steps. <em>No surprises.</em></h1></div></section>
<section style="padding-top:0"><div class="wrap ss"><div>{left}</div><div class="stick"><div class="screenx">{right}</div></div></div></section>{CTA}""")

# ---------- who we help ----------
WHO = {'builders': ('🏗', 'Builders and contractors', 'High-ticket jobs, long sales cycles, and websites that never get updated.', 'Blumer Homes', 'Permit signals, designer and realtor referrals, postcards that sound like you, and a site that shows 30 years of work properly.'),
       'home-services': ('🔧', 'Home services and trades', 'Roofers, HVAC, solar, landscapers, sealcoating, cleaning.', 'LP Sealcoating, Alameda Landscaping', 'Neighbour-style postcards, missed-call text back, review requests, and local pages for every town you serve.'),
       'credit-and-finance': ('💳', 'Credit and financial services', 'Credit repair, consultants and advisors.', 'Grand Ascension', 'Compliant copy, text-first funnels, report checkers, and content that builds trust before the first call.')}
page('who-we-help.html', 'Who we help | NetClicks by Ari', 'Builders and contractors, home services and trades, credit and financial services.', f"""
<section class="phero"><div class="wrap"><div class="crumb"><a href="index.html">Home</a> / Who we help</div><div class="eyebrow">Who we help</div><h1>Ambitious owners <em>who want to grow.</em></h1><p>Not people shopping for the cheapest option.</p></div></section>
<section style="padding-top:0"><div class="wrap who">{''.join(f'<a class="wh rv" href="{k}.html"><div class="e">{v[0]}</div><h3 style="margin-top:10px">{v[1]}</h3><p>{v[2]}</p><span>See how we help →</span></a>' for k,v in WHO.items())}</div></section>{CTA}""")
for k, (e, t, d, ex, how) in WHO.items():
    page(f'{k}.html', f'{t} | NetClicks by Ari', d, f"""
<section class="phero"><div class="wrap"><div class="crumb"><a href="index.html">Home</a> / <a href="who-we-help.html">Who we help</a> / {t}</div><div class="eyebrow">{e} {t}</div><h1>{t}: <em>get found, get booked.</em></h1><p>{d}</p></div></section>
<section style="padding-top:0"><div class="wrap two"><div class="rv"><h2 style="margin-bottom:14px">What we do <em>for you.</em></h2><p style="color:var(--mute);font-size:1.1rem">{how}</p><p style="margin-top:16px"><b>Example:</b> {ex}</p><a class="btn btn-ink" style="margin-top:20px" href="work.html">See the work</a></div>
{slider(DEAD if k=='builders' else 'before-ga.jpg','after-blumer.jpg' if k=='builders' else 'after-ga.jpg','BEFORE','AFTER') if k!='home-services' else '<img class="rv" src="img/lp-sealcoating.jpg" style="border-radius:18px;border:1px solid var(--line)" alt="LP Sealcoating">'}</div></section>{CTA}""")

# ---------- about ----------
page('about.html', 'About | NetClicks by Ari', 'NetClicks by Ari is run by Ariana. Simple, honest, effective is how we operate.', f"""
<section class="phero"><div class="wrap"><div class="crumb"><a href="index.html">Home</a> / About</div><div class="eyebrow">About</div><h1>Built for <em>the ambitious ones.</em></h1>
<p>NetClicks is run by me, Ari. You work with me directly, not a sales team, and I only take on owners I can actually help.</p></div></section>
<section style="padding-top:0"><div class="wrap"><div class="nums rv"><div><b>6,016</b><span>Calgary building permits tracked since Sept 2</span></div><div><b>24/7</b><span>chat assistant on every site we build</span></div><div><b>50+</b><span>businesses worked with</span></div></div></div></section>
<section><div class="wrap"><div class="head rv"><div class="eyebrow">How we operate</div><h2>Simple. Honest. <em>Effective.</em></h2><p>Not a slogan. It's how every project runs.</p></div>
<div class="vals"><div class="rv"><h3>Simple</h3><p>Fixed price, clear scope, plain words. You always know what you're paying for.</p></div><div class="rv"><h3>Honest</h3><p>We never overpromise and we never lie. If we can't help, we say so on the first call.</p></div><div class="rv"><h3>Effective</h3><p>We guarantee results. How good they get depends on how hard you work them.</p></div></div></div></section>{CTA}""")

# ---------- faq ----------
FAQ = [('Who do you work with?', 'Service businesses with owners who want to grow: builders, trades, home services, credit and financial services.'),
 ('Do I own my site?', 'Yes. Domain, content and accounts are yours.'),
 ('How do result-based ads work?', 'You pay us nothing on ads until a job closes. Ad spend is approved by you in writing before anything runs.'),
 ('Am I locked in?', 'No. Month to month, cancel anytime.'),
 ('What if it doesn\'t work?', 'We have a money-back satisfaction guarantee when you do your part.'),
 ('What does "qualified lead" mean?', 'A real buyer who needs what you sell, not a name on a list.'),
 ('Why apply instead of just booking?', 'Two quick questions make sure we can actually help before either of us spends time on a call.')]
page('faq.html', 'FAQ | NetClicks by Ari', 'Answers about websites, leads, result-based ads, contracts and guarantees.', f"""
<section class="phero"><div class="wrap"><div class="crumb"><a href="index.html">Home</a> / FAQ</div><div class="eyebrow">Questions</div><h1>Straight <em>answers.</em></h1></div></section>
<section style="padding-top:0"><div class="wrap" style="max-width:860px">{''.join(f'<details class="rv"><summary>{q}</summary><p>{a}</p></details>' for q,a in FAQ)}</div></section>{CTA}""")

# ---------- apply ----------
import re
src = open('src/nc_body.html').read(); i = src.index('<section id="apply"'); ap = src[i:src.index('</section>', i) + 10]
ajs = open('src/nc.js').read(); ajs = ajs[ajs.index('// apply funnel'):]
page('apply.html', 'Apply | NetClicks by Ari', 'Two questions, then book a free discovery call with an audit of your site.', f"""
<section class="phero" style="text-align:center"><div class="wrap"><div class="eyebrow">Apply</div><h1 style="margin:10px auto 0">See if we're <em>a fit.</em></h1></div></section>{ap.replace('style="padding-top:0"','style="padding-top:10px"')}""", ajs)
exec(open('more.py').read())
open('assets/extra.css', 'w').write(EXTRA+open('src/flow.css').read())
print('built')

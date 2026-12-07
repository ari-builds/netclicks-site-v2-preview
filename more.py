# Platforms page, dashboard builder, rebuild animation for NetClicks. Executed from build.py.
EXTRA += r"""
.rebuild{--cu:var(--acc)}
.plat{display:grid;grid-template-columns:1fr 1.1fr;gap:56px;align-items:center;padding:70px 0;border-bottom:1px solid var(--line)}
.plat:nth-child(even) .pv{order:-1}@media(max-width:900px){.plat{grid-template-columns:1fr}.plat:nth-child(even) .pv{order:0}}
.plat .tag2{display:inline-block;font-size:.72rem;letter-spacing:.14em;text-transform:uppercase;font-weight:700;color:var(--acc);margin-bottom:10px}
.plat ul{list-style:none;margin-top:16px}.plat li{padding:10px 0 10px 26px;border-bottom:1px dashed var(--line);position:relative;color:var(--mute)}.plat li::before{content:"";position:absolute;left:0;top:19px;width:12px;height:2px;background:var(--acc2)}
.panel{background:#fff;border:1px solid var(--line);border-radius:22px;padding:22px;box-shadow:0 40px 70px -46px rgba(0,0,0,.45)}
.panel h6{font-size:.72rem;letter-spacing:.13em;text-transform:uppercase;color:var(--mute);margin-bottom:12px;display:flex;justify-content:space-between}.panel h6 em{font-style:normal;color:var(--green)}
.fch{display:flex;gap:8px;flex-wrap:wrap;margin-bottom:14px}.fch span{font-size:.8rem;border:1.5px solid var(--line);border-radius:999px;padding:.35em .9em}.fch b{font-weight:700}
.feed{display:grid;gap:8px;min-height:250px;align-content:start}
.fr{display:grid;grid-template-columns:1fr auto;gap:2px 10px;background:var(--paper);border-radius:12px;padding:11px 14px;animation:slin .6s cubic-bezier(.2,.9,.3,1.2)}
@keyframes slin{from{opacity:0;transform:translateY(-14px) scale(.97)}}
.fr b{font-size:.92rem}.fr small{color:var(--mute)}.fr .v{font-weight:700;text-align:right}.fr .adr{filter:blur(5px);transition:filter .8s;user-select:none}.feed.open .adr{filter:none}
.unl{display:flex;justify-content:space-between;align-items:center;margin-top:14px;font-size:.88rem;color:var(--mute)}
.phone{width:290px;margin:0 auto;background:#111;border-radius:38px;padding:12px;box-shadow:0 40px 70px -40px rgba(0,0,0,.6)}
.phone .scr{background:#f4f1ea;border-radius:28px;min-height:420px;padding:26px 14px 16px;display:flex;flex-direction:column;gap:10px}
.phone .top{text-align:center;font-size:.78rem;color:var(--mute);margin-bottom:6px}
.bub{max-width:82%;padding:10px 14px;border-radius:18px;font-size:.88rem;line-height:1.35;animation:slin .5s}.bub.me{align-self:flex-end;background:var(--acc);color:#fff;border-bottom-right-radius:5px}.bub.them{align-self:flex-start;background:#fff;border:1px solid var(--line);border-bottom-left-radius:5px}
.bub.miss{align-self:center;background:#fde7e7;color:#a33;border-radius:999px;font-size:.78rem}
.stars{display:flex;gap:8px;font-size:2.4rem;color:#e2d9c4}.stars i{font-style:normal;transition:color .3s,transform .3s}.stars i.on{color:#f2b01e;transform:scale(1.12)}
.rs{display:grid;grid-template-columns:repeat(3,1fr);gap:10px;margin-top:16px}.rs div{background:var(--paper);border-radius:12px;padding:12px}.rs b{font-family:"Instrument Serif",serif;font-size:1.9rem;display:block;line-height:1}.rs span{font-size:.78rem;color:var(--mute)}
.cflow svg{width:100%;height:auto}.cflow text{font:600 13px Inter,sans-serif;fill:var(--ink)}.cflow .s{font:400 11px Inter;fill:var(--mute)}
/* dashboard builder */
.db{display:grid;grid-template-columns:270px 1fr;gap:22px;align-items:start}@media(max-width:900px){.db{grid-template-columns:1fr}}
.pal{background:#fff;border:1px solid var(--line);border-radius:20px;padding:18px;position:sticky;top:88px;display:grid;gap:16px}
.pal h6{font-size:.72rem;letter-spacing:.13em;text-transform:uppercase;color:var(--mute);margin-bottom:8px}
.pal input[type=text]{width:100%;padding:11px 13px;border-radius:10px;border:1px solid var(--line);background:var(--paper);font:inherit}
.tg{display:grid;gap:6px}.tg button{display:flex;justify-content:space-between;align-items:center;border:1.5px solid var(--line);background:var(--paper);border-radius:10px;padding:.55em .9em;font:inherit;cursor:pointer;text-align:left;transition:all .2s}
.tg button.on{background:var(--ink);color:#fff;border-color:var(--ink)}.tg button::after{content:"+";opacity:.5}.tg button.on::after{content:"✓";opacity:1}
.pre{display:flex;gap:6px;flex-wrap:wrap}.pre button{border:1.5px solid var(--ink);background:none;border-radius:999px;padding:.4em .9em;font:inherit;font-size:.85rem;cursor:pointer}
.sw3{display:flex;gap:8px}.sw3 i{width:26px;height:26px;border-radius:50%;cursor:pointer;border:3px solid #fff;box-shadow:0 0 0 1.5px var(--line)}.sw3 i.on{box-shadow:0 0 0 2.5px var(--ink)}
.dash{--a:#5b4bdb;background:#fbf9f4;border:1px solid var(--line);border-radius:24px;padding:20px;box-shadow:0 40px 80px -50px rgba(0,0,0,.5)}
.dh{display:flex;justify-content:space-between;align-items:center;margin-bottom:16px;padding-bottom:14px;border-bottom:1px solid var(--line)}
.dh b{font-family:"Instrument Serif",serif;font-size:1.7rem;font-weight:400}.dh span{font-size:.75rem;background:var(--a);color:#fff;border-radius:999px;padding:.3em .8em}
.dg{display:grid;grid-template-columns:repeat(2,1fr);gap:14px}@media(max-width:700px){.dg{grid-template-columns:1fr}}
.wd{background:#fff;border:1px solid var(--line);border-radius:16px;padding:16px;position:relative;animation:slin .5s;cursor:grab}.wd.wide{grid-column:span 2}@media(max-width:700px){.wd.wide{grid-column:auto}}
.wd.drag{opacity:.35}.wd h5{font-size:.74rem;letter-spacing:.12em;text-transform:uppercase;color:var(--mute);margin-bottom:10px;padding-right:70px}
.wd .ctl2{position:absolute;right:10px;top:8px;display:flex;gap:2px;opacity:0;transition:.2s}.wd:hover .ctl2{opacity:1}.wd .ctl2 button{border:0;background:var(--paper);border-radius:6px;width:24px;height:24px;cursor:pointer}
.big{font-family:"Instrument Serif",serif;font-size:3rem;line-height:1;color:var(--a)}.sm{font-size:.82rem;color:var(--mute)}
.bars2{display:flex;align-items:flex-end;gap:7px;height:96px}.bars2 i{flex:1;background:var(--a);border-radius:5px 5px 0 0;height:0;transition:height 1.1s cubic-bezier(.3,.9,.3,1);opacity:.85}
.sp path{fill:none;stroke:var(--a);stroke-width:2.5;stroke-dasharray:1;stroke-dashoffset:1;animation:drw 1.4s ease forwards}@keyframes drw{to{stroke-dashoffset:0}}
.hb{display:grid;grid-template-columns:80px 1fr 34px;gap:8px;align-items:center;font-size:.82rem;margin:7px 0}.hb div{height:10px;background:var(--line);border-radius:6px;overflow:hidden}.hb i{display:block;height:100%;width:0;background:var(--a);transition:width 1.1s;border-radius:6px}
.wk{display:grid;grid-template-columns:repeat(7,1fr);gap:6px}.wk div{aspect-ratio:1;border-radius:8px;background:var(--paper);display:grid;place-items:center;font-size:.72rem;color:var(--mute)}.wk div.y{background:var(--a);color:#fff;font-weight:700}
.ring{display:flex;align-items:center;gap:16px}.ring svg{width:84px;height:84px;transform:rotate(-90deg)}.ring circle{fill:none;stroke-width:9}.ring .bg{stroke:var(--line)}.ring .fg{stroke:var(--a);stroke-linecap:round;stroke-dasharray:226;stroke-dashoffset:226;transition:stroke-dashoffset 1.3s}
.empty{padding:50px;text-align:center;color:var(--mute);border:2px dashed var(--line);border-radius:16px}
.tz{display:grid;grid-template-columns:repeat(4,1fr);gap:16px}@media(max-width:900px){.tz{grid-template-columns:1fr 1fr}}
.tz a{background:#fff;border:1px solid var(--line);border-radius:20px;padding:22px;text-decoration:none;transition:transform .25s}.tz a:hover{transform:translateY(-5px)}.tz small{color:var(--mute);display:block;margin-top:6px}
"""

def teaser():
    return """<section id="rebuild" style="padding:0"><div class="wrap"><div class="rebuild" data-color="img/after-blumer.jpg" data-blue="img/bp-after-blumer.jpg">
<div class="rb-stick"><div class="rb-head"><div><div class="eyebrow">Scroll to build</div><h2 style="margin-top:8px">Watch a site <em>get built.</em></h2><p style="color:var(--mute);max-width:46ch;margin-top:8px">Blueprint first, then the page goes up from the foundation. This is Blumer Homes, a Calgary builder whose old site went down.</p></div>
<div class="rb-m"><b class="rb-month">0</b><small>days in</small></div></div><canvas></canvas><div class="rb-stages"><span>Plan</span><span>Words</span><span>Photos</span><span>Speed</span><span>Live</span></div><div class="rb-bar"><i></i></div></div></div></div></section>
<section><div class="wrap"><div class="head rv"><div class="eyebrow">The platforms</div><h2>We don't just build the site. <em>We run the machine behind it.</em></h2></div>
<div class="tz"><a class="rv" href="platforms.html#permit"><b>Permit Watch</b><small>Homeowners filing permits, before the builder is picked.</small></a><a class="rv" href="platforms.html#credit"><b>Credit Watch</b><small>Massachusetts filings to postcards to booked reviews.</small></a><a class="rv" href="platforms.html#textback"><b>Missed-call text-back</b><small>Every missed call gets a text in seconds.</small></a><a class="rv" href="dashboard-builder.html"><b>Build your dashboard</b><small>Pick your widgets. Watch it assemble.</small></a></div></div></section>"""

s = open('index.html').read()
if 'id="rebuild"' not in s:
    s = s.replace('<section id="how">', teaser() + '<section id="how">', 1); open('index.html', 'w').write(s)

# ---------- platforms ----------
page('platforms.html', 'Platforms | NetClicks by Ari', 'Permit Watch, Credit Watch, missed-call text-back, review engine and client dashboards: the platforms behind NetClicks leads.', f"""
<section class="phero"><div class="wrap"><div class="crumb"><a href="index.html">Home</a> / Platforms</div><div class="eyebrow">The platforms</div><h1>The machine <em>behind the leads.</em></h1><p>Most agencies hand you a website. We hand you the systems that find the people, reach them, and answer when they call. All sample data below is labelled.</p></div></section>
<section style="padding-top:0"><div class="wrap">
<div class="plat" id="permit"><div class="rv"><div class="tag2">Permit Watch · live in Calgary</div><h2>Know who's about to build, <em>before they pick a builder.</em></h2><p style="color:var(--mute);margin-top:12px">Every day, homeowners file building permits. Permit Watch sorts them by type and size, keeps addresses blurred until the client signs, then mails a personal postcard.</p>
<ul><li>Residential, townhomes, multi-family and commercial are separate filters</li><li>Addresses blurred until the agreement is signed</li><li>Postcards carry a QR code to a branded portal that logs every scan</li></ul></div>
<div class="pv rv"><div class="panel"><h6>Permit feed <em>● Calgary, sample rows</em></h6><div class="fch"><span><b>1,299</b> Residential</span><span><b>48</b> Townhomes</span><span><b>33</b> Multi-family</span><span><b>644</b> Commercial</span></div>
<div class="feed" id="pf"></div><div class="unl"><span id="ps">Addresses blurred</span><button class="btn btn-ink" id="pu" style="padding:.55em 1.1em;font-size:.88rem">Client signs →</button></div><p style="font-size:.74rem;color:var(--mute);margin-top:8px">Counts from Calgary open data, Dec 6, 2026.</p></div></div></div>
<div class="plat" id="credit"><div class="rv"><div class="tag2">Credit Watch · Massachusetts</div><h2>From public filing <em>to a booked review.</em></h2><p style="color:var(--mute);margin-top:12px">Credit Watch watches Massachusetts bankruptcies, foreclosures, liens and judgments, then sends a postcard that points to a free report review.</p>
<ul><li>Built for credit and financial services</li><li>Branded landing portal per client</li><li>Consent captured before any follow-up</li></ul></div>
<div class="pv rv"><div class="panel cflow"><h6>How a lead moves <em>● animated</em></h6><svg viewBox="0 0 560 150"><path id="cp" d="M50 75 H510" stroke="#dcd2c0" stroke-width="3" fill="none" stroke-dasharray="5 6"/>
<g><circle cx="50" cy="75" r="30" fill="#f5f0e6" stroke="#17150f" stroke-width="2"/><text x="50" y="72" text-anchor="middle">Court</text><text class="s" x="50" y="88" text-anchor="middle">filing</text></g>
<g><circle cx="197" cy="75" r="30" fill="#f5f0e6" stroke="#17150f" stroke-width="2"/><text x="197" y="72" text-anchor="middle">Post-</text><text x="197" y="88" text-anchor="middle">card</text></g>
<g><circle cx="343" cy="75" r="30" fill="#f5f0e6" stroke="#17150f" stroke-width="2"/><text x="343" y="72" text-anchor="middle">Portal</text><text class="s" x="343" y="88" text-anchor="middle">QR scan</text></g>
<g><circle cx="510" cy="75" r="30" fill="#5b4bdb"/><text x="510" y="72" text-anchor="middle" style="fill:#fff">Booked</text><text class="s" x="510" y="88" text-anchor="middle" style="fill:#fff">review</text></g>
<circle r="8" fill="#ec5a8a"><animateMotion dur="3.4s" repeatCount="indefinite" path="M50 75 H510"/></circle><circle r="8" fill="#ec5a8a" opacity=".5"><animateMotion dur="3.4s" begin="1.1s" repeatCount="indefinite" path="M50 75 H510"/></circle><circle r="8" fill="#ec5a8a" opacity=".3"><animateMotion dur="3.4s" begin="2.2s" repeatCount="indefinite" path="M50 75 H510"/></circle></svg></div></div></div>
<div class="plat" id="textback"><div class="rv"><div class="tag2">Missed-call text-back</div><h2>The call you missed <em>becomes a conversation.</em></h2><p style="color:var(--mute);margin-top:12px">A roofer is on a ladder. The phone rings. Within seconds the caller gets a text, and the job stays alive.</p><ul><li>Texts back every missed call automatically</li><li>Qualifies the job with two questions</li><li>Books straight into the calendar</li></ul></div>
<div class="pv rv"><div class="phone"><div class="scr" id="ph"><div class="top">Sample conversation</div></div></div></div></div>
<div class="plat" id="reviews"><div class="rv"><div class="tag2">Review engine</div><h2>Happy customers, <em>turned into reviews.</em></h2><p style="color:var(--mute);margin-top:12px">After every finished job, your customer gets a text asking how it went. Great answers go to Google. Problems come to you first.</p><ul><li>Sent automatically after a job is marked done</li><li>Unhappy customers reach you before the internet</li></ul></div>
<div class="pv rv"><div class="panel"><h6>Review requests <em>● sample</em></h6><div class="stars" id="st"><i>★</i><i>★</i><i>★</i><i>★</i><i>★</i></div><div class="rs"><div><b data-count="18">0</b><span>requests sent</span></div><div><b data-count="11">0</b><span>replies</span></div><div><b data-count="7">0</b><span>new 5-star</span></div></div></div></div></div>
<div class="plat"><div class="rv"><div class="tag2">Client dashboard</div><h2>One screen for <em>everything we do.</em></h2><p style="color:var(--mute);margin-top:12px">Leads, texts, bookings and revenue in one place, live. Build a sample of yours in a minute.</p><a class="btn btn-ink" style="margin-top:18px" href="dashboard-builder.html">Build your dashboard</a></div>
<div class="pv rv"><div class="panel"><h6>Last 8 weeks <em>● sample</em></h6><div class="bars2" id="pb"></div></div></div></div>
</div></section>{CTA}""", r"""
const feedRows=[['Glendale','Residential improvement','$460K'],['Livingston','Multi-family, 6 units','$1.11M'],['Ogden','Residential improvement','$283K'],['Richmond','Residential improvement','$220K'],['McKenzie Lake','Residential improvement','$125K'],['Altadore','Garage suite','$180K']];
const pf=document.getElementById('pf');let fi=0;function addRow(){const r=feedRows[fi++%feedRows.length],d=document.createElement('div');d.className='fr';d.innerHTML=`<b>${r[1]}</b><span class="v">${r[2]}</span><small>${r[0]} · <span class="adr">1234 Sample St NW</span></small><small></small>`;pf.prepend(d);while(pf.children.length>4)pf.lastChild.remove()}
for(let i=0;i<4;i++)addRow();setInterval(addRow,1900);
pu.onclick=()=>{pf.classList.toggle('open');const o=pf.classList.contains('open');ps.textContent=o?'Unlocked after signing':'Addresses blurred';pu.textContent=o?'Lock again':'Client signs →'};
const ph=document.getElementById('ph');const seq=[['miss','Missed call · 2:14 PM'],['me','Hi, this is Dana at Summit Roofing. Sorry we missed you. Is this about a repair or a replacement?'],['them','Replacement. Storm took a bunch of shingles.'],['me','Got it. Can we come look Thursday 10 AM or Friday 2 PM?'],['them','Thursday works!'],['me','Booked. See you Thursday at 10.']];let si=0;
function step(){if(si>=seq.length){setTimeout(()=>{[...ph.querySelectorAll('.bub')].forEach(b=>b.remove());si=0;step()},3200);return}const[k,t]=seq[si++],b=document.createElement('div');b.className='bub '+k;b.textContent=t;ph.appendChild(b);setTimeout(step,1700)}step();
const starEls=[...document.querySelectorAll('#st i')];let sn=0;setInterval(()=>{sn=(sn+1)%7;starEls.forEach((s,i)=>s.classList.toggle('on',i<sn))},650);
const pb=document.getElementById('pb');[22,30,28,41,38,52,60,71].forEach(h=>{const i=document.createElement('i');pb.appendChild(i);setTimeout(()=>i.style.height=h+'%',200)});
""")

# ---------- dashboard builder ----------
page('dashboard-builder.html', 'Build your dashboard | NetClicks by Ari', 'Pick the widgets you want, drag to reorder, and watch a sample client dashboard assemble.', f"""
<section class="phero"><div class="wrap"><div class="crumb"><a href="index.html">Home</a> / Dashboard</div><div class="eyebrow">Build your own</div><h1>Pick it. Drag it. <em>Watch it build.</em></h1><p>This is a sample of the dashboard every client gets. Choose what matters to your business and we'll wire it to your real numbers. Sample data only.</p></div></section>
<section style="padding-top:10px"><div class="wrap db">
<div class="pal"><div><h6>Start from</h6><div class="pre"><button data-p="builder">Builder</button><button data-p="home">Home services</button><button data-p="credit">Credit</button></div></div>
<div><h6>Business name</h6><input type="text" id="bn" value="Your Business" maxlength="28"></div><div><h6>Accent</h6><div class="sw3" id="sw"><i class="on" data-c="#5b4bdb" style="background:#5b4bdb"></i><i data-c="#b5652b" style="background:#b5652b"></i><i data-c="#1f8a5b" style="background:#1f8a5b"></i><i data-c="#d64a6b" style="background:#d64a6b"></i><i data-c="#17150f" style="background:#17150f"></i></div></div>
<div><h6>Widgets</h6><div class="tg" id="tg"></div></div>
<a class="btn btn-ink" id="sd" href="mailto:netclicksbyari@gmail.com">Send me this dashboard</a></div>
<div class="dash" id="dash"><div class="dh"><b id="dn">Your Business</b><span>Live · sample data</span></div><div class="dg" id="dg"></div></div>
</div></section>{CTA}""", r"""
const W={
 leads:{t:'Leads this week',r:()=>`<div class="big" data-n="34">0</div><div class="sm">+18% vs last week</div><svg class="sp" viewBox="0 0 200 50" style="width:100%;margin-top:8px"><path pathLength="1" d="M0 40 L25 34 L50 38 L75 26 L100 30 L125 18 L150 22 L175 10 L200 6"/></svg>`},
 textback:{t:'Missed calls texted back',r:()=>`<div class="ring"><svg viewBox="0 0 84 84"><circle class="bg" cx="42" cy="42" r="36"/><circle class="fg" cx="42" cy="42" r="36" data-ring="1"/></svg><div><div class="big" style="font-size:2.4rem">12 / 12</div><div class="sm">answered in under 30 sec</div></div></div>`},
 booked:{t:'Booked this week',r:()=>`<div class="wk">${['M','T','W','T','F','S','S'].map((d,i)=>`<div class="${[0,1,3,4].includes(i)?'y':''}">${[0,1,3,4].includes(i)?['2','1','3','2'][[0,1,3,4].indexOf(i)]:d}</div>`).join('')}</div><div class="sm" style="margin-top:10px">8 jobs on the calendar</div>`},
 revenue:{t:'Revenue by week',wide:1,r:()=>`<div class="bars2">${[30,38,34,48,52,60,58,76].map(h=>`<i data-h="${h}"></i>`).join('')}</div><div class="sm" style="margin-top:8px">8 weeks · trending up</div>`},
 ads:{t:'Ad spend vs jobs',r:()=>`<svg class="sp" viewBox="0 0 220 80" style="width:100%"><path pathLength="1" d="M0 60 L40 54 L80 56 L120 40 L160 36 L220 22"/><path pathLength="1" d="M0 70 L40 66 L80 62 L120 58 L160 50 L220 46" style="stroke:#bbb;animation-delay:.3s"/></svg><div class="sm">Colour: jobs won. Grey: spend, paid only on results.</div>`},
 permits:{t:'Permit feed',wide:1,r:()=>['Glendale · Residential · $460K','Livingston · 6-unit · $1.11M','Ogden · Residential · $283K'].map(x=>`<div class="hb" style="grid-template-columns:1fr"><span>${x}</span></div>`).join('')+'<div class="sm">Addresses blurred until you sign</div>'},
 reviews:{t:'Reviews',r:()=>`<div class="big" style="color:#f2b01e">★★★★★</div><div class="sm">18 requests sent · 7 new 5-star</div>`},
 pipe:{t:'Pipeline',r:()=>[['New',90],['Contacted',70],['Quoted',45],['Won',22]].map(([a,v])=>`<div class="hb"><span>${a}</span><div><i data-w="${v}"></i></div><b>${v}</b></div>`).join('')},
};
const P={builder:['permits','leads','pipe','booked','revenue'],home:['leads','textback','reviews','booked','ads','revenue'],credit:['leads','textback','pipe','reviews']};
let on=['leads','textback','booked','revenue'],dg=document.getElementById('dg'),tg=document.getElementById('tg');
Object.entries(W).forEach(([k,v])=>{const b=document.createElement('button');b.textContent=v.t;b.dataset.k=k;b.onclick=()=>{on.includes(k)?on=on.filter(x=>x!==k):on.push(k);render()};tg.appendChild(b)});
function anim(){dg.querySelectorAll('[data-n]').forEach(e=>{const end=+e.dataset.n;let t0=null;const f=ts=>{t0??=ts;const p=Math.min(1,(ts-t0)/1100);e.textContent=Math.round(end*(1-Math.pow(1-p,3)));if(p<1)requestAnimationFrame(f)};requestAnimationFrame(f)});
 setTimeout(()=>{dg.querySelectorAll('[data-h]').forEach(e=>e.style.height=e.dataset.h+'%');dg.querySelectorAll('[data-w]').forEach(e=>e.style.width=e.dataset.w+'%');dg.querySelectorAll('[data-ring]').forEach(e=>e.style.strokeDashoffset=0)},60)}
let dragK=null;
function render(){tg.querySelectorAll('button').forEach(b=>b.classList.toggle('on',on.includes(b.dataset.k)));
 dg.innerHTML=on.length?on.map(k=>`<div class="wd ${W[k].wide?'wide':''}" draggable="true" data-k="${k}"><div class="ctl2"><button data-m="-1" title="Move up">↑</button><button data-m="1" title="Move down">↓</button><button data-m="x" title="Remove">×</button></div><h5>${W[k].t}</h5>${W[k].r()}</div>`).join(''):'<div class="empty" style="grid-column:1/-1">Pick a widget on the left.</div>';
 anim();sd.href='mailto:netclicksbyari@gmail.com?subject='+encodeURIComponent('My dashboard: '+bn.value)+'&body='+encodeURIComponent('Business: '+bn.value+'\n\nWidgets, in order:\n'+on.map(k=>'- '+W[k].t).join('\n')+'\n\nWhat I do:\n')}
dg.addEventListener('click',e=>{const b=e.target.closest('.ctl2 button');if(!b)return;const k=b.closest('.wd').dataset.k,i=on.indexOf(k);if(b.dataset.m==='x')on.splice(i,1);else{const j=i+ +b.dataset.m;if(j>=0&&j<on.length){[on[i],on[j]]=[on[j],on[i]]}}render()});
dg.addEventListener('dragstart',e=>{const w=e.target.closest('.wd');if(!w)return;dragK=w.dataset.k;w.classList.add('drag')});
dg.addEventListener('dragend',e=>{e.target.classList&&e.target.classList.remove('drag');render()});
dg.addEventListener('dragover',e=>{e.preventDefault();const w=e.target.closest('.wd');if(!w||!dragK||w.dataset.k===dragK)return;const a=on.indexOf(dragK),b=on.indexOf(w.dataset.k);on.splice(a,1);on.splice(b,0,dragK);const nodes=[...dg.children],m=nodes.find(n=>n.dataset.k===dragK);dg.insertBefore(m,a<b?w.nextSibling:w)});
document.querySelectorAll('.pre button').forEach(b=>b.onclick=()=>{on=[...P[b.dataset.p]];render()});
bn.oninput=()=>{dn.textContent=bn.value||'Your Business';render()};
document.querySelectorAll('#sw i').forEach(i=>i.onclick=()=>{document.querySelectorAll('#sw i').forEach(x=>x.classList.remove('on'));i.classList.add('on');document.getElementById('dash').style.setProperty('--a',i.dataset.c)});
render();""")

# ---------- onboarding v2: 6 steps + live plan panel (formula from FORMS-AND-PORTALS.md, outreach estimate) ----------
OB_CSS = """
.obw{display:grid;grid-template-columns:1.35fr 1fr;gap:22px;align-items:start;max-width:1080px;margin:0 auto}
@media(max-width:900px){.obw{grid-template-columns:1fr}}
.ob{background:#fff;border:1px solid var(--line);border-radius:28px;box-shadow:0 40px 80px -50px rgba(0,0,0,.4);overflow:hidden}
.ob-top{display:flex;justify-content:space-between;align-items:center;padding:16px 24px;border-bottom:1px solid var(--line);font-size:.85rem;color:var(--mute)}
.ob-prog{height:4px;background:var(--paper2)}.ob-prog i{display:block;height:100%;width:0;background:linear-gradient(90deg,var(--acc),var(--acc2));transition:width .5s cubic-bezier(.6,0,.2,1)}
.ob-body{position:relative;min-height:440px}
.q{position:absolute;inset:0;padding:30px 26px 24px;opacity:0;transform:translateX(40px);pointer-events:none;transition:opacity .4s,transform .4s cubic-bezier(.6,0,.2,1);overflow:auto}
.q.on{opacity:1;transform:none;pointer-events:auto}.q.out{transform:translateX(-40px)}
.q h2{font-size:clamp(1.5rem,3.2vw,2.1rem);line-height:1.1;margin-bottom:6px}.q .hint{color:var(--mute);margin-bottom:18px}
.opts{display:grid;grid-template-columns:1fr 1fr;gap:10px}@media(max-width:600px){.opts{grid-template-columns:1fr}}
.opt{display:flex;gap:12px;align-items:center;text-align:left;border:1.5px solid var(--line);background:var(--paper);border-radius:16px;padding:12px 14px;min-height:56px;font:inherit;cursor:pointer;transition:border-color .2s,transform .2s,background .2s;opacity:0;animation:optin .35s forwards}
.q.on .opt{animation-delay:calc(var(--k)*40ms)}@keyframes optin{from{opacity:0;transform:translateY(8px)}to{opacity:1;transform:none}}
.opt:hover{border-color:var(--ink);transform:translateY(-2px)}.opt b{display:grid;place-items:center;flex:0 0 28px;height:28px;border-radius:8px;background:#fff;border:1px solid var(--line);font-size:.8rem}
.opt.sel{background:var(--ink);color:#fff;border-color:var(--ink)}.opt.sel b{background:var(--acc);border-color:var(--acc);color:#fff}.opt small{display:block;opacity:.7;font-size:.8rem}
.fld{display:grid;gap:12px}.fld label{display:grid;gap:6px;font-size:.88rem;font-weight:600}.fld input{font:inherit;font-size:16px;padding:13px 14px;border:1.5px solid var(--line);border-radius:12px;background:var(--paper)}.fld input:focus{outline:none;border-color:var(--acc)}
.two2{display:grid;grid-template-columns:1fr 1fr;gap:12px}@media(max-width:600px){.two2{grid-template-columns:1fr}}
.ob-nav{display:flex;justify-content:space-between;align-items:center;padding:14px 24px;border-top:1px solid var(--line);background:#fff}
.ob-nav button{font:inherit;border:0;cursor:pointer;border-radius:999px;padding:13px 24px;font-weight:600;min-height:48px}.ob-back{background:none;color:var(--mute)}.ob-next{background:var(--ink);color:#fff}.ob-next:disabled{opacity:.3;cursor:default}
.ob-err{color:#c0392b;font-size:.85rem;flex:1;text-align:center}
.ob-alt{text-align:center;color:var(--mute);font-size:.88rem;padding:0 0 14px}
.obplan{position:sticky;top:90px;background:linear-gradient(160deg,#1d1a2e,#17150f);color:#fff;border-radius:28px;padding:22px;min-height:300px;box-shadow:0 40px 80px -40px rgba(23,21,15,.7);overflow:hidden}
.obplan h3{font-size:1.15rem;margin:0 0 2px}.obplan>small{color:rgba(255,255,255,.6)}
.pl-items{display:grid;gap:8px;margin:16px 0;min-height:120px}
.pl-it{display:flex;gap:12px;align-items:center;background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.1);border-radius:16px;padding:8px 12px 8px 8px;animation:plin .5s cubic-bezier(.2,.9,.3,1.3)}
.pl-it img{width:54px;height:54px;flex:0 0 54px;filter:drop-shadow(0 8px 10px rgba(0,0,0,.35))}.pl-it b{display:block;font-size:.95rem}.pl-it span{font-size:.78rem;color:rgba(255,255,255,.65)}
@keyframes plin{from{opacity:0;transform:translateY(14px) scale(.94)}}
.pl-empty{color:rgba(255,255,255,.45);font-size:.9rem;padding:20px 4px}
.pl-price{border-top:1px solid rgba(255,255,255,.12);padding-top:12px;font-size:.85rem;color:rgba(255,255,255,.65)}.pl-price strong{display:block;color:#fff;font-size:1.05rem;margin-top:2px}
@media(max-width:900px){.obplan{position:sticky;top:70px;z-index:6;order:-1;min-height:0;padding:10px 14px;border-radius:18px;display:flex;align-items:center;gap:10px}.obplan h3{font-size:.95rem;white-space:nowrap}.obplan>small,.pl-price,.pl-empty{display:none}.pl-items{display:flex;gap:4px;margin:0;min-height:40px;overflow:auto}.pl-it{padding:0;background:none;border:0}.pl-it div{display:none}.pl-it img{width:40px;height:40px;flex-basis:40px}}
.recs{display:grid;gap:10px;margin:16px 0}
.done-ck{width:76px;height:76px;margin:6px auto 14px;display:block}.done-ck circle,.done-ck path{fill:none;stroke:var(--green);stroke-width:4;stroke-dasharray:1;stroke-dashoffset:1;animation:drw 1s forwards}.done-ck path{animation-delay:.5s}
@keyframes drw{to{stroke-dashoffset:0}}
@media(prefers-reduced-motion:reduce){.q,.opt,.pl-it{transition:none!important;animation:none!important;opacity:1}}
"""
EXTRA += OB_CSS
OB_JS = r"""
const I=n=>`img/ob/${n}.webp`;
const ITEMS={
 site:['site','A website that books jobs','Fast, mobile-first, 24/7 chat assistant'],
 permit:['house','Permit Watch','New permits in your area, every week'],
 credit:['postcard','Credit Watch','Public-record signals to mail and a branded page'],
 mail:['postcard','Direct mail','Postcards with a QR code that tracks scans'],
 text:['phone','Missed-call text-back','Every missed call gets a text in seconds'],
 review:['star','Review engine','Asks happy customers at the right moment'],
 book:['calendar','Booking and follow-up','Quotes don’t go cold, jobs land on your calendar'],
};
const Q=[
 {k:'Business type',t:'What kind of business do you run?',h:'So we know which playbook fits.',o:[['Builder or contractor','Homes, renos, infill, commercial',['permit']],['Home services trade','Roofing, HVAC, landscaping, cleaning',['mail']],['Credit or financial services','Credit repair, mortgage, insurance',['credit']],['Other service business','Something else',[]]]},
 {k:'Main goal',t:'What do you need most?',h:'Pick all that apply.',m:1,o:[['More booked jobs','',['book']],['A website that converts','',['site']],['Every call and text answered','',['text']],['More 5-star reviews','',['review']]]},
 {k:'Average job value',t:'What is a typical job worth?',h:'This decides how we get paid.',o:[['Under $1,000'],['$1,000 to $5,000'],['$5,000 to $25,000'],['$25,000+']]},
 {k:'Biggest blocker',t:'What holds growth back most?',h:'Be honest. This is where we start.',o:[['Not enough leads','',['mail']],['Leads don’t close','',['book']],['I can’t answer fast enough','',['text']],['My site is outdated or missing','',['site']]]},
 {k:'Timeline',t:'When do you want to start?',h:'',o:[['Ready now'],['Within a month'],['Just exploring']]},
 {k:'_contact',t:'Where should Ari send your plan?',h:'Calls happen on weekends. You’ll hear back within 2 days.',f:[['name','Your name','text',1],['business','Business name','text',1],['phone','Phone','tel',0],['email','Email','email',0],['Where you work','City, state or province','text',1],['Website','yourbusiness.com','text',0]]},
];
const A={},picks={},body=document.querySelector('.ob-body'),bar=document.querySelector('.ob-prog i'),cnt=document.querySelector('.ob-count'),next=document.querySelector('.ob-next'),back=document.querySelector('.ob-back'),err=document.querySelector('.ob-err'),pl=document.querySelector('.pl-items'),pr=document.querySelector('.pl-price strong');let i=0;
body.innerHTML=Q.map((q,n)=>`<div class="q" data-n="${n}"><h2>${q.t}</h2><p class="hint">${q.h}</p>`+(q.o?`<div class="opts">${q.o.map((o,j)=>`<button class="opt" style="--k:${j}" data-j="${j}" data-v="${o[0]}"><b>${String.fromCharCode(65+j)}</b><span>${o[0]}${o[1]?`<small>${o[1]}</small>`:''}</span></button>`).join('')}</div>`:`<div class="fld"><div class="two2">${q.f.map(f=>`<label>${f[1]}${f[3]?'':' <span style="font-weight:400;color:var(--mute)">(optional)</span>'}<input name="${f[0]}" type="${f[2]}" ${f[2]==='tel'?'autocomplete="tel"':''}></label>`).join('')}</div><p class="hint" style="margin:0">Phone or email, at least one.</p><input name="company_fax" tabindex="-1" autocomplete="off" style="position:absolute;left:-9999px"></div>`)+`</div>`).join('')+`<div class="q" data-n="${Q.length}" id="res"></div>`;
const qs=[...body.querySelectorAll('.q')];
function plan(){const set=new Set();Q.forEach((q,n)=>{if(!q.o)return;(picks[n]||[]).forEach(j=>(q.o[j][2]||[]).forEach(x=>set.add(x)))});if(set.size&&!set.has('site')&&((A['Business type']||[])[0]==='Other service business'))set.add('site');return [...set].slice(0,5)}
function price(){const v=(A['Average job value']||[''])[0],t=(A['Business type']||[''])[0];
 if((v==='$5,000 to $25,000'||v==='$25,000+')&&t==='Builder or contractor')return '$1,500 setup + 7.5% of jobs you close. Money back if you work every lead and don’t earn it back in 90 days.';
 if(v==='$5,000 to $25,000'||v==='$25,000+')return 'Results-based: we earn when you earn. Exact split set on your call.';
 if(!v)return 'Pick a job value to see how we’d charge.';return 'Fixed price, quoted after your free audit. No long contract.'}
let shown=[];function draw(){const p=plan();if(p.join()===shown.join()){pr.textContent=price();return}
 pl.innerHTML=p.length?p.map(k=>{const it=ITEMS[k];return `<div class="pl-it"><img src="${I(it[0])}" alt="" width="54" height="54"><div><b>${it[1]}</b><span>${it[2]}</span></div></div>`}).join(''):'<div class="pl-empty">Answer a question and your plan builds here.</div>';shown=p;pr.textContent=price()}
function valid(){const q=Q[i];if(!q)return true;if(q.o)return (A[q.k]||[]).length>0;const el=qs[i],v=n=>el.querySelector(`[name="${n}"]`).value.trim();return v('name')&&v('business')&&v('Where you work')&&(v('phone')||/\S+@\S+\.\S+/.test(v('email')))}
function show(n){qs.forEach((q,k)=>{q.classList.toggle('on',k===n);q.classList.toggle('out',k<n)});i=n;bar.style.width=(n/Q.length*100)+'%';cnt.textContent=n<Q.length?`Step ${n+1} of ${Q.length}`:'Done';back.style.visibility=n>0&&n<Q.length?'visible':'hidden';document.querySelector('.ob-nav').style.display=n<Q.length?'':'none';next.textContent=n===Q.length-1?'Send my plan →':'Next →';next.disabled=!valid();err.textContent='';const f=qs[n].querySelector('input');if(f&&innerWidth>900)setTimeout(()=>f.focus(),300)}
body.addEventListener('click',e=>{const b=e.target.closest('.opt');if(!b)return;const q=Q[i];if(q.m){b.classList.toggle('sel')}else{qs[i].querySelectorAll('.opt').forEach(x=>x.classList.toggle('sel',x===b))}
 const sel=[...qs[i].querySelectorAll('.opt.sel')];A[q.k]=sel.map(x=>x.dataset.v);picks[i]=sel.map(x=>+x.dataset.j);draw();next.disabled=!valid();if(!q.m)setTimeout(go,300)});
body.addEventListener('input',()=>next.disabled=!valid());
body.addEventListener('keydown',e=>{if(e.key==='Enter'){e.preventDefault();if(valid())go()}});
document.addEventListener('keydown',e=>{const q=Q[i];if(!q||!q.o||/INPUT|TEXTAREA/.test(e.target.tagName))return;const b=qs[i].querySelectorAll('.opt')[e.key.toUpperCase().charCodeAt(0)-65];if(e.key.length===1&&b)b.click()});
async function go(){if(!valid()){err.textContent='Fill in the required fields.';return}
 if(i<Q.length-1){show(i+1);return}
 const el=qs[i],val=n=>el.querySelector(`[name="${n}"]`).value.trim();A['Where you work']=val('Where you work');A['Website']=val('Website');
 const p=plan().map(k=>ITEMS[k][1]);next.disabled=true;next.textContent='Sending…';
 const payload={name:val('name'),business:val('business'),phone:val('phone'),email:val('email'),company_fax:val('company_fax'),answers:A,recommendation:p.join(', ')+' | '+price()};
 try{const r=await fetch('https://superagent-bd01ce0e.base44.app/functions/siteLead',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(payload)});const j=await r.json();if(!r.ok)throw new Error(j.error||'x')}
 catch(e){next.disabled=false;next.textContent='Try again →';err.innerHTML='That didn’t send. Email <a href="mailto:netclicksbyari@gmail.com">netclicksbyari@gmail.com</a>.';return}
 document.getElementById('res').innerHTML=`<svg class="done-ck" viewBox="0 0 84 84"><circle cx="42" cy="42" r="38" pathLength="1"/><path d="M26 43l11 11 21-23" pathLength="1"/></svg><h2 style="text-align:center">Thanks, ${payload.name.split(' ')[0]}. Your plan is in.</h2><p class="hint" style="text-align:center">Ari will look at your business and confirm it on a quick weekend call. You’ll hear back within 2 days at ${payload.phone||payload.email}.</p>`;
 document.querySelector('.obplan h3').textContent='Your plan, saved';show(Q.length)}
next.onclick=go;back.onclick=()=>show(Math.max(0,i-1));draw();show(0);
"""
page('apply.html', 'Apply | NetClicks by Ari', 'Six quick questions. Watch your plan build as you answer, then get a free weekend call.', """
<section class="phero" style="text-align:center;padding-bottom:18px"><div class="wrap"><div class="eyebrow">Apply</div><h1 style="margin:10px auto 0">See if we're <em>a fit.</em></h1><p style="color:var(--mute);max-width:48ch;margin:14px auto 0">Six questions, about 60 seconds. Your plan builds on the right as you answer.</p></div></section>
<section style="padding-top:0"><div class="wrap"><div class="obw"><div class="ob"><div class="ob-top"><span>NetClicks onboarding</span><span class="ob-count" aria-live="polite">Step 1 of 6</span></div><div class="ob-prog"><i></i></div><div class="ob-body"></div>
<div class="ob-nav"><button class="ob-back">← Back</button><div class="ob-err" aria-live="polite"></div><button class="ob-next" disabled>Next →</button></div><p class="ob-alt">Rather just talk? Email <a href="mailto:netclicksbyari@gmail.com">netclicksbyari@gmail.com</a></p></div>
<aside class="obplan" aria-live="polite"><h3>Your plan</h3><small>Builds as you answer</small><div class="pl-items"></div><div class="pl-price">How we’d charge<strong></strong></div></aside></div></div></section>""", OB_JS)

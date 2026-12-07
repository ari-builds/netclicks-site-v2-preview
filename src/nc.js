
// before/after loop
const S=[s0,s1,s2].map(id=>id),cur=document.getElementById('cur'),upg=document.getElementById('upg'),scr=document.getElementById('screen'),pb=document.getElementById('pb'),logs=[...document.querySelectorAll('#log div')],url=document.getElementById('url');
const wait=ms=>new Promise(r=>setTimeout(r,ms));
function show(i){S.forEach((s,j)=>s.classList.toggle('on',i===j))}
async function loop(){while(true){
show(0);upg.classList.remove('hide');url.textContent='blumerhomes.ca';cur.style.left='82%';cur.style.top='78%';logs.forEach(l=>l.classList.remove('in'));pb.style.transition='none';pb.style.width='0';
await wait(1400);cur.style.left='31%';cur.style.top='22%';await wait(1200);cur.style.left='51%';cur.style.top='86%';await wait(1300);
upg.classList.add('press');const r=document.createElement('div');r.className='ripple';r.style.left='calc(51% - 5px)';r.style.top='calc(88% - 5px)';scr.appendChild(r);setTimeout(()=>r.remove(),800);
await wait(220);upg.classList.remove('press');upg.classList.add('hide');show(1);
await wait(50);pb.style.transition='width 4.2s linear';pb.style.width='100%';
for(const l of logs){await wait(580);l.classList.add('in')}
await wait(300);show(2);url.textContent='blumerhomes.ca  ·  new';cur.style.left='88%';cur.style.top='90%';await wait(4600)}}
loop();
// ask the numbers typing
let tmr;document.querySelectorAll('#qs button').forEach(b=>b.onclick=()=>{document.querySelectorAll('#qs button').forEach(x=>x.classList.remove('on'));b.classList.add('on');clearInterval(tmr);
const txt=b.dataset.a,ans=document.getElementById('ans');let i=0;
const hl=s=>s.replace(/(\d[\d,]*\+?|\$0|nothing|Month to month|in writing|own the domain)/g,'<mark>$1</mark>');
tmr=setInterval(()=>{i+=2;ans.innerHTML=hl(txt.slice(0,i))+'<span class="caret"></span>';if(i>=txt.length)clearInterval(tmr)},18)});
// apply funnel
const picks=[];document.querySelectorAll('.opts').forEach(g=>g.querySelectorAll('.opt').forEach(o=>o.onclick=()=>{g.querySelectorAll('.opt').forEach(x=>x.classList.remove('on'));o.classList.add('on');picks[g.dataset.step-1]=o.textContent;
setTimeout(()=>{if(g.dataset.step==='1'){a1.style.display='none';a2.classList.add('on')}else{a2.classList.remove('on');a3.classList.add('on');
document.getElementById('book').href='https://cal.com/netclicksbyari?notes='+encodeURIComponent(picks.join(' / '))}},250)}));

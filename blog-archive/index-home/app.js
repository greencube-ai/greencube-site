{
const D=window.INDEX,$=i=>document.getElementById(i);
const esc=s=>String(s==null?'':s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const TOP=D.mod.filter(m=>m.q.all).sort((a,b)=>a.q.all-b.q.all);
/* name, what it is, how to say it in a sentence */
/* the six public tests behind the score, then everything else a model can be sorted by */
const SK={sci:0,math:1,know:2,cod:3,tool:4,inst:5};
const TEST={all:['Overall score','Score: the share of questions a model gets right, averaged over six public tests.','all-round use'],sci:['Science','GPQA Diamond, hard science questions.','science'],math:['Maths','OTIS Mock AIME, competition maths.','maths'],know:['General knowledge','MMLU-Pro, questions from 14 subjects.','general knowledge'],cod:['Coding','SWE-bench Verified, fixing real bugs.','coding'],tool:['Using tools','BFCL, calling the right tool the right way.','using tools'],inst:['Following instructions','IFBench, doing exactly what was asked.','following instructions'],eu:['European languages','Rank on EuroEval, set tests across European languages.','European languages'],fact:['Fewest made-up facts','Rank on Vectara: how often a summary says something the text did not.','fewest made-up facts'],own:['Our blind test','Rank in our blind test: 30 new questions, names hidden.','our blind test'],chat:['Votes: chat','Votes, not a test: on Arena people pick the answer they like more.','votes on chat'],code:['Votes: coding','Votes, not a test: Arena, coding questions.','votes on coding'],es:['Votes: Spanish','Votes, not a test: Arena, chats in Spanish.','votes on Spanish'],de:['Votes: German','Votes, not a test: Arena, chats in German.','votes on German'],fr:['Votes: French','Votes, not a test: Arena, chats in French.','votes on French']},VOTE=['chat','code','es','de','fr'];
const KN=[['Graphics cards','#E8743B'],['Macs','#3F78E0'],['Laptops, mini PCs and no card','#1F9E84'],['Several cards or linked computers','#7A4FD0']];
/* one colour per maker, the same in every chart */
const pcT=x=>Math.round(x)+'%',MK={Alibaba:'#E8743B',Google:'#3F78E0',Mistral:'#C08600',DeepSeek:'#7A4FD0',NVIDIA:'#2A9D86','Moonshot AI':'#B8327A','Z.ai':'#6E9418','Thinking Machines':'#E0559B'},mc=m=>MK[m.m]||'#A79F8A';
/* how a speed feels: slower than you read, keeps up, runs well, very fast */
const FEEL=[[5,'#D94F3D','Slower than you read'],[10,'#DFA016','Keeps up'],[50,'#2E93C9','Runs well'],[1e9,'#7A4FD0','Very fast']],feel=t=>FEEL.find(f=>t<f[0])[1];
const PAIR=['RTX 4060','RTX 3060','RTX 5070 Ti','RTX 4090','RTX 5090','RTX 4060 Laptop','Intel Core Ultra laptop','Apple M4','Apple M5 Max','AMD Ryzen AI Max+ (Radeon 8060S)','NVIDIA DGX Spark','2x NVIDIA DGX Spark','Apple M5 Ultra'],COMMON=['RTX 4060','RTX 3060','RTX 5060 Ti','RTX 5070','RTX 5070 Ti','RTX 4090','RTX 5090','RTX 4060 Laptop','Apple M4','Apple M4 Pro','Apple M5','Apple M5 Max','AMD Ryzen AI Max+ (Radeon 8060S)','Intel Core Ultra laptop','2x RTX 3090','RTX PRO 6000','NVIDIA DGX Spark','2x NVIDIA DGX Spark','Apple M5 Ultra'];
const MULTI=d=>d.k==='several cards'||d.k==='linked computers',kOf=d=>MULTI(d)?3:d.k==='PC card'||d.k==='workstation card'?0:d.k==='Mac'?1:2,own=d=>d.k==='Mac'||d.k==='mini PC'||d.k==='linked computers',memW=d=>own(d)||d.k==='phone'?'memory':'RAM',nm=d=>(d.a?d.a+' ':'')+d.s;
const S={dev:'RTX 3060',ram:32,test:'all',tab:'b',sort:'rank',q:'',open:'',all:false,mod:'',off:new Set(),allBars:false,card:0,sk:'all',allTop:false,w:0,lg:'en',hm:0,allPairs:false,pick:'',g:(D.big.find(b=>b.r.length>8)||D.big[0]).k,gAll:false,om:D.ours[0].m};
D.dev.forEach((d,i)=>d.i=i);
/* models no home app opens: no 4-bit file, so no memory, speed or score. m.run says what they run on */
const MORE=D.more||[],ALL=[...D.mod,...MORE];
const dev=n=>D.dev.find(d=>d.n===n),mod=k=>ALL.find(m=>m.k===k);
const f1=t=>t<10?String(Math.round(t*10)/10):String(Math.round(t)),th=n=>Math.round(n).toLocaleString('en-US');
const pos=t=>Math.max(0,Math.min(100,100*Math.log(t/2.5)/Math.log(450/2.5)));
const tname=t=>TEST[t][2],DEF=D.mod.find(m=>m.n==='Qwen3.5 9B').k;S.mod=DEF;
const mon=s=>{const[a,b]=s.split('-');return['January','February','March','April','May','June','July','August','September','October','November','December'][b-1]+' '+a};
const RM=matchMedia('(prefers-reduced-motion:reduce)').matches;

/* Does it fit: 4-bit file plus 1 GB, against the card, then card plus RAM minus 6 GB for Windows. A Mac or mini PC gives a model three quarters of its memory, over 90% from 96 GB up. A phone about half. */
const share=(d,ram)=>ram*(d.k==='phone'?.5:ram/(d.c0||1)>=96?.93:.75);
function fit(m,d,ram=S.ram){const need=m.g+1;
 if(d.v){if(need<=d.v)return{s:2,t:'all on the card'};if(need<=d.v+ram-6)return{s:1,t:`${Math.max(1,Math.round(m.g-d.v))} of it in RAM`};return{s:0,t:'too big'}}
 const cap=d.k==='phone'||own(d)?share(d,ram):ram-3.5;return need<=cap?{s:2,t:'fits'}:{s:0,t:'too big'}}
/* two boxes on a PC with a card, the card's memory and the RAM Windows leaves free, each filled as far as the model fills it; one box on everything else */
function meter(m,d){const box=(x,cap,c)=>{const w=Math.max(0,Math.min(100,100*x/cap));return`<div class="box ${c}">${w?`<i class="${w>=99?'full':''}" style="width:${Math.max(6,w).toFixed(1)}%"></i>`:''}</div>`};
 return`<div class="mem">${d.v?box(m.g,d.v,'')+box(fit(m,d).s===1?Math.max(1,m.g-d.v):0,S.ram-6,'rm'):box(m.g,S.ram,'')}</div>`}
/* measured speed, or a worked-out one (x:1) where nobody has timed this pair: two numbers per model, one per computer, and how fast its memory is */
const EST=['PC card','workstation card','several cards','laptop','Mac','mini PC','built-in graphics','no graphics card'],SPREAD={'PC card':1.3,'workstation card':1.3,'several cards':1.45,laptop:1.45,Mac:1.35,'mini PC':1.4,'built-in graphics':1.45,'no graphics card':1.5};
const est=(m,d)=>m.m0!=null&&EST.includes(d.k)&&m.g>=.5&&m.g+1<=(d.v||(own(d)?share(d,Math.max(...d.r)):60))?Math.exp(d.x0+m.m0+m.m1*Math.log(d.b/300)+(MULTI(d)?m.m2:0)):0;
/* too big for the card, so part of it sits in RAM. Models that use a small part of themselves at a time: the middle of what people get on other cards. It's the same from the slowest card timed that way up to an RTX 5080, so only a card slower than that one gets less, by as much as it is slower, and a laptop less again, by what the laptops timed that way lose. The rest: only when it nearly fits, from cards with as much memory, and never faster than this card's memory can deliver */
const mid=a=>a.length?a.sort((x,y)=>x-y)[a.length>>1]:0,
 SHARED=D.dev.flatMap(d=>d.v&&/^(PC card|laptop)$/.test(d.k)?D.mod.filter(m=>m.sp&&m.v[d.n]&&m.g+1>d.v).map(m=>({d,r:m.v[d.n].t/m.sp})):[]),
 SLOW=Math.min(...SHARED.filter(o=>o.d.k==='PC card').map(o=>o.d.x0)),
 /* one or two slow tests don't make a card slow: with fewer than three it counts as at least the middle of its maker's cards with memory about as fast */
 maker=d=>/^(RX|Radeon|Instinct)/.test(d.s)?'AMD':/^Arc/.test(d.s)?'Intel':'NVIDIA',
 pace=d=>d.nt>=3?d.x0:Math.max(d.x0,mid(D.dev.filter(c=>c.v&&!MULTI(c)&&c.k===d.k&&maker(c)===maker(d)&&Math.abs(c.b/d.b-1)<=.15).map(c=>c.x0))),
 slower=d=>Math.min(1,Math.exp(pace(d)-SLOW)),
 LAP=Math.min(1,mid(SHARED.filter(o=>o.d.k==='laptop').map(o=>o.r/slower(o.d)))||1),
 spill=(m,d)=>m.m0==null||!d.v||MULTI(d)||m.g+1<=d.v?0:m.sp?(d.v>=6?m.sp*slower(d)*(d.k==='laptop'?LAP:1):0):d.k!=='PC card'||d.b<250?0:m.g+1<=d.v*1.15?Math.min(mid(D.dev.filter(c=>c.k==='PC card'&&c.v===d.v&&m.v[c.n]).map(c=>m.v[c.n].t)),m.moe?1e9:d.b/m.g):0,
 /* linked computers: if one of them can hold it, it runs on that one */
 alone=(m,d)=>{if(d.k!=='linked computers')return 0;const o=D.dev.find(x=>x.n===d.n.replace(/^\d+x /,''));return o&&m.g+1<=share(o,d.r0/d.c0)?(m.v[o.n]||{}).t||est(m,o):0};
for(const m of D.mod)m.e=D.dev.map(d=>m.v[d.n]?0:est(m,d)||spill(m,d)||alone(m,d));
/* too big for the card: an estimate is never faster than the best test on a card with as much memory that is at least as fast, nor than any test on a card that is no smaller and no slower. Of those last ones, a test more than a quarter under what the model usually does doesn't count: something else held that PC back */
for(const m of D.mod)m.e=m.e.map((t,i)=>{const d=D.dev[i];if(!t||!d.v||MULTI(d)||m.g+1<=d.v)return t;
 const C=D.dev.filter(c=>c.k==='PC card'&&c.v>=d.v&&c.b>=d.b&&m.v[c.n]),same=C.filter(c=>c.v===d.v).map(c=>m.v[c.n].t);
 return Math.min(t,same.length?Math.max(...same):t,...C.map(c=>m.v[c.n].t).filter(x=>m.sp&&x>=m.sp*.75))});
/* same size and build: an estimate is never faster than what such a model was timed at on that computer */
const twins=m=>D.mod.filter(o=>o!==m&&o.moe===m.moe&&Math.abs(o.par/m.par-1)<.01&&Math.abs(o.g/m.g-1)<.06);
for(const m of D.mod){const T=twins(m);m.e=m.e.map((t,i)=>{const c=t&&Math.max(0,...T.map(o=>(o.v[D.dev[i].n]||{}).t||0));return c?Math.min(t,c):t})}
/* the same when a model that works in small parts is too big for the card: never faster than the best test there of models that need as much memory, one of them quicker by design */
for(const m of D.mod)if(m.sp){const T=D.mod.filter(o=>o!==m&&o.moe&&Math.abs(o.g/m.g-1)<.06);m.e=m.e.map((t,i)=>{const d=D.dev[i];if(!t||!d.v||m.g+1<=d.v)return t;const Q=T.filter(o=>o.v[d.n]);return Q.some(o=>o.m0>=m.m0)?Math.min(t,Math.max(...Q.map(o=>o.v[d.n].t))):t})}
const spills=(m,d)=>!!d.v&&m.g+1>d.v;
const spd=(m,d)=>m.v[d.n]?{t:m.v[d.n].t,n:m.v[d.n].n,x:0}:m.e[d.i]?{t:m.e[d.i],n:0,x:1}:null;
const band=(m,d)=>spills(m,d)&&m.sp?1.9:Math.max(m.nt?1.6:1,(SPREAD[d.k]||1.5)*(d.nt?1:1.15));
/* by score; a model with an early score stands where its score puts it, one that only its maker has tested stands below them */
const rank=m=>S.test==='all'?(m.s.all!=null?200-m.s.all+(m.own1?500:0):9999):S.test in SK?(m.t?200-m.t[SK[S.test]]+(100-m.s.all)/1e3+(m.own1?500:0):9999):m.q[S.test]||9999;
const says=(m,q)=>(m.n+' '+m.m+' '+m.id).toLowerCase().includes(q);
/* newest first, or the one the visitor picked */
const special=()=>{const q=S.q.trim().toLowerCase();return MORE.filter(m=>!q||says(m,q)).sort((x,y)=>(y.k===S.pick)-(x.k===S.pick)||y.d.localeCompare(x.d)||x.n.localeCompare(y.n))};
function list(tab){const d=dev(S.dev),q=S.q.trim().toLowerCase();
 let a=D.mod.filter(m=>tab==='a'?m.v[S.dev]:fit(m,d).s>0);
 if(q)a=a.filter(m=>says(m,q));
 const sp=m=>(spd(m,d)||{}).t||0;
 const un=m=>spd(m,d)?0:1;
 const top=S.pick||(S.sort==='rank'&&!q&&best?best.m.k:''),pin=m=>m.k===top?0:1;
 return a.sort((x,y)=>pin(x)-pin(y)||({rank:(x,y)=>rank(x)-rank(y)||un(x)-un(y)||y.pop-x.pop,fast:(x,y)=>sp(y)-sp(x)||rank(x)-rank(y),small:(x,y)=>x.g-y.g,new:(x,y)=>y.d.localeCompare(x.d)})[S.sort](x,y))}
/* runs well: tested at 10 tokens a second or more, or worked out with even the low end above 10 */
const well=p=>p.t>=10&&(!p.x||p.t/p.b>=10);
/* how good a model is, 0 to 1, read carefully: a score with few tests behind it counts a little less. Votes only have a rank */
const BEST=Math.max(...D.mod.filter(m=>m.q.own).map(m=>m.s.own));
const good=(m,u)=>u==='all'?(m.s.all-m.se)/100:u in SK?(m.t[SK[u]]-(m.tr[SK[u]]?1:m.se*1.3))/100:u==='own'?m.s.own/BEST:u==='fact'?Math.max(0,1-m.h/25):u==='eu'?Math.max(0,(4.6-m.s.eu)/3):1-(m.q[u]-1)/D.meta.nq[u];
/* first the models that run well. If all of those are weak, the ones that at least keep up with your reading. A slower one only when nothing keeps up */
const keeps=p=>p.t>=5&&(!p.x||p.t/p.b>=5);
/* the models worth choosing between on one computer, smartest first, each next one clearly faster. For one skill, that skill counts double and the overall score the rest, and a model far behind the best one here never gets in. Nor does one over a year old, unless nothing newer comes close */
const GAP=20,YEAR=(d=>`${d.slice(0,4)-1}${d.slice(4)}`)(D.mod.reduce((a,m)=>m.d>a?m.d:a,''));
function line(d,ram,u){const a=D.mod.filter(m=>m.q[u]&&m.s.all!=null&&fit(m,d,ram).s>0).map(m=>{const x=spd(m,d);return x&&!(x.x&&m.nt)?{m,s:m.s.all,u:u==='all'?good(m,u):(2*good(m,u)+m.s.all/100)/3,t:x.t,x:x.x,b:band(m,d),use:u}:null}).filter(Boolean),r=[a.filter(well),a.filter(keeps),a.filter(p=>p.t>=5)],l=r.find(r=>r.some(p=>p.s>=55))||r.find(r=>r.some(p=>p.s>=45))||(r[2].length?r[2]:a);
 const best=a=>Math.max(...a.map(p=>p.s)),now=l.filter(p=>p.m.d>=YEAR),all=u==='all'?null:line(d,ram,'all');
 /* made-up facts and languages have shorter lists: when those only hold old or weak models for this computer, the best all-round ones are the better advice */
 if(all&&all.length&&(!now.length||best(now)<best(all)-GAP))return all;
 const top=Math.max(best(l),all&&all.length?best(all):0),L=now.length&&(all||best(now)>=top-10)?now:l,low=Math.min(best(L),Math.max(Math.min(45,top),top-GAP)),out=[];
 for(const p of L.filter(p=>p.s>=low).sort((x,y)=>y.u-x.u||y.t-x.t))if(!out.length||p.t>=out[out.length-1].t*1.08)out.push(p);return out}
/* w: 0 is the smartest of them, 1 the fastest */
const choose=(d,ram,u,w)=>{const l=line(d,ram,u);return l[Math.round(w*(l.length-1))]};
const auto=()=>{const d=dev(S.dev);return choose(d,S.ram,S.test,0)||choose(d,S.ram,'all',0)};
const rated=(m,u,b=1)=>{const o=b?['<b>','</b>']:['',''];return u==='all'?`gets ${o[0]}${pcT(m.s.all)}${o[1]} of test questions right`:u in SK?`gets ${m.tr[SK[u]]?'':'about '}${o[0]}${m.t[SK[u]]}%${o[1]} right in ${tname(u)}`:`is ${o[0]}#${m.q[u]} of ${D.meta.nq[u]}${o[1]} for ${tname(u)}`};

let tm=0;
function hero(){const d=dev(S.dev),say=t=>{cancelAnimationFrame(tm);$('ghost').textContent=$('live').textContent=t;$('bub').classList.add('done','mute');$('bubFt').textContent=''};
 $('devName').textContent=(S.dev===S.my?'your '+d.s:nm(d))+'?';$('ramName').textContent=S.ram+' GB of '+memW(d);
 const b=auto(),p=S.pick&&mod(S.pick),ab=q=>(q.x?'about ':'')+f1(q.t);$('pickName').textContent=p?p.n:b?b.m.n:'no model yet';$('pick').options[0].textContent=b?`${b.m.n}, ${b.use==='all'?'the best one here':'first here for '+tname(b.use)}`:'No model yet';
 if(p&&p.run){$('ans').innerHTML=`<b>${esc(p.n)}</b> doesn’t open in the usual apps. ${esc(p.run)}<small>${b?`${esc(b.m.n)} runs well here: it gets ${pcT(b.s)} of test questions right and writes ${ab(b)} tokens a second.`:''}</small>`;say(`${p.n} needs special software. I can’t type for it.`);return}
 if(p){const x=spd(p,d),f=fit(p,d),sc=p.s.all,better=!!p.q.all&&b&&b.s>sc,tail=b&&b.m!==p?`${esc(b.m.n)} ${better?'does better here':'runs well here'}: it gets ${pcT(b.s)} and writes ${ab(b)} a second.`:b?b.use==='all'?'Nothing that runs well here scores higher.':`Nothing that runs well here does better in ${tname(b.use)}.`:'',rate=sc==null?'':`${p.own1?'In its maker’s own tests it gets':'It gets'} ${p.early?'about ':''}<b>${pcT(sc)}</b> of ${p.own1?'the':'test'} questions right.`;
  if(!f.s){$('ans').innerHTML=`<b>${esc(p.n)}</b> is too big for this computer. It needs about ${th(Math.ceil(p.g+1))} GB. ${rate}<small>${tail}</small>`;say(`I can’t even open ${p.n} here. Pick more memory or a smaller model.`);return}
  if(!x){$('ans').innerHTML=`<b>${esc(p.n)}</b> fits this computer. ${rate} No speed test here yet.<small>${tail}</small>`;say(`${p.n} fits here. Timed it yourself? Send us your speed and I will type it.`);return}
  $('ans').innerHTML=`<b>${esc(p.n)}</b> writes ${x.x?'about ':''}<b>${f1(x.t)} tokens a second</b> on it. ${rate}<small>${tail}</small>`;play(p,x,d);return}
 if(!b){$('ans').textContent='No model with a score and a speed fits in that much memory.';say('Pick a little more memory and I will show you.');return}
 const q=choose(d,S.ram,b.use,.5),more=q&&q.m!==b.m&&q.t>b.t*1.25?` For more speed, ${esc(q.m.n)} writes ${ab(q)} a second and gets ${pcT(q.s)}.`:'';
 $('ans').innerHTML=`<b>${esc(b.m.n)}</b> ${rated(b.m,b.use)} and writes ${b.x?'about ':''}<b>${f1(b.t)} tokens a second</b> on it.<small>${b.t<5?'Slower than you read.':b.t<10?'It keeps up with your reading.':b.use==='all'?'It is the best model that runs well here.':`Nothing that runs well here does better in ${tname(b.use)}.`}${more}</small>`;
 play(b.m,b,d)}

/* the turtle types at the measured speed: one token per step */
const dur=s=>s<90?Math.round(s)+' seconds':(s/60).toFixed(s<600?1:0).replace('.0','')+' minutes';
function play(m,v,d){cancelAnimationFrame(tm);$('bub').classList.remove('mute');const r=v.t/5,
 txt=`This is ${m.n} on ${nm(d)}: ${v.x?'about ':''}${f1(v.t)} tokens a second. `+(r>=2.5?'You read about 5 a second, so I finish long before you do.':r>=1.2?'You read about 5 a second, so I stay just ahead of you.':'You read about 5 a second, so you would be waiting for me.')+` A full page of text takes me about ${dur(667/v.t)}.`;
 $('ghost').textContent=txt;$('bubFt').textContent=`${v.x?'about ':''}${f1(v.t)} tokens a second`;$('bub').style.setProperty('--c',feel(v.t));
 const tok=txt.match(/\s?[^\s]{1,7}/g),live=$('live'),bub=$('bub'),end=()=>{bub.classList.add('done');$('bubFt').textContent=`${tok.length} tokens in ${(tok.length/v.t).toFixed(1)} seconds`};
 if(RM){live.textContent=txt;end();return}
 bub.classList.remove('done');live.textContent='';let t0=0,n=-1;
 const step=t=>{t0=t0||t+350;const k=Math.max(0,Math.min(tok.length,Math.floor((t-t0)/1000*v.t)));if(k!==n){n=k;live.textContent=tok.slice(0,k).join('')}
  if(k<tok.length)tm=requestAnimationFrame(step);else end()};
 tm=requestAnimationFrame(step)}

function track(t,lo,hi,c){return`<div class="trk" style="--c:${c==='est'?'#A79F8A':feel(t)}"><span class="rd" style="left:${pos(5)}%"></span>${hi>lo?`<span class="rg ${c}" style="left:${pos(lo)}%;width:${Math.max(0,pos(hi)-pos(lo))}%"></span>`:''}<span class="dt ${c}" style="left:${pos(t)}%"></span></div>`}
const why=m=>m.own1?'its maker’s tests':'early';
const none=m=>`<div class="c5 rk no" data-of="">no score</div>`;
function rate(m){if(S.test==='all'){const s=m.s.all;return s==null?none(m):`<div class="c5 rk ${m.early?'early':''}" data-of="${m.early?'':'right'}">${pcT(s)}${m.early?`<small>${why(m)}</small>`:''}</div>`}
 if(S.test in SK)return m.t?`<div class="c5 rk ${m.early?'early':''}" data-of="">${m.tr[SK[S.test]]?'':'~'}${m.t[SK[S.test]]}%${m.early?`<small>${why(m)}</small>`:''}</div>`:none(m);
 const r=m.q[S.test];return`<div class="c5 rk ${r?'':'no'}" data-of="${r?'of '+D.meta.nq[S.test]:''}">${r?'#'+r:'not in it'}</div>`}
let best=null;
function row(m){const d=dev(S.dev),v=m.v[S.dev],x=spd(m,d),f=fit(m,d),o=S.open===m.k;
 return`<div class="grid row ${o?'open':''} ${S.pick===m.k?'mine':''}" data-k="${esc(m.k)}"><div class="c1"><button class="nm" type="button" aria-expanded="${o}">${esc(m.n)}<small>${S.pick===m.k?'Your pick. ':best&&best.m===m?'<u>Our pick here</u> ':''}${esc(m.m)}, ${mon(m.d)}</small></button></div>
 <div class="c2 fit">${meter(m,d)}<span>${m.est?'about ':''}<span class="num">${m.g.toFixed(1)} GB</span>, ${f.t}</span></div>
 <div class="c3 spd">${v?`<div class="n t num">${f1(v.t)}</div>${v.n<2?track(v.t,0,0,'one'):track(v.t,v.lo,v.hi,'')}`:x?`<div class="n t w num">~${f1(x.t)}</div>${track(x.t,x.t/band(m,d),x.t*band(m,d),'est')}`:`<div class="n" aria-hidden="true">–</div><div class="trk"><span class="nt">No speed yet</span></div>`}</div>
 <div class="c4 rds num">${v&&v.p?th(v.p):'–'}</div>${rate(m)}
 <svg class="cv" viewBox="0 0 14 14" aria-hidden="true"><path d="M2 4.5l5 5 5-5" fill="none" stroke="#1A1A1A" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg></div>${o?detail(m,v,d):''}`}
/* the six results behind one score */
const skills=m=>`<div class="six"><h3>${pcT(m.s.all)} right on average, give or take ${Math.max(1,Math.round(m.se))} points${m.own1?' (its maker’s own tests)':m.early?' (early score)':''}</h3><div>${D.meta.basket.map(([a,b],i)=>`<span class="${m.tr[i]?'':'w'}"><small>${a}</small><b class="num">${m.tr[i]?'':'~'}${m.t[i]}%</b><i><u style="width:${m.t[i]}%"></u></i><small>${m.tr[i]?b:'estimate'}</small></span>`).join('')}</div></div>`;
function detail(m,v,d){const CT=['not stated','short','long'],x=spd(m,d);
 const pr=y=>{const i=COMMON.indexOf(y.n);return i<0?99:i},others=D.dev.filter(y=>y.n!==S.dev&&m.v[y.n]).sort((a,b)=>pr(a)-pr(b)||m.v[b.n].n-m.v[a.n].n).slice(0,6).sort((a,b)=>m.v[b.n].t-m.v[a.n].t),tot=Object.keys(m.v).length;
 const rk=Object.keys(TEST).filter(t=>t!=='all'&&!(t in SK)&&m.q[t]).map(t=>`<span>${TEST[t][0]} <b>#${m.q[t]}</b> of ${D.meta.nq[t]}</span>`).join('');
 return`<div class="det">${m.t?skills(m):''}<div><h3>${v?`Speed tests on ${esc(nm(d))}`:`Speed on ${esc(nm(d))}`}</h3>${x?`<button class="txtbtn" type="button" data-play="${esc(m.k)}">Watch ${esc(m.n)} type at this speed</button>`:''}${v?`<table><thead><tr><th>Who</th><th>App</th><th class="opt">Chat length</th><th class="opt">Newest</th><th class="r">Tests</th><th class="r">Writes</th></tr></thead><tbody>${v.r.map(r=>`<tr><td><a href="${esc(r[7])}" target="_blank" rel="noopener">${esc(r[0])}</a></td><td>${esc(r[1])}</td><td class="opt">${CT[r[2]]}</td><td class="opt">${r[6]?mon(r[6]):'not stated'}</td><td class="r num">${r[3]}</td><td class="r num"><b>${f1(r[4])}</b></td></tr>`).join('')}</tbody></table>`:`<p class="note">${x?`Estimate: ${f1(x.t)} tokens a second, most likely between ${f1(x.t/band(m,d))} and ${f1(x.t*band(m,d))}.`:'No speed test yet.'}</p>`}${v&&v.l?`<p class="note">In long chats of 32,000 tokens or more it writes about ${f1(v.l)} tokens a second.</p>`:''}${m.note?`<p class="note">${esc(m.note)}</p>`:''}${m.ext?`<p class="note">${esc(m.ext[0])} <a href="${esc(m.ext[1])}" target="_blank" rel="noopener">${esc(m.ext[2])}</a></p>`:''}</div>
 <div>${others.length?`<h3>On other computers</h3><table><tbody>${others.map(y=>`<tr><td>${esc(y.s)}</td><td class="r num"><b>${f1(m.v[y.n].t)}</b></td></tr>`).join('')}</tbody></table><button class="txtbtn" type="button" data-go="${esc(m.k)}">${tot>others.length+(v?1:0)?`See all ${tot} computers`:'See it in the chart'}</button>`:''}</div>
 <div class="facts">${m.own1?`<span class="wide">Only its maker has tested it so far, so it has no rank.</span>`:''}${m.tn?`<span class="wide">Score from <b>${m.tn.length===1?'one test':m.tn.length+' tests'}</b>: ${esc(m.tn.join(', '))}.${m.tn.some(t=>t.endsWith('*'))?' A star marks the maker’s own number.':''}</span>`:''}${rk}${m.h!=null?`<span>Makes up facts in <b>${m.h}%</b> of summaries</span>`:''}<span>Looks at pictures <b>${m.see?'yes':'no'}</b></span><span>Licence <b>${esc(m.lic||'see model page')}</b></span><span><a href="https://huggingface.co/${esc(m.id)}" target="_blank" rel="noopener">Model page</a></span></div></div>`}

/* searched for a model that is too big for this computer, or not out yet: say so, also when a smaller one by the same maker does fit */
function absent(L){const bare=t=>t.toLowerCase().replace(/[^a-z0-9.]/g,''),q=bare(S.q),W=D.wait.filter(x=>q.length>2&&x[0].toLowerCase().replace(/[^a-z0-9.]/g,'').includes(q)),w=W.map(x=>esc(x[1])).join(' ');if(W.some(x=>bare(x[0])===q)&&!D.mod.some(m=>bare(m.n)===q))return w;
 const z=D.mod.filter(m=>(m.n+m.m).toLowerCase().replace(/[^a-z0-9.]/g,'').includes(q)&&!L.includes(m)&&!fit(m,dev(S.dev)).s).sort((a,b)=>(a.q.all||999)-(b.q.all||999)).slice(0,3);
 return z.length||w?(z.length?`Too big for this computer: ${z.map(m=>`<b>${esc(m.n)}</b> needs about ${th(Math.ceil(m.g+1))} GB${m.s.all!=null?` and gets ${pcT(m.s.all)} right`:''}`).join('. ')}. `:'')+w:L.length?'':'No model with that name in our list.'}
function rowX(m){const o=S.open===m.k;
 return`<div class="grid row sx ${o?'open':''} ${S.pick===m.k?'mine':''}" data-k="${esc(m.k)}"><div class="c1"><button class="nm" type="button" aria-expanded="${o}">${esc(m.n)}<small>${S.pick===m.k?'Your pick. ':''}${esc(m.m)}, ${mon(m.d)}</small></button></div><div class="cx">${esc(m.run)}</div>
 <svg class="cv" viewBox="0 0 14 14" aria-hidden="true"><path d="M2 4.5l5 5 5-5" fill="none" stroke="#1A1A1A" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg></div>${o?`<div class="det">${m.note?`<p class="note wide">${esc(m.note)}</p>`:''}<div class="facts">${m.par?`<span>Size <b>${m.par<1?th(m.par*1000)+' million':f1(m.par)+' billion'}</b> parameters</span>`:''}<span>Looks at pictures <b>${m.see?'yes':'no'}</b></span><span>Licence <b>${esc(m.lic)}</b></span><span><a href="https://huggingface.co/${esc(m.id)}" target="_blank" rel="noopener">Model page</a></span></div></div>`:''}`}
function board(){best=auto();const d=dev(S.dev),A=list('a'),B=list('b'),C=special(),c=S.tab==='c',L=c?C:S.tab==='a'?A:B,all=S.test==='all';
 $('bTitle').textContent=S.tab==='c'?'Models that need special software':`What runs on ${nm(d)}`;
 $('tabA').textContent=`Tested on it (${A.length})`;$('tabB').textContent=`Everything that fits (${B.length})`;$('tabC').textContent=`Special software (${C.length})`;$('bTitle').closest('.sheet').classList.toggle('sp',c);$('tabC').setAttribute('aria-pressed',c);$('tabA').setAttribute('aria-pressed',S.tab==='a');$('tabB').setAttribute('aria-pressed',S.tab==='b');
 $('hFit').innerHTML=d.v?`<div class="mem"><span>Card,<br>${d.v} GB</span><span>RAM,<br>${S.ram} GB</span></div>`:`Does it fit<br>in ${S.ram} GB?`;const sk=S.test in SK;$('hRank').innerHTML=all?'Score,<br>% right':sk?`${S.test==='inst'?'Instructions':TEST[S.test][0]},<br>% right`:`Rank,<br>of ${D.meta.nq[S.test]}`;
 $('kTest').textContent=TEST[S.test][1];
 const V=S.all||S.q?L:L.slice(0,12);let h='',c2=false;
 for(const m of V){if(c){h+=rowX(m);continue}if(S.sort==='rank'&&m.k!==S.pick){   if(!c2&&rank(m)===9999){c2=true;h+='<div class="div">More models, most downloaded first</div>'}}h+=row(m)}
 if(S.q&&!c&&C.length)h+='<div class="div">Needs special software</div>'+C.map(rowX).join('');
 const ab=S.q?c?L.length?'':'No model with that name in this list.':absent(L.length?L:C):L.length?'':'Nothing here yet.';if(ab)h+=`<p class="none">${ab}</p>`;
 if(L.length>V.length)h+=`<button class="more" type="button" id="more">Show all ${L.length}</button>`;
 $('rows').innerHTML=h}

/* best models */
const CARD=[[0,'Any size'],[8,'8 GB card'],[12,'12 GB'],[16,'16 GB'],[24,'24 GB'],[32,'32 GB'],[128,'128 GB machine'],[512,'512 GB machine']],SIZES=[4,6,8,12,16,24,32,48,64,96,128,256,512,1024,2048,4096];
/* smallest card it runs well on in a PC with 32 GB of RAM, by the same rule as our picks, or else the smallest machine that can hold it */
const NEED=new Map(D.mod.map(m=>[m,Math.min(SIZES.find(s=>m.g+1<=s*(s>=96?.93:1)),...D.dev.filter(d=>{if(d.k!=='PC card'||m.g+1>d.v+26)return 0;const x=spd(m,d);return x&&well({t:x.t,x:x.x,b:band(m,d)})}).map(d=>d.v))])),needs=m=>NEED.get(m),needT=m=>(n=>n<=32?n+' GB card':n>=1024?n/1024+' TB of memory':n+' GB of memory')(needs(m));
const LG=[['en','English'],['es','Spanish'],['fr','French'],['de','German'],['it','Italian'],['pt','Portuguese'],['nl','Dutch'],['pl','Polish'],['ca','Catalan'],['eu','All '+D.meta.nlang+' European']];
function tops(){const en=S.lg==='en';$('langs').innerHTML='<span>Tests in</span>'+LG.map(l=>`<button type="button" class="one" data-l="${l[0]}" aria-pressed="${S.lg===l[0]}">${l[1]}</button>`).join('');$('rankK').hidden=!en;$('rankH').parentNode.classList.toggle('lgm',!en);$('skills').hidden=!en;(en?topsEn:topsIn)()}
/* EuroEval: every model does the same set tests in that language. 1 is the best it gives, about 5 the worst */
function topsIn(){const n=LG.find(l=>l[0]===S.lg)[1],ok=m=>!S.card||needs(m)<=S.card,v=m=>m.lg[S.lg],L=D.mod.filter(m=>m.lg&&v(m)!=null&&ok(m)).sort((a,b)=>v(a)-v(b)),V=S.allTop?L:L.slice(0,20);
 $('cards').innerHTML=CARD.map(c=>`<button type="button" class="one" data-c="${c[0]}" aria-pressed="${S.card===c[0]}">${c[1]}</button>`).join('');
 $('rankH').innerHTML='<span></span><span>Model</span><span>EuroEval score, 1 is best</span>';
 $('rankL').innerHTML=V.map((m,i)=>`<button type="button" class="rr" data-m="${esc(m.k)}"><span class="ri num">${i+1}</span><span class="rn"><b>${esc(m.n)}</b><small>${esc(m.m)}, ${needT(m)}</small></span><span class="lb2"><i style="width:calc((100% - 60px)*${Math.max(.02,(5-v(m))/4).toFixed(3)})"></i><b class="num">${v(m).toFixed(2)}</b></span></button>`).join('');
 $('topAns').innerHTML=L.length?`${S.card?`On ${S.card===8?'an':'a'} ${S.card} GB ${S.card>32?'machine':'card'}, `:''}<b>${esc(L[0].n)}</b> does best ${S.lg==='eu'?'across '+D.meta.nlang+' European languages':'in '+n}.${L[2]?` ${esc(L[1].n)} and ${esc(L[2].n)} follow.`:''}`:'No model of this size has taken these tests yet.';
 $('allTop').hidden=L.length<=20;$('allTop').textContent=S.allTop?'Show fewer':`Show all ${L.length} models`}
function topsEn(){const u=S.sk,i=SK[u],val=m=>u==='all'?m.s.all:m.t[i];
 $('cards').innerHTML=CARD.map(c=>`<button type="button" class="one" data-c="${c[0]}" aria-pressed="${S.card===c[0]}">${c[1]}</button>`).join('');
 $('skills').innerHTML=['all',...Object.keys(SK)].map(k=>`<button type="button" data-s="${k}" aria-pressed="${u===k}">${TEST[k][0]}</button>`).join('');
 const ok=m=>!S.card||needs(m)<=S.card,L=D.mod.filter(m=>m.s.all!=null&&m.t&&ok(m)).sort((a,b)=>(a.own1||0)-(b.own1||0)||val(b)-val(a)||b.s.all-a.s.all),V=S.allTop?L:L.slice(0,20),Q=L.filter(m=>m.q.all),no=new Map(Q.map((m,i)=>[m,i+1]));
 const low=Math.max(0,Math.floor((Math.min(...V.map(m=>m.s.all-m.se))-1)/10)*10),x=v=>(100*(Math.max(low,Math.min(100,v))-low)/(100-low)).toFixed(1),tk=[...Array((100-low)/10+1).keys()].map(k=>low+10*k).filter(t=>low>40||t%20===0),ks=Object.keys(SK),SH={sci:'Science',math:'Maths',know:'Knowledge',cod:'Coding',tool:'Tools',inst:'Instructions'};
 $('rankH').innerHTML=`<span></span><span>Model</span><button type="button" data-s="all" aria-pressed="${u==='all'}">Score</button><span class="rx">${tk.map(t=>`<i style="left:${x(t)}%">${t}</i>`).join('')}</span>${ks.map(k=>`<button type="button" data-s="${k}" aria-pressed="${u===k}" title="Order by ${TEST[k][0].toLowerCase()}">${SH[k]}</button>`).join('')}`;
 $('rankL').innerHTML=V.map(m=>`<button type="button" class="rr" data-m="${esc(m.k)}"><span class="ri num">${no.get(m)||''}</span><span class="rn"><b>${esc(m.n)}${m.early?`<i class="ea">${why(m)}</i>`:''}</b><small>${esc(m.m)}, ${needT(m)}</small></span><b class="rs num">${pcT(m.s.all)}</b><span class="rx" title="${pcT(m.s.all)} right, give or take ${Math.max(1,Math.round(m.se))} points, from ${m.tn.length} tests">${tk.map(t=>`<s style="left:${x(t)}%"></s>`).join('')}<u style="left:${x(m.s.all-m.se)}%;right:${(100-x(m.s.all+m.se)).toFixed(1)}%"></u><i style="left:${x(m.s.all)}%"></i></span>${ks.map((k,q)=>{const v=m.t[q],h=Math.max(0,Math.min(1,(v-20)/80));return`<span class="rk6 num ${m.tr[q]?'':'wo'} ${u===k?'on':''}" data-l="${TEST[k][0].replace('General knowledge','Knowledge').replace('Following instructions','Instruct.').replace('Using tools','Tools')}" style="--h:${(h*h*62).toFixed(0)}%" title="${TEST[k][0]}: ${v}% right${m.tr[q]?'':', estimate'}">${v}</span>`}).join('')}</button>`).join('');
 $('topAns').innerHTML=`${S.card?`On ${S.card===8?'an':'a'} ${S.card} GB ${S.card>32?'machine':'card'}, `:''}<b>${esc(Q[0].n)}</b> leads${u==='all'?'':' in '+tname(u)} with ${pcT(val(Q[0]))}.${Q[2]?` ${esc(Q[1].n)} (${pcT(val(Q[1]))}) and ${esc(Q[2].n)} (${pcT(val(Q[2]))}) follow.`:''}`;
 $('allTop').hidden=L.length<=20;$('allTop').textContent=S.allTop?'Show fewer':`Show all ${L.length} models`}

/* big models on big machines: every version people run, also with guessing ahead */
const GK=[['Macs','#3F78E0'],['Mini PCs, like the DGX Spark','#1F9E84'],['Graphics cards','#E8743B'],['Servers','#7A4FD0']],UNIT=[[476,'M5 Ultra Mac with 512 GB','M5 Ultra Macs with 512 GB'],[120,'DGX Spark','DGX Sparks'],[94,'RTX PRO 6000','RTX PRO 6000 cards'],[23,'RTX 3090','RTX 3090 cards']],NUM=['','one','two','three','four','five','six','seven','eight'];
function big(){const b=D.big.find(x=>x.k===S.g),m=mod(b.k),R=b.r,mx=Math.max(...R.map(r=>r[3])),V=S.gAll?R:R.slice(0,14),un=UNIT.map(([c,a,z])=>[Math.ceil((m.g+1)/c),a,z]).filter(x=>x[0]<=8).map(x=>`${NUM[x[0]]} ${x[0]>1?x[2]:x[1]}`);
 $('gName').textContent=m.n;$('gMod').value=b.k;
 $('gSub').innerHTML=`${m.s.all!=null?`It gets <b>${pcT(m.s.all)}</b> of test questions right. `:''}At 4-bit it needs about <b>${th(Math.ceil(m.g+1))} GB</b>${un.length?`: ${un.length>1?un.slice(0,-1).join(', ')+' or '+un[un.length-1]:un[0]}`:', more than eight of any machine we list'}.`;
 $('gKey').innerHTML=GK.map((k,i)=>R.some(r=>r[2]===i)?`<span><i class="d" style="background:${k[1]}"></i>${k[0]}</span>`:'').join('');
 $('gBars').innerHTML=V.map(r=>`<a class="hb gb" href="${esc(r[9])}" target="_blank" rel="noopener" title="${esc(r[0])}: ${f1(r[3])} tokens a second, from ${esc(r[8])}"><span class="lb">${esc(r[0])}</span><span class="b"><i style="width:calc((100% - var(--tail))*${(r[3]/mx).toFixed(4)});background:${GK[r[2]][1]}"></i><b class="num">${f1(r[3])}</b><small>${r[4]?r[4]+'-bit':''}${r[5]?(r[4]?', ':'')+'guessing ahead':r[6]?`, or ${f1(r[6])} guessing ahead`:''}</small></span></a>`).join('');
 $('gAll').hidden=R.length<=14;$('gAll').textContent=S.gAll?'Show fewer':`Show all ${R.length} machines`}

const BL=[['English','#4A80E8',30],['Spanish','#E0702F',18],['Catalan','#7A4FD0',12]];
function blind(){$('blindK').innerHTML=BL.map(b=>`<span><i class="d sq" style="background:${b[1]}"></i>${b[0]}, ${b[2]} points</span>`).join('');
 $('blindL').innerHTML=D.blind.map(([n,...p])=>{const t=p[0]+p[1]+p[2],m=D.mod.find(m=>m.n===n),tag=m?'button type="button"':'div';return`<${tag} class="hb bl" ${m?`data-m="${esc(m.k)}"`:''} title="${esc(n)}: ${BL.map((b,i)=>`${b[0]} ${p[i]} of ${b[2]}`).join(', ')}"><span class="lb"><b>${esc(n)}</b></span><span class="b"><span class="sk">${p.map((v,i)=>v?`<i style="width:${(v/.6).toFixed(2)}%;background:${BL[i][1]}"></i>`:'').join('')}</span><b class="num">${t}</b></span></${m?'button':'div'}>`}).join('')}

/* one model on every computer */
function bars(){const m=mod(S.mod);$('modName').textContent=m.n;
 const val=d=>(m.v[d.n]||{}).t,cnt=d=>m.v[d.n].n,wd=['test','tests'];
 const all=D.dev.filter(val),a=all.filter(d=>!S.off.has(kOf(d))).sort((x,y)=>val(y)-val(x)),mx=Math.max(1,...all.map(val)),nt=all.reduce((s,d)=>s+cnt(d),0);
 $('modSub').textContent=`Tokens a second, tested on ${all.length} computers. ${th(nt)} tests in all.`;
 $('kinds').innerHTML=KN.map((k,i)=>{const c=all.filter(d=>kOf(d)===i).length;return c?`<button type="button" data-i="${i}" aria-pressed="${!S.off.has(i)}"><i style="background:${k[1]}"></i>${k[0]} (${c})</button>`:''}).join('');
 let V=a;if(!S.allBars&&a.length>12){V=a.slice(0,12);const me=a.find(d=>d.n===S.dev);if(me&&!V.includes(me))V=[...V.slice(0,11),me]}
 $('bars').innerHTML=V.map(d=>{const t=val(d),n=cnt(d),s=`${n} ${wd[n===1?0:1]}`;return`<button type="button" class="hb ${d.n===S.dev?'me':''}" data-d="${esc(d.n)}" title="${esc(d.s)}: ${f1(t)} tokens a second, ${s}"><span class="lb">${esc(d.s)}</span><span class="b"><i style="width:calc((100% - var(--tail))*${(t/mx).toFixed(4)});background:${KN[kOf(d)][1]}"></i><b class="num">${f1(t)}</b><small>${s}</small></span></button>`}).join('')||'<p class="none">Turn a kind of computer back on to see its speeds.</p>';
 $('allBars').hidden=a.length<=16;$('allBars').textContent=S.allBars?'Show fewer':`Show all ${a.length} computers`}

/* smart against fast, every model on one computer */
function pairs(d,ram){return D.mod.filter(m=>(m.q.all||m.k===S.pick&&m.early)&&fit(m,d,ram).s>0).map(m=>{const x=spd(m,d);return x&&!(x.x&&m.nt)?{m,s:m.s.all,t:x.t,x:x.x,b:band(m,d)}:null}).filter(Boolean)}
const pick=(d,ram)=>choose(d,ram,'all',S.w);
let hits=[];
function combo(){const d=dev(S.dev),P=pairs(d,S.ram),St=line(d,S.ram,'all'),b=pick(d,S.ram),sv=$('plot'),W=sv.clientWidth||900,sm=W<620,H=sm?400:480,L=sm?38:50,R=14,T=16,B=44;
 $('cDev').textContent=nm(d);const mw=$('mixw');mw.max=Math.max(1,St.length-1);mw.value=Math.round(S.w*(St.length-1));mw.disabled=St.length<2;
 if(!b){$('cAns').textContent='No scored model has a speed on this computer yet.';$('kPick').textContent='';sv.innerHTML='';hits=[];return}
 $('kPick').textContent=b.m.n;
 $('cAns').innerHTML=`<b>${esc(b.m.n)}</b> gets ${pcT(b.s)} of test questions right and writes ${b.x?'about ':''}${f1(b.t)} tokens a second${St.length>1?'':'. Nothing faster here comes close'}`+'.';
 const xs=[2.5,5,10,20,50,100,200,400],mxT=Math.max(60,...P.map(p=>p.t))*1.15,mnT=Math.min(5,...P.map(p=>p.t))*.85,X=t=>L+(W-L-R)*Math.log(t/mnT)/Math.log(mxT/mnT),lo=Math.max(0,Math.floor((Math.min(...P.map(p=>p.s))-4)/20)*20),Y=s=>T+(H-T-B)*(1-(s-lo)/(102-lo));
 let h=`<rect x="${L}" y="${T}" width="${Math.max(0,X(10)-L).toFixed(1)}" height="${H-T-B}" fill="#1A1A1A" opacity=".045"/>`;
 for(const s of[0,20,40,60,80,100])if(s>=lo)h+=`<line x1="${L}" x2="${W-R}" y1="${Y(s)}" y2="${Y(s)}" stroke="${s>lo?'#ECE7DD':'#BDB6A6'}"/><text x="${L-8}" y="${Y(s)+4.5}" text-anchor="end">${s}%</text>`;
 for(const t of xs)if(t>=mnT&&t<=mxT)h+=`<text x="${X(t)}" y="${H-B+20}" text-anchor="middle">${t}</text>`;
 h+=`<text x="${W-R}" y="${H-5}" text-anchor="end">tokens a second</text>`;
 if(X(10)-L>80)h+=`<text x="${X(10)-8}" y="${H-B-10}" text-anchor="end">too slow</text>`;
 /* the slider's stops */
 const F=St.map(q=>P.find(p=>p.m===q.m)).filter(Boolean);
 h+=`<path d="${F.map((p,i)=>`${i?'L':'M'}${X(p.t).toFixed(1)} ${Y(p.s).toFixed(1)}`).join('')}" fill="none" stroke="#1A1A1A" stroke-width="1.5" opacity=".35"/>`;
 hits=P.map(p=>({p,x:X(p.t),y:Y(p.s)}));
 for(const q of hits){const f=F.includes(q.p);h+=`<circle cx="${q.x.toFixed(1)}" cy="${q.y.toFixed(1)}" r="${f?6:4.5}" ${q.p.x?`fill="#fff" stroke="${f?'#E8743B':'#C9C1AF'}" stroke-width="${f?2.5:2}"`:`fill="${f?'#E8743B':'#C9C1AF'}" stroke="#fff" stroke-width="1.5"`}/>`}
 const bq=hits.find(q=>q.p.m===b.m);h+=`<circle cx="${bq.x}" cy="${bq.y}" r="10" fill="#F9DD5E" stroke="#1A1A1A" stroke-width="2"/>`;
 const pq=S.pick&&hits.find(q=>q.p.m.k===S.pick&&q!==bq);if(pq)h+=`<circle cx="${pq.x}" cy="${pq.y}" r="9" fill="#fff" stroke="#1A1A1A" stroke-width="2"/>`;
 /* names: the pick first, then the trade-offs that have clear space */
 const box=[],cw=sm?7:7.6;
 const put=(q,c)=>{const w=q.p.m.n.length*cw+8;
  for(const[dx,dy,an]of[[14,5,'start'],[-14,5,'end'],[0,-16,'middle'],[0,26,'middle'],[12,-10,'start'],[-12,-10,'end'],[12,20,'start'],[-12,20,'end']]){
   const x0=q.x+dx-(an==='end'?w:an==='middle'?w/2:0),y0=q.y+dy-13,r=[x0,y0,x0+w,y0+18];
   if(r[0]<L||r[2]>W-2||r[1]<0||r[3]>H-B||box.some(o=>r[0]<o[2]&&r[2]>o[0]&&r[1]<o[3]&&r[3]>o[1])||hits.some(o=>o!==q&&(F.includes(o.p)||o===bq)&&o.x>r[0]-6&&o.x<r[2]+6&&o.y>r[1]-5&&o.y<r[3]+5))continue;
   box.push(r);h+=`<text x="${(q.x+dx).toFixed(1)}" y="${(q.y+dy).toFixed(1)}" text-anchor="${an}" class="${c?'me':'fr'}">${esc(q.p.m.n)}</text>`;return}
  if(c){const an=q.x>W/2?'end':'start';h+=`<text x="${q.x+(an==='end'?-15:15)}" y="${q.y+5}" text-anchor="${an}" class="me">${esc(q.p.m.n)}</text>`}};
 put(bq,1);if(pq){put(pq,1);box.push([pq.x-11,pq.y-11,pq.x+11,pq.y+11])}box.push([bq.x-12,bq.y-12,bq.x+12,bq.y+12]);
 for(const q of hits.filter(q=>F.includes(q.p)&&q!==bq&&q!==pq).sort((x,y)=>y.p.s-x.p.s).slice(0,sm?5:12))put(q,0);
 sv.setAttribute('viewBox',`0 0 ${W} ${H}`);sv.setAttribute('height',H);sv.innerHTML=h}
function picks(){const V=S.allPairs?D.dev:PAIR.map(dev).filter(Boolean),R=V.map(d=>({d,b:pick(d,d.r0)})).filter(r=>r.b),mx=Math.max(...R.map(r=>r.b.t));
 $('pairs').innerHTML=R.map(({d,b})=>`<button type="button" class="pr ${d.n===S.dev?'me':''}" data-d="${esc(d.n)}"><span class="p1">${esc(d.s)}<small>${d.v?d.v+(d.k==='several cards'?' GB in all':' GB card'):d.r0+' GB'}</small></span><span class="p2">${esc(b.m.n)}</span><span class="p3"><b class="num">${pcT(b.s)}</b></span><span class="p4 num"><i class="${b.x?'wo':''}" style="width:calc((100% - 92px)*${(b.t/mx).toFixed(3)})"></i><b>${b.x?'~':''}${f1(b.t)}</b></span></button>`).join('');
 $('allPairs').textContent=S.allPairs?'Show fewer':`Show all ${D.dev.filter(d=>pick(d,d.r0)).length} computers`}
function tip(e){const r=$('plot').getBoundingClientRect(),x=e.clientX-r.left,y=e.clientY-r.top;let n=null,bd=26;for(const q of hits){const z=Math.hypot(q.x-x,q.y-y);if(z<bd){bd=z;n=q}}
 const t=$('tip');if(!n){t.hidden=true;return}
 t.hidden=false;t.innerHTML=`<b>${esc(n.p.m.n)}</b>${pcT(n.p.s)} right, ${n.p.x?'about ':''}${f1(n.p.t)} tokens a second`;
 t.style.left=Math.max(0,Math.min(r.width-240,n.x-120))+'px';t.style.top=(n.y>110?n.y-92:n.y+18)+'px'}

/* apps and harnesses */
const H=D.harn,hbar=(n,v,mx,s,tail,c)=>`<div class="ab"><span>${esc(n)}</span><span class="b"><i style="width:calc((100% - ${tail||58}px)*${(v/mx).toFixed(3)});background:${c||MK.Alibaba}"></i><b class="num">${s}</b></span></div>`;
/* one colour per app */
const AC={GreenCube:'#4F7A2C',Ollama:'#3F78E0','LM Studio':'#7A4FD0','llama.cpp':'#E8743B',oMLX:'#1F9E84',MLX:'#1F9E84'},JOB=['Writing an answer','Editing code','Rewriting a document'];
/* our own runs: the same card and question, every app as it comes. The numbers are the homepage's */
function ours(){const o=D.ours.find(o=>o.m===S.om),mx=Math.max(...o.r.flatMap(r=>r.slice(1)));
 $('oMod').innerHTML=D.ours.map(x=>`<button type="button" class="one" data-om="${esc(x.m)}" aria-pressed="${x===o}">${esc(x.m)}</button>`).join('');
 $('oBars').innerHTML=JOB.map((j,i)=>`<div><h4>${j}</h4>${[...o.r].sort((a,b)=>b[i+1]-a[i+1]).map(r=>hbar(r[0],r[i+1],mx,f1(r[i+1]),48,AC[r[0]])).join('')}</div>`).join('')}
const HM=['Qwen3.8 27B','Gemma 4 31B'];
function office(){const i=S.hm?1:2;$('hMod').innerHTML=HM.map((n,k)=>`<button type="button" class="one" data-h="${k}" aria-pressed="${S.hm===k}">${n}</button>`).join('');
 $('hOffice').innerHTML=[...H.office].sort((a,b)=>b[i]-a[i]).map(r=>hbar(r[0],r[i],100,Math.round(r[i]),44,S.hm?MK.Google:MK.Alibaba)).join('')}
function apps(){const g=w=>[{a:'llama.cpp',r:100},...D.apps.filter(a=>a.w===w&&a.n>=10)].sort((x,y)=>y.r-x.r);
 $('appBars').innerHTML=['Macs','PCs'].map(w=>`<h4>On ${w}</h4>`+g(w).map(a=>hbar(a.a,a.r,130,a.r,58,AC[a.a]||'#A79F8A')).join('')).join('');office();
 const mk=(id,a,mx,f,t)=>{$(id).innerHTML=a.map(([n,v])=>hbar(n,v,mx,f(v),t)).join('')};
 mk('hSmall',H.small,100,v=>v);mk('hCode',H.code,100,v=>Math.round(v)+'%');mk('hTime',H.time,14,v=>v+' min',84)}

/* one card per section under the board, in page order */
const IC={find:'<rect x="5" y="9" width="50" height="36" rx="5" fill="#fff"/><path d="M5 37h50" /><path d="M24 45l-2 10M36 45l2 10M17 55.500h26"/><path d="M14 18h17M14 26h10" stroke="#9A9484"/><circle cx="46" cy="33" r="13" fill="#F9DD5E"/><path d="M40 32a6.500 6.500 0 0 1 6-5.500" stroke="#fff"/><path d="M55.500 42.500L66 53" stroke-width="6.500"/>',
 combo:'<path d="M6 51a30 30 0 0 1 60 0z" fill="#fff"/><path d="M11.500 51a24.500 24.500 0 0 1 9-19l6 7.500a15 15 0 0 0-5.500 11.500z" fill="#8FB6F2"/><path d="M22.500 30.500a24.500 24.500 0 0 1 27 0l-5 8a15 15 0 0 0-17 0z" fill="#F9DD5E"/><path d="M51.500 32a24.500 24.500 0 0 1 9 19h-9.500a15 15 0 0 0-5.500-11.500z" fill="#F08A5B"/><path d="M36 51L49 31" stroke-width="3.600"/><circle cx="36" cy="51" r="5" fill="#1A1A1A"/><path d="M6 51h60"/>',
 best:'<path d="M19 14H8c0 12 4 19 14 20M53 14h11c0 12-4 19-14 20" fill="none"/><path d="M18 8h36v16c0 12-7 20-18 20S18 36 18 24z" fill="#F9DD5E"/><path d="M36 15l2.800 5.700 6.200.9-4.500 4.400 1.100 6.200-5.600-2.900-5.600 2.900 1.100-6.200-4.500-4.400 6.200-.9z" fill="#fff"/><path d="M36 44v9"/><path d="M24 64v-5a6 6 0 0 1 6-6h12a6 6 0 0 1 6 6v5z" fill="#F08A5B"/><path d="M19 64h34"/>',
 big:'<rect x="11" y="6" width="50" height="17" rx="4" fill="#fff"/><rect x="11" y="26" width="50" height="17" rx="4" fill="#C9B9F2"/><rect x="11" y="46" width="50" height="17" rx="4" fill="#fff"/><path d="M32 14.500h20M32 34.500h20M32 54.500h20"/><circle cx="21" cy="14.500" r="3" fill="#8FCB6B"/><circle cx="21" cy="34.500" r="3" fill="#F9DD5E"/><circle cx="21" cy="54.500" r="3" fill="#8FCB6B"/>',
 every:'<path d="M5 11v48" stroke-width="4.500"/><rect x="10" y="16" width="57" height="33" rx="5" fill="#F08A5B"/><circle cx="26" cy="32.500" r="10.500" fill="#fff"/><circle cx="50.500" cy="32.500" r="10.500" fill="#fff"/><path d="M26 32.500l-1-7.500M26 32.500l7 3M26 32.500l-6 5M50.500 32.500l-1-7.500M50.500 32.500l7 3M50.500 32.500l-6 5"/><path d="M18 49v7h26v-7" fill="#F9DD5E"/><path d="M24.500 50v6M31 50v6M37.500 50v6"/>',
 apps:'<rect x="17" y="7" width="50" height="38" rx="5" fill="#A9CF86"/><rect x="5" y="19" width="50" height="40" rx="5" fill="#fff"/><path d="M5 30h50"/><circle cx="12.500" cy="24.500" r="1.200" fill="#1A1A1A"/><circle cx="19" cy="24.500" r="1.200" fill="#1A1A1A"/><path d="M14 38l6 5.500-6 5.500M26 49h12" stroke-width="3.200"/>'};
const icon=k=>`<svg class="ic" viewBox="0 0 72 68" aria-hidden="true"><g fill="none" stroke="#1A1A1A" stroke-width="2.600" stroke-linecap="round" stroke-linejoin="round">${IC[k]}</g></svg>`;
function jump(){const card=(k,c,t,s)=>`${k==='find'?'<button type="button" id="findC"':`<a href="#${k}"`} class="jc" style="--c:var(--${c})">${icon(k)}<span class="jt"><b>${t}</b><span>${s}</span></span></${k==='find'?'button':'a'}>`;
 $('jump').innerHTML=card('find','peach','Find your model','Four questions, one model for your PC')+card('best','butter','Best models','Every open model, by skill and language')+card('apps','sage','Apps and harnesses','Which one is fastest, which one does most')
 +card('combo','sky','Smarter or faster?','Move the slider, see the best match')+card('big','lilac','Big machines','The largest models on Macs and servers')+card('every','sky2','Fastest computers','Graphics cards, Macs and laptops by speed')}

/* find your model: four answers in, one model out, by the same rule as the rest of the page */
const F={dev:'RTX 3060',ram:32,use:'all',w:0},USES=['all','cod','math','sci','inst','tool','know','eu','fact'],UN={all:'A bit of everything',cod:'Coding',math:'Maths',sci:'Science',inst:'Following instructions',tool:'Using tools',know:'General knowledge',eu:'European languages',fact:'Summaries you can trust'},WS=[[0,'Best answers'],[.5,'A bit of both'],[1,'Speed']];
function find(){const d=dev(F.dev),chip=(a,on)=>a.map(([v,n])=>`<button type="button" data-v="${v}" aria-pressed="${String(v)===String(on)}">${n}</button>`).join('');
 $('fDev').value=F.dev;$('fRamL').textContent=`How much ${memW(d)} does it have?`;
 $('fRam').innerHTML=chip(d.r.map(g=>[g,g+' GB']),F.ram);$('fUse').innerHTML=chip(USES.map(u=>[u,UN[u]]),F.use);$('fW').innerHTML=chip(WS,F.w);
 const g=w=>choose(d,F.ram,F.use,w),b=g(F.w)||choose(d,F.ram,'all',F.w),A=$('fA');
 const head=`<p class="k">For ${esc(nm(d))} with ${F.ram} GB of ${memW(d)}</p>`;
 if(!b){F.k='';A.innerHTML=head+'<h3>Nothing yet</h3><p>No model with a score and a speed fits in that much memory. Pick a little more.</p>';return}
 const f=fit(b.m,d,F.ram),alt=[];F.k=b.m.k;F.u=b.use;
 const ptx=q=>b.use==='all'?pcT(q.s)+' right':b.use in SK?(q.m.tr[SK[b.use]]?'':'about ')+q.m.t[SK[b.use]]+'% right':'#'+q.m.q[b.use];
 for(const[w,l]of[[0,'Better answers'],[1,'Faster']]){const q=g(w);if(q&&q.m!==b.m&&b.use===F.use&&(w?q.t>b.t:q.u>b.u)&&!alt.some(x=>x.includes(`data-w="${w}"`)))alt.push(`<button type="button" class="alt" data-w="${w}"><span>${l}</span><b>${esc(q.m.n)}</b><span class="num">${ptx(q)}, ${q.x?'about ':''}${f1(q.t)} tok/s</span></button>`)}
 A.innerHTML=head+`<h3>${esc(b.m.n)}</h3><dl><div><dt>${b.use==='all'?'Answers right':TEST[b.use][0]}</dt><dd>${b.use==='all'?pcT(b.s):b.use in SK?`${b.m.tr[SK[b.use]]?'':'<small>about </small>'}${b.m.t[SK[b.use]]}%`:'#'+b.m.q[b.use]+`<small> of ${D.meta.nq[b.use]}</small>`}</dd></div><div><dt>Writes</dt><dd>${b.x?'<small>about </small>':''}${f1(b.t)}<small> tokens/s</small></dd></div><div><dt>${f.s===2?'Fits':'Fits, card and RAM'}</dt><dd>${b.m.g.toFixed(1)}<small> GB</small></dd></div></dl>
 <p>${b.use!==F.use?'Picked by the overall score. ':''}${b.t<5?'Slower than you read. ':b.t<10?'It just keeps up with your reading. ':b.t/5>=1.95?`That is ${Math.round(b.t/5)} times as fast as you read. `:'That is faster than you read. '}</p>${alt.length?`<div class="alts">${alt.join('')}</div>`:''}
 <div class="acts"><button type="button" class="btn k" id="fGo">Watch it type</button><a class="btn w" href="https://huggingface.co/${esc(b.m.id)}" target="_blank" rel="noopener">Model page</a></div>`}
function setF(n,auto){F.dev=n;F.ram=auto?ramOf(dev(n)):dev(n).r0;$('fMsg').textContent='';find()}
function openFind(){F.dev=S.dev;F.ram=S.ram;F.use=VOTE.includes(S.test)?'all':S.test;$('fMsg').textContent='';find();$('find').showModal();$('find').scrollTop=0}
/* the browser knows the name of the graphics chip. It is read here and sent nowhere */
function chipName(){for(const p of['high-performance','default'])try{const g=document.createElement('canvas').getContext('webgl',{powerPreference:p}),x=g.getExtension('WEBGL_debug_renderer_info'),s=String(g.getParameter(x?x.UNMASKED_RENDERER_WEBGL:g.RENDERER));if(s)return s}catch{}return''}
const plain=s=>s.replace(/\((R|TM)\)/gi,'').replace(/\s+/g,' '),HIDE=/or similar|swiftshader|basic render|llvmpipe/i;
const CHIP=D.dev.filter(d=>!MULTI(d)&&d.k!=='phone'&&d.k!=='no graphics card').map(d=>[d.n.replace(/^(NVIDIA|AMD|Intel|Tesla|Apple) /,'').replace(' (built in)','').replace(/ 32 GB$/,'').toLowerCase(),d]).sort((a,b)=>b[0].length-a[0].length);
const NEAR=[[/80[56]0S/i,'AMD Ryzen AI Max+ (Radeon 8060S)'],[/8065S/i,'AMD Ryzen AI Max+ 495 (Radeon 8065S)'],[/GB10|DGX/i,'NVIDIA DGX Spark'],[/Intel.*HD Graphics \d/i,'Old PC, Core i5-6500T'],[/Intel.*(UHD|Iris)/i,'Intel laptop, Iris Xe'],[/Intel (Arc )?(Pro )?Graphics/i,'Intel Core Ultra laptop'],[/Radeon (RX )?(Vega|Graphics|\d{3}M)/i,'AMD Ryzen laptop'],[/Adreno.*X\d|Snapdragon X/i,'Snapdragon X2 laptop']];
/* which computer in our list is it? c:1 means the closest one, not the very one */
function matchChip(s){const n=plain(s||''),l=n.toLowerCase(),lap=/laptop|max-q|mobile/.test(l);if(!n||HIDE.test(n))return null;
 for(const[k,d]of CHIP){const isL=/ laptop$/.test(k),base=k.replace(/ laptop$/,'');if(isL!==lap&&(isL||d.k==='PC card'))continue;
  const i=(' '+l).search(new RegExp('[^a-z0-9]'+base.replace(/[+.]/g,'\\$&')+'(?![a-z0-9])'));if(i<0||/^(ti|super|xt|xtx|gre|d|pro|max|ultra)\b/.test(l.slice(i+base.length).trim()))continue;return{d,c:0}}
 for(const[re,t]of NEAR)if(re.test(n)){const d=dev(t);if(d)return{d,c:1}}return null}
const shortChip=s=>{const c=plain(s);return(c.match(/ANGLE \([^,]+, (?:ANGLE Metal Renderer: )?([^,(]+)/)||[,c])[1].replace(/ Direct3D.*/,'').trim()},inside=d=>d.k==='built-in graphics'||d.k==='no graphics card';
/* browsers also say how much RAM there is, but many never say more than 8 GB, so 8 can mean more */
const ramOf=d=>{const g=navigator.deviceMemory;return g&&!own(d)&&d.k!=='phone'&&g!==8&&d.r.includes(Math.max(8,g))?Math.max(8,g):d.r0};
const READ=(()=>{const s=chipName();return{s,hit:matchChip(s)}})();
function seen(){const h=READ.hit,t=$('seen');t.hidden=!h||S.dev!==h.d.n;if(!h)return;
 t.innerHTML=`<i aria-hidden="true">✓</i><span>Found your ${esc(shortChip(READ.s))}. ${inside(h.d)?'Have a graphics card too? Pick it above.':`Check the ${memW(h.d)} too.`}</span>`}
function readMe(){const h=READ.hit,s=shortChip(READ.s);if(h)setF(h.d.n,1);$('fMsg').textContent=h?`Found ${s}.${h.c?` The closest in our list is ${nm(h.d)}.`:''} Check the ${memW(h.d)} below.${inside(h.d)?' If you have a graphics card too, pick it from the list.':''}`:/^Apple GPU$/i.test(s)?'Safari doesn’t say which chip you have. Look under About This Mac and pick it from the list.':!s||HIDE.test(READ.s)?'Your browser hides the name. On Windows, press Ctrl, Shift and Esc, open Performance and look under GPU.':`Your browser says ${s}, which isn’t in our list yet. Pick the closest one.`}

function ramOpts(){const d=dev(S.dev);S.ram=READ.hit&&READ.hit.d===d?ramOf(d):d.r0;$('ram').innerHTML=d.r.map(g=>`<option value="${g}" ${g===S.ram?'selected':''}>${g} GB</option>`).join('')}
function mix(){combo();picks()}
/* the picked model: the turtle, the board, the computers chart and the graph all follow it */
function setPick(k){S.pick=k;$('pick').value=k;const m=k&&mod(k);S.open='';S.all=false;S.tab=m&&m.run?'c':'b';S.mod=m&&!m.run&&Object.keys(m.v).length>2?k:DEF;S.allBars=false;$('mod').value=S.mod;hero();board();bars();combo();jump()}
function pickOpts(){const d=dev(S.dev),by=a=>a.sort((x,y)=>x.n.localeCompare(y.n,'en',{numeric:true})).map(m=>`<option value="${esc(m.k)}">${esc(m.n)}</option>`).join(''),a=D.mod.filter(m=>m.v[d.n]),b=D.mod.filter(m=>!m.v[d.n]&&m.e[d.i]),c=D.mod.filter(m=>!m.v[d.n]&&!m.e[d.i]);
 $('pick').innerHTML=`<option value=""></option><optgroup label="Tested on this computer">${by(a)}</optgroup>${b.length?`<optgroup label="Estimated speed">${by(b)}</optgroup>`:''}<optgroup label="No speed yet, or too big">${by(c)}</optgroup><optgroup label="Needs special software">${by([...MORE])}</optgroup>`;$('pick').value=S.pick}
function setDev(n){S.dev=n;S.open='';S.all=false;S.tab='b';pickOpts();$('dev').value=$('dev2').value=n;ramOpts();hero();seen();board();bars();mix();jump()}
function setTest(t){S.test=t;$('test').value=t;hero();board();jump()}
function setTab(t){S.tab=t;S.open='';S.all=false;board()}
function setMod(k){S.mod=k;S.allBars=false;$('mod').value=k;bars();jump()}
const G=['Desktop graphics cards','Laptop graphics cards','No separate graphics card','Macs','Mini PCs with big memory','Workstation and server cards','Several cards in one PC','Computers linked together','Phones'];
$('dev').innerHTML=$('dev2').innerHTML=$('fDev').innerHTML=G.map(g=>`<optgroup label="${g}">${D.dev.filter(d=>d.g===g).map(d=>`<option value="${esc(d.n)}">${esc(d.s[0].toUpperCase()+d.s.slice(1))}${d.v?', '+d.v+' GB':''}</option>`).join('')}</optgroup>`).join('');
$('test').innerHTML=[['Tests',Object.keys(TEST).filter(t=>!VOTE.includes(t))],['People’s votes',VOTE]].map(([g,a])=>`<optgroup label="${g}">${a.map(t=>`<option value="${t}">${TEST[t][0]}</option>`).join('')}</optgroup>`).join('');
$('gMod').innerHTML=[['Most machines tested',D.big.filter(b=>b.r.length>4)],['Fewer machines',D.big.filter(b=>b.r.length<5)]].map(([g,a])=>`<optgroup label="${g}">${a.map(b=>`<option value="${esc(b.k)}">${esc(mod(b.k).n)}</option>`).join('')}</optgroup>`).join('');
$('mod').innerHTML=D.mod.filter(m=>Object.keys(m.v).length>2).sort((a,b)=>a.n.localeCompare(b.n,'en',{numeric:true})).map(m=>`<option value="${esc(m.k)}">${esc(m.n)}</option>`).join('');
$('ax').innerHTML=[5,20,50,100,300].map(t=>`<span style="left:${pos(t)}%">${t}</span>`).join('')+`<span class="you" style="left:${pos(5)}%">you read</span>`;
$('dev').onchange=$('dev2').onchange=e=>setDev(e.target.value);
$('ram').onchange=e=>{S.ram=+e.target.value;hero();board();mix();jump()};
$('test').onchange=e=>setTest(e.target.value);
$('sort').onchange=e=>{S.sort=e.target.value;board()};
$('q').oninput=e=>{S.q=e.target.value;board()};
$('tabA').onclick=()=>setTab('a');$('tabB').onclick=()=>setTab('b');$('tabC').onclick=()=>setTab('c');
$('again').onclick=hero;$('pick').onchange=e=>setPick(e.target.value);
$('kFeel').innerHTML=FEEL.map(f=>`<span><i class="d" style="background:${f[1]}"></i>${f[2]}</span>`).join('');
$('mod').onchange=e=>setMod(e.target.value);
$('allBars').onclick=()=>{S.allBars=!S.allBars;bars()};
$('gMod').onchange=e=>{S.g=e.target.value;S.gAll=false;big()};$('gAll').onclick=()=>{S.gAll=!S.gAll;big()};
$('toHow').onclick=()=>{$('howS').open=true};
$('rankH').onclick=$('skills').onclick=e=>{const b=e.target.closest('button');if(b){S.sk=b.dataset.s;S.allTop=false;tops()}};
$('allTop').onclick=()=>{S.allTop=!S.allTop;tops()};
$('allPairs').onclick=()=>{S.allPairs=!S.allPairs;picks()};
$('cards').onclick=e=>{const b=e.target.closest('button');if(b){S.card=+b.dataset.c;S.allTop=false;tops()}};
$('mixw').oninput=e=>{S.w=e.target.value/e.target.max;mix()};
$('langs').onclick=e=>{const b=e.target.closest('button');if(b){S.lg=b.dataset.l;S.allTop=false;tops()}};
$('hMod').onclick=e=>{const b=e.target.closest('button');if(b){S.hm=+b.dataset.h;office()}};
$('oMod').onclick=e=>{const b=e.target.closest('button');if(b){S.om=b.dataset.om;ours()}};
$('blindL').onclick=e=>{const b=e.target.closest('[data-m]');if(b){setPick(b.dataset.m);scrollTo({top:0})}};
$('plot').onpointermove=$('plot').onpointerdown=tip;$('plot').onpointerleave=()=>{$('tip').hidden=true};
$('kinds').onclick=e=>{const b=e.target.closest('button');if(!b)return;const i=+b.dataset.i;S.off.has(i)?S.off.delete(i):S.off.add(i);bars()};
$('bars').onclick=$('pairs').onclick=e=>{const b=e.target.closest('[data-d]');if(b)setDev(b.dataset.d)};
$('mod').value=S.mod;
$('rankL').onclick=e=>{const b=e.target.closest('[data-m]');if(!b)return;const k=b.dataset.m;if(D.big.some(x=>x.k===k)){S.g=k;S.gAll=false;big();$('big').scrollIntoView()}else if(Object.keys(mod(k).v).length>2){setMod(k);$('every').scrollIntoView()}else{setPick(k);scrollTo({top:0})}};
$('rows').onclick=e=>{if(e.target.closest('a'))return;const pl=e.target.closest('[data-play]');if(pl){setPick(pl.dataset.play);scrollTo({top:0});return}
 const g=e.target.closest('[data-go]');
 if(g){setMod(g.dataset.go);$('every').scrollIntoView();return}
 if(e.target.closest('#more')){S.all=true;board();return}
 const r=e.target.closest('.row');if(!r)return;const k=r.dataset.k;S.open=S.open===k?'':k;board();
 const n=[...document.querySelectorAll('.row')].find(x=>x.dataset.k===k);if(n)n.querySelector('.nm').focus({preventScroll:true})};
/* the whole table, ready to paste into a spreadsheet */
const csv=()=>{const q=s=>/[",\n]/.test(s)?'"'+String(s).replace(/"/g,'""')+'"':s;
 return'model,maker,size_gb_4bit,score_percent_right,score_give_or_take,tests_behind_score,ranked,computer,tokens_per_second,slowest,fastest,tests,worked_out\n'+D.mod.flatMap(m=>D.dev.map(d=>{const v=m.v[d.n],x=spd(m,d);return x?[m.n,m.m,m.g,m.s.all??'',m.se??'',m.ns||0,m.q.all?'yes':'no',d.n,Math.round(x.t*10)/10,v?v.lo:'',v?v.hi:'',v?v.n:0,x.x?'yes':'no'].map(q).join(','):null}).filter(Boolean)).join('\n')+'\n'};
window.indexCsv=csv;
$('dev').value=$('dev2').value=S.dev;
$('findB').onclick=openFind;$('jump').onclick=e=>{if(e.target.closest('#findC'))openFind()};
$('fDev').onchange=e=>setF(e.target.value);$('fRead').onclick=readMe;
for(const[i,k,n]of[['fRam','ram',1],['fUse','use',0],['fW','w',1]])$(i).onclick=e=>{const b=e.target.closest('button');if(b){F[k]=n?+b.dataset.v:b.dataset.v;find();$(i).querySelector('[aria-pressed=true]').focus()}};
$('fA').onclick=e=>{const a=e.target.closest('.alt');if(a){F.w=+a.dataset.w;find();return}
 if(e.target.closest('#fGo')){S.w=F.w;S.test=F.u;$('test').value=F.u;S.my=F.dev;setDev(F.dev);S.ram=F.ram;$('ram').value=F.ram;mix();setPick(F.k);$('find').close();scrollTo({top:0,behavior:'instant'})}};
$('find').onclick=e=>{if(e.target===$('find'))$('find').close()};
if(READ.hit){S.dev=S.my=READ.hit.d.n;$('dev').value=$('dev2').value=S.dev}
/* greencube.app/local-ai-index?pc=rtx-3060&ram=32&model=qwen4-35b-a3b opens on that computer and model */
const slug=s=>s.toLowerCase().replace(/\+/g,' plus').replace(/×/g,'x').replace(/[^a-z0-9.]+/g,'-').replace(/^-|-$/g,''),ASK=new URLSearchParams(location.search),askD=ASK.get('pc')&&D.dev.find(d=>slug(d.s)===slug(ASK.get('pc'))),askM=ASK.get('model')&&ALL.find(m=>slug(m.n)===slug(ASK.get('model')));
const linkTo=()=>{const d=dev(S.dev),m=S.pick&&mod(S.pick);return'https://greencube.app/local-ai-index?pc='+slug(d.s)+(S.ram!==d.r0?'&ram='+S.ram:'')+(m?'&model='+slug(m.n):'')};
$('copyL').onclick=async()=>{const b=$('copyL'),u=linkTo();try{await navigator.clipboard.writeText(u);b.textContent='Link copied'}catch(e){prompt('Copy this link',u)}setTimeout(()=>b.textContent='Copy link to this',2200)};
window.indexPage={S,setDev,setPick,choose,matchChip,spd,mod,dev,fit,D};
pickOpts();ramOpts();hero();seen();board();tops();blind();big();bars();mix();apps();ours();jump();
if(askD){setDev(askD.n);const g=+ASK.get('ram');if(askD.r.includes(g)){S.ram=g;$('ram').value=g;hero();board();mix();jump()}}if(askM)setPick(askM.k);
let lw=$('plot').clientWidth;const ro=new ResizeObserver(()=>{const w=$('plot').clientWidth;if(w&&w!==lw){lw=w;combo()}});ro.observe($('plot'));
/* every drop-down opens our own list: always white, and you can type to search. Phones keep their own */
let PO=null;
function shut(f){if(!PO)return;const{el,sel}=PO;PO=null;el.remove();if(f)sel.focus({preventScroll:true})}
function pop(sel,ch=''){shut();const el=document.createElement('div'),many=sel.options.length>12;el.className='pop';el.setAttribute('popover','manual');
 el.innerHTML=(many?'<input type="search" placeholder="Type to search" aria-label="Search this list" autocomplete="off" spellcheck="false">':'')+`<div class="li" role="listbox" tabindex="0" aria-label="${esc(sel.getAttribute('aria-label')||'Choose')}"></div>`;
 (sel.closest('dialog')||document.body).append(el);if(el.showPopover)el.showPopover();PO={el,sel,y:(sel.closest('.pick')||sel).getBoundingClientRect().top};
 const li=el.querySelector('.li'),inp=el.querySelector('input'),on=(b,c)=>{const o=li.querySelector('.on');if(o)o.classList.remove('on');if(b){b.classList.add('on');if(c)b.scrollIntoView({block:c})}};
 const draw=q=>{const w=q.toLowerCase().split(/\s+/).filter(Boolean);li.innerHTML=[...sel.children].map(g=>{const grp=g.tagName==='OPTGROUP',os=(grp?[...g.children]:[g]).filter(o=>o.textContent&&w.every(x=>(o.textContent+' '+(grp?g.label:'')).toLowerCase().includes(x)));return os.length?(grp?`<p>${esc(g.label)}</p>`:'')+os.map(o=>`<button type="button" role="option" tabindex="-1" data-i="${o.index}" aria-selected="${o.index===sel.selectedIndex}">${esc(o.textContent)}</button>`).join(''):''}).join('')||'<p>Nothing with that name.</p>';on((q?null:li.querySelector('[aria-selected=true]'))||li.querySelector('button'),q?'nearest':'center')};
 const r=(sel.closest('.pick')||sel).getBoundingClientRect(),w=Math.min(innerWidth-24,many?Math.max(320,Math.min(r.width,420)):Math.max(190,Math.min(r.width,420))),below=innerHeight-r.bottom-18,above=r.top-18,up=below<260&&above>below;
 Object.assign(el.style,{width:w+'px',left:Math.max(12,Math.min(r.left,innerWidth-w-12))+'px',maxHeight:Math.min(400,Math.max(180,up?above:below))+'px',top:up?'auto':r.bottom+6+'px',bottom:up?innerHeight-r.top+6+'px':'auto'});
 if(inp)inp.value=ch;draw(ch);(inp||li).focus({preventScroll:true});
 const take=b=>{if(!b)return;const i=+b.dataset.i;shut(1);if(i!==sel.selectedIndex){sel.selectedIndex=i;sel.dispatchEvent(new Event('change',{bubbles:true}))}};
 if(inp)inp.oninput=()=>draw(inp.value);li.onclick=e=>take(e.target.closest('button'));li.onpointermove=e=>{const b=e.target.closest('button');if(b&&!b.classList.contains('on'))on(b)};
 el.onkeydown=e=>{const a=[...li.querySelectorAll('button')],i=a.findIndex(b=>b.classList.contains('on'));if(e.key==='Escape'){e.preventDefault();e.stopPropagation();shut(1)}else if(e.key==='Tab'){e.preventDefault();shut(1)}else if(e.key==='Enter'){e.preventDefault();take(a[i])}else if(e.key==='ArrowDown'||e.key==='ArrowUp'){e.preventDefault();on(a[Math.max(0,Math.min(a.length-1,i+(e.key==='ArrowDown'?1:-1)))],'nearest')}}}
if(!matchMedia('(pointer:coarse)').matches)for(const sel of document.querySelectorAll('select')){
 sel.addEventListener('mousedown',e=>{if(e.button)return;e.preventDefault();if(PO&&PO.sel===sel)shut(1);else pop(sel)});
 sel.addEventListener('keydown',e=>{if(e.ctrlKey||e.metaKey)return;if([' ','Enter','ArrowDown','ArrowUp'].includes(e.key)){e.preventDefault();pop(sel)}else if(e.key.length===1&&!e.altKey){e.preventDefault();pop(sel,sel.options.length>12?e.key:'')}})}
addEventListener('pointerdown',e=>{if(PO&&!PO.el.contains(e.target)&&e.target!==PO.sel)shut()},true);
/* a small nudge of the page moves the list along, a real scroll closes it */
addEventListener('scroll',e=>{if(!PO||PO.el.contains(e.target))return;const y=(PO.sel.closest('.pick')||PO.sel).getBoundingClientRect().top-PO.y;if(Math.abs(y)>80)shut();else PO.el.style.transform=`translateY(${y}px)`},true);addEventListener('resize',()=>shut());
}

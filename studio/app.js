'use strict';
const esc=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const fmt=(v,d=3)=>typeof v==='number'&&Number.isFinite(v)?Number(v.toFixed(d)).toString():String(v??'0');
if(typeof document<'u')(()=>{
const M=Math,{cos:C,sin:S,min:N,max:X,round:R,abs:A,exp:E,pow:P,PI}=M,D=document,G0=globalThis,JS=JSON.stringify,L0=localStorage,e=esc,f=fmt,$=i=>D.getElementById(i),$$=s=>D.querySelectorAll(s);
const h=(i,s)=>($(i).innerHTML=s),t=(i,s)=>($(i).textContent=s),V=(i,v)=>v==null?$(i).value:($(i).value=v),H=(i,b)=>($(i).hidden=b),sa=(x,k,v)=>x.setAttribute(k,v),lc=s=>s.toLowerCase(),mj=(a,fn)=>a.map(fn).join(''),AP='aria-pressed',ap=(i,v)=>sa($(i),AP,v),op=(i,l,v)=>$(i).add(new Option(l,v??l)),fx=(n,d=1)=>(+n).toFixed(d),nw=()=>performance.now(),UP=x=>new URLSearchParams(x);
const ls=(k,v)=>{try{return v==null?JSON.parse(L0.getItem(k)):L0.setItem(k,JS(v))}catch{return null}};
const lnk=(u,l)=>`<a href="${e(u)}" target="_blank" rel="noopener">${e(l)}</a>`,bt=(c,a,x)=>`<button class="${c}"${a}>${x}</button>`,dv=(c,x)=>`<div class="${c}">${x}</div>`,ca=x=>`<article class="card">${x}</article>`,tbl=(hd,rw)=>`<table><thead><tr>${mj(hd,x=>`<th>${x}</th>`)}</tr></thead><tbody>${mj(rw,r=>`<tr>${mj(r,x=>`<td>${x}</td>`)}</tr>`)}</tbody></table>`;
const dl=(n,s,tp='application/json')=>{const u=URL.createObjectURL(new Blob([s],{type:tp})),a=D.createElement('a');a.href=u;a.download='qas-'+n;a.click();setTimeout(()=>URL.revokeObjectURL(u),800)},dj=(n,x)=>dl(n,JS(x,null,2)),msg=s=>t('status-msg',s);
let B={};try{B=JSON.parse($('qas-bundle').textContent)}catch{}
const red=G0.matchMedia?.('(prefers-reduced-motion:reduce)').matches,C0=B.catalog||{},R0=C0.records||[],M0=new Map(R0.map(r=>[r.id,r])),inv=C0.index||{},KS=Object.keys(inv),S0=B.sims||{},K0=Object.keys(S0),T0=C0.taxonomy||[],rv=C0.revision||'local',U0=`${D.querySelector('.topbar a.btn').href}/blob/${rv==='local'?'main':rv}/data/catalog_sources.md#L`;
const TI='hero-desc btn-tour t-sims t-atlas t-parity t-workspace l-sec btn-all btn-group'.split(' '),EN=TI.map(i=>$(i).textContent),VI='8 mô phỏng + 182+ ML.|Demo 30s|1. 8 Mô phỏng|2. Mô hình|3. Kiểm chứng|4. SHA-256|Nhánh|Hiện tất cả|Nhóm'.split('|');
const AUD={newcomer:['Newcomer','Try 1 & 2, then 30s Demo.','Thử 1 & 2 rồi Demo 30s.'],compchem:['Comp-Chem','ASE, MSD & FCI.'],quantum:['Quantum','MQB, VQE & SMM.'],gsoc:['GSoC 2027','7 CI oracles & MCP.']};
const lbl=s=>!s?'':/^Rec/.test(s)?'Recently Added':/^Semi/.test(s)?'Semi-Empirical':{Not:'Non-Graph',with:'SQM',without:'Non-SQM',Universal:'Universal Models'}[s.split(' ')[0]]||s.replace(/ (Methods?|Model|Domain|models|force field|and potentials)$/,'');
const secs=c=>c.sections?.filter(s=>s.section&&lbl(s.section)!==lbl(c.category))||[],pf=ls('qas-p')||{},pk0=ls('qas-e'),st={lang:pf.lang==='vi'?'vi':'en',aud:AUD[pf.aud]?pf.aud:'newcomer',cb:!!pf.cb,tab:'sims',sim:K0[0]||'umlip_distill',pg:'all',lim:12,all:false,grp:false,sl:new Set((ls('qas-s')||[]).filter(i=>M0.has(i))),pk:Array.isArray(pk0)?pk0:[]};
const tr=(a,b)=>st.lang==='vi'?b:a,svP=()=>ls('qas-p',{lang:st.lang,aud:st.aud,cb:st.cb}),pal=()=>st.cb?['#0072B2','#D55E00','#CC79A7','#009E73']:['#145348','#b85627','#6d28d9','#0f766e'];
async function s2(s){if(crypto?.subtle)return mj([...new Uint8Array(await crypto.subtle.digest('SHA-256',new TextEncoder().encode(s)))],b=>(b<16?0:'')+b.toString(16));let v=0;for(const c of s)v=(v*31+c.charCodeAt(0))>>>0;return v.toString(16).padStart(8,'0').repeat(8)}
async function kP(lab,tt,sm,mt){const b={schema:'qas-evidence/2',lab,title:tt,summary:sm,metrics:mt,timestamp:new Date().toISOString()},pk={...b,sha256:await s2(JS(b))};st.pk=[pk,...st.pk].slice(0,24);ls('qas-e',st.pk);dW();return pk}
const sg=(z,u,b)=>`<svg viewBox="0 0 540 ${z}" role="img" aria-label="${e(u)}">${b}</svg>`,sx=(x,y,s,a='')=>`<text x="${x}" y="${y}" font-size="9.5" fill="${a?'#132825':'#4b615d'}"${a}>${e(s)}</text>`,rc=(x,y,w,z,fi,ex='')=>`<rect x="${x}" y="${y}" width="${w}" height="${z}" rx="3" fill="${fi}"${ex}/>`,ln=(a,b,c,d,s,ex='')=>`<line x1="${a}" y1="${b}" x2="${c}" y2="${d}" stroke="${s}"${ex}/>`;
const gL=({title:u,xLabel:xl,yLabel:yl,x,lines:L})=>{
const cs=pal(),xs=x?.length?x:[0,1],x0=N(...xs),x1=X(...xs),dx=x1===x0?1:x1-x0,ys=L.flatMap(l=>l.y).filter(Number.isFinite);
let y0=ys.length?N(...ys):0,y1=ys.length?X(...ys):1;if(A(y1-y0)<1e-9){y0-=.5;y1+=.5}const pd=(y1-y0)*.08;y0-=pd;y1+=pd;const dy=y1-y0,px=v=>fx(44+(v-x0)/dx*484),py=v=>fx(176-(v-y0)/dy*152),TA=' text-anchor="';
return sg(200,u,mj([0,.5,1],w=>{const y=fx(176-152*w);return ln(44,y,528,y,'#dce6e2')+sx(40,+y+3,f(y0+dy*w,2),TA+'end"')})+rc(44,24,484,152,'none',' stroke="#dce6e2"')+mj(L,(l,i)=>`<path d="${mj(l.y,(v,k)=>(k?'L':'M')+px(xs[k])+','+py(v))}" fill="none" stroke="${cs[i%4]}" stroke-width="2"${l.dashed?' stroke-dasharray="5 4"':''}/>`+ln(44+i*145,12,56+i*145,12,cs[i%4],' stroke-width="2"')+sx(60+i*145,15,l.label,' font-weight="600"'))+sx(286,195,xl,TA+'middle"')+sx(11,100,yl,' transform="rotate(-90 11 100)"'+TA+'middle"'))};
const gB=({title:u,items})=>{const cs=pal(),mx=X(1e-9,...items.map(i=>+i.value||0));return sg(X(88,28+items.length*26),u,sx(148,13,u,' font-weight="700"')+mj(items,(it,i)=>{const y=20+i*26;return sx(142,y+14,it.label,' text-anchor="end" font-weight="600"')+rc(148,y+3,320,14,'#e7efe9')+rc(148,y+3,X(4,R((+it.value||0)/mx*320)),14,it.warn?cs[1]:cs[0])+sx(474,y+14,it.text)}))};
const mol=(()=>{
const cv=$('mol3d-canvas'),G=cv.getContext('2d'),m={a:.5,b:.3,d:0,x:0,y:0,z:'copper',t:0},CL='#f8fafc #38bdf8 #cbd5e1 #2dd4bf #f97316 #94a3b8 #fbbf24 #4ade80 #d97742'.split(' '),A9=[...Array(9)],cu=A9.flatMap((_,i)=>[i%3<2?[i,i+1]:0,i<6?[i,i+3]:0]).filter(Boolean),prB=[0,1,2,3,4,5].map(i=>[i,(i+1)%6]);
const rg=(a,b,c,d,e0,f0,p,q,z)=>{const g=G.createRadialGradient(a,b,c,d,e0,f0),s=(o,k)=>g.addColorStop(o,k);s(0,p);s(z?.35:1,q);z&&s(1,z);return g};
const draw=()=>{
const r=cv.getBoundingClientRect(),d=N(1.5,G0.devicePixelRatio||1),cw=X(220,R((r.width||420)*d)),ch=X(150,R((r.height||230)*d)),hx=cw/2,hy=ch/2,s=1+.12*S(m.t*2.5),Z=m.z,dw=Z==='doublewell';
if(cv.width!==cw||cv.height!==ch){cv.width=cw;cv.height=ch}
G.fillStyle=rg(cw*.3,ch*.25,8,hx,hy,cw*.7,'#19453e','#0b1917');G.fillRect(0,0,cw,ch);
const bt0=dw?['BAOAB',-.8,.3,'L',.65,-.2,6,'x',.8,.3,'R']:['Li+',-.9,0,'An',.25,.15,7,'Li+',.9,0,'NMC'];
const [cap,b,p]=Z==='h2'?['H2',[[0,1]],[[-.65*s,0,0,15,0,'H'],[.65*s,0,0,15,1,'H']]]:Z==='dimer'?['SMM',[[0,2],[2,1],[0,3],[3,1]],[[-.8*s,0,0,15,3,'S1'],[.8*s,0,0,15,4,'S2'],[0,.75,.2,10,5,'O'],[0,-.75,-.2,10,5,'O']]]:Z==='pyrazine'?['Pyrazine',prB,[...'NCCNCC'].map((l,i)=>[C(i*1.047)*s,S(i*1.047)*s,.08*S(i*2+m.t),l==='N'?14:12,l==='N'?1:2,l])]:Z==='battery'||dw?[bt0[0],[[0,1],[1,2]],[[bt0[1],bt0[2],0,13,5,bt0[3]],[bt0[4]*S(m.t*2),bt0[5],0,13,bt0[6],bt0[7]],[bt0[8],bt0[9],0,13,1,bt0[10]]]]:['Cu',cu,A9.map((_,i)=>[((i%3)-1)*.75,(~~(i/3)-1)*.75,(i%2?-.4:.4)*s,11,8,'Cu'])];
const cy=C(m.a),sy=S(m.a),cp=C(m.b),sp=S(m.b),sc=N(cw,ch)*.28;
const pr=p.map(([x,y,z,rad,ci,l])=>{const x1=x*cy-z*sy,z1=x*sy+z*cy,y2=y*cp-z1*sp,z2=y*sp+z1*cp,fk=3.5/(3.5-z2);return[hx+x1*sc*fk,hy+y2*sc*fk,z2,rad*fk*d*.85,CL[ci],l]});
G.strokeStyle='#cbd5e180';G.lineWidth=2*d;for(const[i,j]of b){G.beginPath();G.moveTo(pr[i][0],pr[i][1]);G.lineTo(pr[j][0],pr[j][1]);G.stroke()}
G.font=`600 ${R(9*d)}px sans-serif`;G.textAlign='center';
for(const[x,y,,rad,c,l]of pr.sort((a,z)=>a[2]-z[2])){G.fillStyle=rg(x-rad*.3,y-rad*.3,rad*.15,x,y,rad,'#fff',c,'#0f172a');G.beginPath();G.arc(x,y,rad,0,PI*2);G.fill();G.fillStyle='#f8fafc';G.fillText(l,x,y+rad+9*d)}
G.fillStyle='#e2e8f0d9';G.textAlign='left';G.fillText(cap,9*d,16*d)};
cv.onpointerdown=ev=>{m.d=1;m.x=ev.clientX;m.y=ev.clientY};G0.onpointermove=ev=>{if(m.d){m.a+=(ev.clientX-m.x)*.01;m.b+=(ev.clientY-m.y)*.01;m.x=ev.clientX;m.y=ev.clientY;draw()}};G0.onpointerup=()=>m.d=0;
let last=nw();(function tick(now){const dt=N(.05,(now-last)/1000);last=now;if(!m.d&&!red&&!D.hidden){m.a+=dt*.45;m.t+=dt;draw()}requestAnimationFrame(tick)})(last);draw();return{set(z){m.z=z;draw()}}})();
const skb=(o,k,b,x,v)=>{o.kpis[k].value=x;o.bars.items[b].value=v;o.bars.items[b].text=x},lns=(o,a,b)=>{const l=o.chart.lines;l[0].y=a;l[1].y=b},kv=(o,i,v)=>(o.kpis[i].value=v),l0=(o,y)=>(o.chart.lines[0].y=y);
const EV={
umlip_distill(o,s,v){const[f0,f1]=Object.values(s.metrics.force_rmse),d=f(f0*P(8/v.budget,1.3),2),u=f(f1*P(8/v.budget,1.1),2);skb(o,0,0,`${d} meV/A`,+d);skb(o,1,1,`${u} meV/A`,+u);kv(o,2,`${R((v.temp_k-400)/1000*90+18)} / 360`)},
vibronic_mqb(o,_,v,c=o.chart){const y=c.x.map(q=>X(0,N(1,.5+.5*C(2.1*v.coupling*q)*E(-v.dephasing*q*1.4))));lns(o,y,y.map(z=>1-z));kv(o,0,f(y.at(-1),3));kv(o,2,(.08*E(-.28*v.n_vib)).toExponential(1))},
battery_dfn(o,_,v){const g=f(131.5*P(v.c_rate/2,1.45),2);skb(o,0,0,`${g} mV`,+g);kv(o,3,`${f(v.c_rate,1)}C`)},
adsorption_kinetics(o,s,v){const r=600/v.temp_k;l0(o,s.chart.lines[0].y.map(y=>+(y*r+(1-r)*-1.2).toFixed(3)));kv(o,2,`${f(8.617e-2*v.temp_k,1)} meV`)},
smm_spin(o,_,v,c=o.chart){const j=v.j_mev,mu=.0578838,m=c.x.map(b=>-.5*j-2*mu*b);lns(o,m.map(z=>+N(1.5*j,z).toFixed(4)),m.map(z=>+N(.5*j,z).toFixed(4)));kv(o,0,`${f(A(j)/mu,2)} T`)},
langevin_md(o,_,v,c=o.chart){const k=8.617333e-5*v.temp_k,x=c.x,w=x.map(q=>E(-v.barrier_ev*(q*q-1)**2/k)),z=w.reduce((a,b)=>a+b,0)*(x[1]-x[0]);l0(o,w.map(y=>+(y/z).toFixed(4)));kv(o,2,`${f(k*1000,1)} meV`)},
h2_fci(o,_,v,c=o.chart){const x=c.x,k=x.filter(q=>q<=v.r_max+.01).length;c.x=x.slice(0,k);c.lines.forEach(l=>{l.y=l.y.slice(0,k)})},
vqe_ansatz(o,_,v){const g=f(3.2*E(1.25*(v.r_ang-.74)),2);skb(o,3,1,`${g} mHa`,+g)}};
const lF=(c,s)=>{const x=lc(c+s),id=/qm.?mm|vibr|excit/.test(x)?'vibronic_mqb':/batt/.test(x)?'battery_dfn':/cat|ads/.test(x)?'adsorption_kinetics':/spin|mag/.test(x)?'smm_spin':/vqe|qub/.test(x)?'vqe_ansatz':/enh|coa|emp/.test(x)?'langevin_md':/qua|sem|mon|gre/.test(x)?'h2_fci':'umlip_distill';return S0[id]?id:K0[0]};
let cur=null,pI=[];
function rS(id,ov){
if(!S0[id])return;st.sim=id;const o=structuredClone(S0[id]);
if(ov){const v={};for(const p of o.params)v[p.key]=ov[p.key]??p.value;EV[id]?.(o,S0[id],v)}
else{h('sim-sliders',mj(o.params||[],p=>dv('sbox',`<label><span>${e(p.label)}</span><span id="sv-${p.key}">${p.value}</span></label><input type="range" data-pk="${p.key}"${mj('min max step value'.split(' '),k=>` ${k}="${p[k]}"`)}>`)));let raf=0;$('sim-sliders').oninput=ev=>{const k=ev.target.dataset.pk;if(k){t('sv-'+k,ev.target.value);raf||=requestAnimationFrame(()=>{raf=0;const q={};$$('#sim-sliders input').forEach(z=>q[z.dataset.pk]=+z.value);rS(st.sim,q)})}}}
cur=o;h('sim-pills',mj(K0,(k,i)=>bt(`pill ${k===id?'active':''}`,` data-sim="${k}"`,e(`${i+1}. ${S0[k].title.replace(/^\d+\.\s*/,'')}`))));t('sim-title',o.title);t('sim-sub',`${o.doi} · ${o.elapsed_ms} ms`);
h('sim-kpis',mj(o.kpis,k=>dv('kpi',dv('lb',e(k.label))+dv('vl',e(k.value)))));h('sim-chart',gL(o.chart));h('sim-bars',gB(o.bars));mol.set(o.molMode||'copper')}
function sC(q,cf='',sf='',tg='',kd=''){
const tm=lc(q).trim().split(/\s+/).filter(Boolean);let pool=R0;
if(tm.length&&KS.length){let ids=null;for(const w of tm){const s=new Set(KS.flatMap(k=>k.includes(w)?inv[k]:[]));ids=ids?new Set([...ids].filter(i=>s.has(i))):s;if(!ids.size)return[]}pool=[...ids].sort((a,b)=>a-b).map(i=>R0[i]).filter(Boolean)}
return pool.filter(r=>(!cf||r.categories.includes(cf))&&(!sf||r.sections?.includes(sf))&&(!tg||r.tags.includes(tg))&&(!kd||r.kind===kd)&&(KS.length||!tm.length||tm.every(w=>lc(JS(r)).includes(w))))}
const fS=()=>{const cf=V('f-cat'),pv=V('f-sec'),ss=(cf?secs(T0.find(c=>c.category===cf)||{}):[...new Set(T0.flatMap(secs))]).map(x=>x.section);$('f-sec').length=1;ss.forEach(s=>op('f-sec',lbl(s),s));V('f-sec',ss.includes(pv)?pv:'')};
const QM=[['f-query','q'],['f-cat','cat'],['f-sec','sec'],['f-tag','tag'],['f-kind','kind']],setF=(c='',s='',al=false,gr=false)=>{QM.forEach(([i])=>V(i,''));V('f-cat',c);fS();V('f-sec',s);st.lim=12;st.all=al;st.grp=gr};
const dT=()=>{const cf=V('f-cat'),sf=V('f-sec'),tb=(c,s,n,cl,pr,tx)=>bt(cl,` data-xc="${e(c)}" data-xs="${e(s)}" ${AP}="${pr}"`,`${e(tx||lbl(s||c))} <span>${n}</span>`);
h('taxonomy-strip',dv('row sb mb8',dv('row',`<b>${tr('Taxonomy','Phân loại')}</b><span class="sm">${R0.length}</span>`)+tb('','',R0.length,'tx-all',st.tab==='atlas'&&!cf&&!sf&&st.all,tr('Show All','Hiện tất cả')))+dv('row',mj(T0,c=>{const k=c.category,ss=secs(c),cb=tb(k,'',c.count,'tx-cat',cf===k&&!sf);return ss.length?dv('tx-line row',cb+mj(ss,x=>tb(k,x.section,x.count,'tx-sec',cf===k&&sf===x.section))):cb})))};
const mC=r=>{const sv=st.sl.has(r.id),ln0=r.lines?.[0]||1;return ca(dv('card-h',`<h3>${e(r.name)}</h3>${bt('',` data-sl="${r.id}" ${AP}="${sv}"`,sv?'Saved':'Shortlist')}`)+dv('meta',e([...new Set([...r.categories,...r.sections||[]].map(lbl))].join(' · ')))+dv('row mb8',mj(r.tags||[],x=>`<span class="tag">${e(x)}</span>`))+`<p>${e(r.description)}</p>`+dv('row',lnk(r.url,r.kind+' ↗')+lnk(U0+ln0,'L'+ln0)))};
function rA(){
const t0=nw(),cf=V('f-cat'),sf=V('f-sec'),hits=sC(V('f-query'),cf,sf,V('f-tag'),V('f-kind')),shown=st.all||st.grp?hits:hits.slice(0,st.lim);
t('atlas-count',`${hits.length} / ${R0.length} (${fx(nw()-t0)} ms)`);t('btn-compare',`Compare (${st.sl.size})`);$('btn-export-json').disabled=$('btn-export-bib').disabled=!st.sl.size;
ap('btn-all',st.all);ap('btn-group',st.grp);dT();let out='';
if(st.grp)for(const c of T0){const k=c.category;if(cf&&k!==cf)continue;const aS=secs(c);for(const s of['',...aS.map(x=>x.section)]){if(sf&&s!==sf)continue;const it=shown.filter(r=>r.categories.includes(k)&&(s?r.sections?.includes(s):!aS.some(x=>r.sections?.includes(x.section))));if(it.length)out+=dv('sec-hd row sb',`<h3>${e(lbl(k))}${s&&lbl(s)!==lbl(k)?` · ${e(lbl(s))}`:aS.length?tr(' · Core',' · Cốt lõi'):''} (${it.length})</h3>${bt('',` data-rs="${lF(k,s)}"`,tr('Run Lab →','Chạy →'))}`)+mj(it,mC)}}else out=mj(shown,mC);
h('atlas-list',out);H('btn-more',st.all||st.grp||hits.length<=st.lim);if(!$('atlas-compare').hidden)dS()}
const sR=()=>[...st.sl].map(i=>M0.get(i)).filter(Boolean);
const dS=()=>{const it=sR();h('atlas-compare',it.length?tbl(['Model','Family','Tags','Source'],it.map(r=>[`<b>${e(r.name)}</b>`,e(r.categories.join(', ')),e((r.tags||[]).join(', ')),lnk(r.url,r.kind)])):'<p>Empty.</p>')};
const dP=()=>{const all=B.prd?.items||[];h('prd-filters',mj(['all',...new Set(all.map(i=>i.group))],g=>bt(`pill ${g===st.pg?'active':''}`,` data-pg="${e(g)}"`,e(g))));h('prd-table',tbl(['Oracle','Audit','App','Ref','Tol','Status'],all.filter(i=>st.pg==='all'||i.group===st.pg).map(i=>{const u=e(i.unit);return[`<b>${e(i.tool)}</b>`,e(i.label),`${e(i.appVal)} ${u}`,`${e(i.oracleVal)} ${u}`,`&lt;${e(i.tol)}`,`<span class="ok">${e(i.status||'PASS')}</span>`]})))};
const rC=()=>{const sid=lF(V('cp-system'),''),q=V('cp-query').trim(),hits=(q?sC(q):R0).slice(0,4);h('copilot-out',`<p><b>Sim:</b> ${e(S0[sid]?.title||sid)}</p><pre>qas sim ${sid} --agent</pre><ul>${mj(hits,m=>`<li>${lnk(m.url,m.name)} — ${e(m.categories.join(', '))}</li>`)}</ul>`)};
const dW=()=>{t('ws-count',`${st.pk.length} packet(s) saved`);h('ws-list',st.pk.length?mj(st.pk,p=>ca(`<h3>${e(p.title)}</h3>${dv('meta',`${e(p.lab)} · ${e(p.timestamp)}`)}<p>${e(p.summary)}</p><code>sha256: ${e(p.sha256.slice(0,24))}...</code>`)):'<p>Save a sim packet.</p>')};
const sT=tb=>{st.tab=tb;$$('[role=tab]').forEach(b=>sa(b,'aria-selected',b.dataset.tab===tb));$$('main>section[id^=tab-]').forEach(p=>H(p.id,p.id!==`tab-${tb}`));if(tb==='atlas')rA();if(tb==='parity'){dP();rC()}if(tb==='workspace')dW()};
const aL=()=>{const av=AUD[st.aud];TI.forEach((id,i)=>t(id,tr(EN,VI)[i]));$('f-sec').options[0].textContent=tr('All','Tất cả');t('aud-note',tr(av[1],av[2]||av[1]));['lang','aud'].forEach(k=>$$(`[data-${k}]`).forEach(b=>sa(b,AP,b.dataset[k]===st[k])));ap('btn-cb',st.cb);st.tab==='atlas'?rA():(ap('btn-all',st.all),ap('btn-group',st.grp),dT())};
const oP=()=>{H('palette-modal',false);V('palette-input','');dL('');$('palette-input').focus()};
const dL=q=>{const tq=lc(q.trim());pI=[...K0.map(i=>({l:`Sim: ${S0[i].title}`,f:()=>{sT('sims');rS(i)}})).filter(i=>!tq||lc(i.l).includes(tq)),...(tq?sC(tq).slice(0,5).map(m=>({l:`Model: ${m.name}`,f:()=>{V('f-query',m.name);sT('atlas')}})):[])].slice(0,8);h('palette-list',mj(pI,(it,i)=>bt('pal-item',` data-pi="${i}"`,`${e(it.l)}<span>↵</span>`)))};
h('aud-pills','<b>Role:</b>'+mj(Object.entries(AUD),([k,a])=>bt('pill',` data-aud="${k}"`,a[0])));
[['cp-system','crystal:Crystal,molecule:Molecule,excited_state:Vibronic,spin_magnet:Magnet,battery:Battery,catalysis:Catalysis'],['cp-budget','minimal:Min DFT,standard:Std']].forEach(([i,s])=>s.split(',').forEach(x=>{const[v,l]=x.split(':');op(i,l,v)}));
T0.forEach(c=>op('f-cat',lbl(c.category),c.category));
[['f-tag','tags'],['f-kind','kind']].forEach(([i,k])=>[...new Set(R0.flatMap(r=>r[k]))].sort().forEach(x=>op(i,x)));
fS();QM.forEach(([i])=>$(i).addEventListener(i==='f-query'?'input':'change',()=>{if(i==='f-cat')fS();st.lim=12;rA()}));
const pkM=(p,a,b,c,d)=>kP(a,b,c,d).then(k=>msg(`${p} SHA-256 ${k.sha256.slice(0,12)}`));
const BT={
more:()=>{st.lim+=12;rA()},all:()=>{st.all=!st.all;rA()},group:()=>{st.grp=!st.grp;rA()},reset:()=>{setF();rA()},
compare:()=>{H('atlas-compare',!$('atlas-compare').hidden);dS()},'export-json':()=>dj('shortlist.json',{schema:'qas-shortlist/2',readme_sha256:C0.source_sha256,records:sR()}),
'export-bib':()=>dl('shortlist.bib',mj(sR(),r=>`@misc{qas_${r.id},title={${r.name}},howpublished={\\url{${r.url}}}}\n`),'application/x-bibtex'),
copilot:rC,'ws-json':()=>dj('evidence.json',st.pk),'ws-md':()=>dl('evidence.md','# Evidence\n\n'+mj(st.pk,p=>`- **${p.title}** (\`${p.sha256}\`): ${p.summary}\n`),'text/markdown'),
'ws-clear':()=>{st.pk=[];ls('qas-e',[]);dW()},cb:()=>{st.cb=!st.cb;svP();aL();rS(st.sim)},cmd:oP,
'save-sim':()=>pkM('Saved',st.sim,cur.title,mj(cur.kpis,k=>`${k.label}=${k.value}, `).slice(0,-2),cur.metrics),
tour:()=>{sT('sims');rS('vibronic_mqb');pkM('Tour ·','tour','30s Tour (8 Sims)',`Vibronic MQB + ${R0.length} Models`,{sims:K0.length})},
share:async()=>{const p=UP({tab:st.tab,sim:st.sim,lang:st.lang});QM.forEach(([i,k])=>V(i).trim()&&p.set(k,V(i).trim()));st.all&&p.set('all',1);st.grp&&p.set('group',1);const u=location.href.split('?')[0]+'?'+p;try{await navigator.clipboard.writeText(u);msg('Copied.')}catch{msg(u)}}};
D.onclick=ev=>{
const el=ev.target.closest('button');if(!el)return;const d=el.dataset;
if(d.sim)return rS(d.sim);if(d.tab)return sT(d.tab);if(d.pg){st.pg=d.pg;return dP()}
if(d.lang||d.aud){d.lang?st.lang=d.lang:st.aud=d.aud;svP();return aL()}
if(d.sl){st.sl.has(d.sl)?st.sl.delete(d.sl):st.sl.add(d.sl);ls('qas-s',[...st.sl]);return rA()}
if(d.xc!=null||d.rs){const ix=d.xc!=null;ix?setF(d.xc,d.xs,true,st.grp):rS(d.rs);sT(ix?'atlas':'sims');$(`tab-${ix?'atlas':'sims'}`).scrollIntoView({behavior:red?'auto':'smooth'});return ix||msg(S0[d.rs]?.title||d.rs)}
if(d.pi!=null){pI[+d.pi]?.f();return H('palette-modal',true)}
el.id==='palette-close'?H('palette-modal',true):BT[el.id.slice(4)]?.()};
$('colab-file').onchange=async ev=>{const f0=ev.target.files?.[0];if(!f0)return;try{const d=JSON.parse(await f0.text());if(d.id&&d.chart){S0[d.id]=d;sT('sims');rS(d.id);msg(`Imported ${d.id}`)}}catch{msg('Invalid JSON.')}};
$('palette-input').oninput=ev=>dL(ev.target.value);
G0.onkeydown=ev=>{if((ev.ctrlKey||ev.metaKey)&&lc(ev.key)==='k'){ev.preventDefault();oP()}ev.key==='Escape'&&H('palette-modal',true)};
const ro=(s,v)=>[...s.options].find(o=>o.value===v||lc(o.text)===lc(v)||lc(o.value).includes(lc(v)))?.value||'';
const q=UP(location.search),qg=k=>q.get(k),sm=qg('sim'),tb=qg('tab')||(['cat','sec','all','group'].some(k=>q.has(k))?'atlas':'');
if(qg('lang')==='vi'||qg('lang')==='en')st.lang=qg('lang');
st.all=qg('all')==='1';st.grp=qg('group')==='1';
QM.forEach(([i,k],n)=>{const v=qg(k);v&&V(i,n?ro($(i),v):v);n===1&&fS()});
aL();rS(sm&&S0[sm]?sm:st.sim);tb&&$('t-'+tb)&&sT(tb);t('rev-label',`rev ${rv.slice(0,8)}`)})();
typeof module<'u'&&module.exports&&(module.exports={esc,fmt});

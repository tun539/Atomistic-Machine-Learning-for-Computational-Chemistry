'use strict';
const {spawn}=require('node:child_process'),fs=require('node:fs'),http=require('node:http'),net=require('node:net'),os=require('node:os'),P=require('node:path');
const M={html:'text/html',js:'text/javascript',css:'text/css',svg:'image/svg+xml',json:'application/json'},slp=ms=>new Promise(r=>setTimeout(r,ms)),ok=(c,m)=>{if(!c)throw new Error(m);};
const a=process.argv,i0=a.indexOf('--studio-dir'),D=P.resolve(i0>-1?a[i0+1]:a[2]||P.resolve(__dirname,'..','_site')),bin=[process.env.CHROME_PATH,'/usr/bin/google-chrome','/usr/bin/chromium','/usr/bin/chromium-browser'].find(p=>p&&fs.existsSync(p));
async function run(){
if(!bin)process.exit(2);
const srv=http.createServer((q,s)=>{const f=P.resolve(D,decodeURIComponent((q.url||'/').split('?')[0].replace(/^\/+/,'')||'index.html'));if(!f.startsWith(D)||!fs.existsSync(f))return s.writeHead(404).end();s.writeHead(200,{'Content-Type':(M[P.extname(f).slice(1)]||'application/octet-stream')+';charset=utf-8'});fs.createReadStream(f).pipe(s);});
await new Promise(r=>srv.listen(0,'127.0.0.1',r));
const pt=await new Promise((r,j)=>{const s=net.createServer();s.once('error',j);s.listen(0,'127.0.0.1',()=>{const p=s.address().port;s.close(()=>r(p));});});
const pf=fs.mkdtempSync(P.join(os.tmpdir(),'qas-')),ch=spawn(bin,['--headless=new',`--remote-debugging-port=${pt}`,`--user-data-dir=${pf}`,'--window-size=1366,900','--no-first-run','--disable-gpu',...(process.platform==='linux'?['--no-sandbox','--disable-dev-shm-usage']:[]),'about:blank'],{stdio:'ignore'});
try{
let wu;for(let i=0;i<100&&!wu;i++){try{wu=(await(await fetch(`http://127.0.0.1:${pt}/json/list`)).json()).find(t=>t.type==='page')?.webSocketDebuggerUrl;}catch{}if(!wu)await slp(200);}
const ws=new WebSocket(wu);await new Promise((r,j)=>{ws.onopen=r;ws.onerror=j;});
let n=0;const pd=new Map(),er=[];
ws.onmessage=d=>{const m=JSON.parse(d.data),p=m.id&&pd.get(m.id),e=m.params?.entry;if(p){pd.delete(m.id);m.error?p.reject(new Error(m.error.message)):p.resolve(m.result);}else if(m.method==='Runtime.exceptionThrown'||(m.method==='Log.entryAdded'&&e?.level==='error'&&!/favicon/.test((e.url||'')+(e.text||''))))er.push(m);};
const cdp=(m,p={})=>new Promise((r,j)=>{const id=++n;pd.set(id,{resolve:r,reject:j});ws.send(JSON.stringify({id,method:m,params:p}));}),ev=x=>cdp('Runtime.evaluate',{expression:x,returnByValue:true}).then(r=>r.result?.value),em=(w,h,d,m)=>cdp('Emulation.setDeviceMetricsOverride',{width:w,height:h,deviceScaleFactor:d,mobile:m});
for(const m of'Page Runtime Log'.split(' '))await cdp(m+'.enable');
await em(1366,900,1,false);
await cdp('Page.navigate',{url:`http://127.0.0.1:${srv.address().port}/`});
for(let w=0;w<40&&(await ev('document.readyState'))!=='complete';w++)await slp(50);
const perf=await ev('$q=s=>[...document.querySelectorAll(s)],$i=x=>document.getElementById(x),$ov=()=>document.documentElement.scrollWidth<=document.documentElement.clientWidth+2,Math.round(performance.getEntriesByType("navigation")[0]?.domComplete||0)');
ok((await ev('$q("#sim-pills button").map(b=>(b.click(),$q("#tab-sims svg").filter(z=>z.querySelector("path,rect")).length===2&&$q("#sim-kpis .kpi").length===4))')).every((v,_,k)=>k.length===8&&v),'Sims');
for(const t of'sims atlas parity workspace'.split(' ')){await ev(`$i('t-${t}').click()`);await slp(60);ok(await ev('(()=>{const d=$i("mol3d-canvas").getContext("2d").getImageData(0,0,160,90).data,u=new Set();for(let i=0;i<d.length;i+=240)u.add((d[i]>>4)+","+(d[i+1]>>4)+","+(d[i+2]>>4));return $ov()&&u.size>=3})()'),t);}
await ev('["t-atlas","btn-all","btn-group"].forEach(i=>$i(i).click())');await slp(80);
const tx=await ev('({all:$q("#atlas-list article").length,grp:$q("#atlas-list .sec-hd").length,pills:$q("#taxonomy-strip button").length})');
ok(tx.all>=150&&tx.grp>=10&&tx.pills>=10,'Tax');
await em(390,844,2,true);await slp(50);
ok(await ev('$ov()'),'Mobile');
await ev('$i("btn-tour").click()');await slp(220);
ok(String(await ev('$i("ws-count").textContent')).startsWith('1 packet')&&!er.length,'Tour');
console.log(`Chrome E2E PASSED | domComplete=${perf}ms | cards=${tx.all} secs=${tx.grp} | 8 sims & 4 tabs | Errors=0`);ws.close();
}finally{try{ch.kill();}catch{}srv.close();try{fs.rmSync(pf,{recursive:true,force:true});}catch{}}
}
run().catch(e=>{console.error(e);process.exit(1);});

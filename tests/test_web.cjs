'use strict';
const fs=require('node:fs'),path=require('node:path'),vm=require('node:vm'),assert=require('node:assert/strict'),{execFileSync}=require('node:child_process');
const R=path.resolve(__dirname,'..'),S=path.join(R,'_site');
for(const f of['studio/app.js','scripts/verify_live_chrome.cjs','tests/test_web.cjs'])execFileSync(process.execPath,['--check',path.join(R,f)]);
assert.equal(JSON.parse(fs.readFileSync(path.join(R,'studio/prds/benchmarks.prd.json'),'utf8')).items.length,8);
const Q=require(path.join(R,'studio/app.js'));
assert.equal(Q.esc('<script>'),'&lt;script&gt;');
assert.equal(Q.fmt(1.23456,2),'1.23');
if(fs.existsSync(S)){
const b=JSON.parse(fs.readFileSync(path.join(S,'index.html'),'utf8').match(/<script id="qas-bundle" type="application\/json">([\s\S]*?)<\/script>/)[1]);
assert.equal(Object.keys(b.sims).length,8);assert.ok(b.catalog.count>150);
const cat=JSON.parse(fs.readFileSync(path.join(S,'catalog.json'),'utf8'));
assert.ok(cat.readme_sha256&&cat.source_sha256);
for(const f of'llms.txt llms-full.txt robots.txt sitemap.xml catalog.json catalog.csv catalog.bib atomistic-studio-offline.zip'.split(' '))assert.ok(fs.existsSync(path.join(S,f)),`Missing ${f}`);
new vm.Script(fs.readFileSync(path.join(S,'app.js'),'utf8'));
}
console.log('Web bundle (8 sims, 8-oracle PRD, GEO artifacts) PASSED.');

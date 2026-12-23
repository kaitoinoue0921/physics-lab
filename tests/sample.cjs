// 見本ページを PC の画面で撮り、はみ出し・数式・記録を確かめる
const {chromium}=require('playwright'),http=require('http'),fs=require('fs'),path=require('path');
const ROOT=path.resolve(__dirname,'..'),OUT=process.argv[2]||'shots',T={'.html':'text/html','.js':'text/javascript','.css':'text/css','.woff2':'font/woff2'};
const srv=http.createServer((q,r)=>{let p=path.join(ROOT,decodeURIComponent(q.url.split('?')[0]).replace(/^\/physics-lab/,''));fs.readFile(p,(e,b)=>{if(e){r.writeHead(404);return r.end()}r.writeHead(200,{'content-type':T[path.extname(p)]||'text/plain'});r.end(b)})});
(async()=>{await new Promise(r=>srv.listen(8766,r));fs.mkdirSync(OUT,{recursive:true});const br=await chromium.launch(),bad=[];
await Promise.all([[1440,900],[1280,800],[1920,1080],[375,812]].map(async([w,h])=>{const c=await br.newContext({viewport:{width:w,height:h},deviceScaleFactor:w===1440?1.5:1}),p=await c.newPage();p.on('pageerror',e=>bad.push(w+' '+e.message));
const u='http://127.0.0.1:8766/physics-lab/chapters/sample-law.html';await p.goto(u);const ids=await p.$$eval('.spread',a=>a.map(x=>x.id));
for(const id of ids)for(const op of [0,1]){await p.goto(u+'#'+id);await p.reload();if(op)await p.$$eval('.spread.on details',a=>a.forEach(x=>x.open=true));await p.waitForTimeout(150);
const s=await p.evaluate(()=>{const o=document.querySelector('.spread.on'),W=document.documentElement.clientWidth;return{id:o.id,err:o.querySelectorAll('.katex-error').length,raw:/\\[(\[]/.test(o.textContent.replace(/<annotation[\s\S]*?<\/annotation>/g,'')),cut:[...o.querySelectorAll('.katex-display,.katex')].filter(x=>x.offsetParent&&x.getBoundingClientRect().right>x.closest('.pg').getBoundingClientRect().right).length,wide:document.documentElement.scrollWidth>W+1,H:document.documentElement.scrollHeight}});
if(s.id!==id||s.err||s.raw||s.cut||s.wide)bad.push(w+' '+JSON.stringify(s));if(!op)bad.push(`(高さ ${w}×${h} ${id} ${s.H})`);if(op)await p.setViewportSize({width:w,height:s.H});await p.screenshot({type:'jpeg',quality:88,path:`${OUT}/${id}-${w}${op?'-open':''}.jpg`,fullPage:true});await p.setViewportSize({width:w,height:h})}
await p.goto(u+'#cause');await p.reload();if(w>861){await p.check('.spread.on [data-done]');await p.reload();if(!await p.isChecked('.spread.on [data-done]'))bad.push(w+' 記録が残らない')}}));
fs.writeFileSync(OUT+'/report.txt',bad.join('\n'));await br.close();srv.close()})();

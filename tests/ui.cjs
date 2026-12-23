// 全ページ・全見開きを、PC幅とスマホ幅で開いて確かめる。node tests/ui.cjs [画像の出力先]
const {chromium}=require('playwright'),http=require('http'),fs=require('fs'),path=require('path');
const ROOT=path.resolve(__dirname,'..'),OUT=process.argv[2]||'shots',SHOT=(process.env.SHOT||'').split(',').filter(Boolean);
const T={'.html':'text/html','.js':'text/javascript','.css':'text/css','.woff2':'font/woff2'};
const srv=http.createServer((q,r)=>{let p=path.join(ROOT,decodeURIComponent(q.url.split('?')[0]).replace(/^\/physics-lab/,''));if(p.endsWith('/'))p+='index.html';fs.readFile(p,(e,b)=>{if(e){r.writeHead(404);return r.end()}r.writeHead(200,{'content-type':T[path.extname(p)]||'text/plain'});r.end(b)})});
(async()=>{
await new Promise(r=>srv.listen(8765,r));fs.mkdirSync(OUT,{recursive:true});
const br=await chromium.launch(),bad=[],base='http://127.0.0.1:8765/physics-lab/';
const chs=fs.readdirSync(path.join(ROOT,'chapters')).filter(f=>f.endsWith('.html')&&(!process.env.ONLY||process.env.ONLY.split(',').includes(f.slice(0,-5))));
async function one([w,h]){
  const ctx=await br.newContext({viewport:{width:w,height:h},deviceScaleFactor:w<500?2:1});
  await ctx.route(u=>!u.href.startsWith('http://127.0.0.1'),r=>r.abort());
  const pg=await ctx.newPage(),name=()=>`${w}px ${pg.url().split('/').pop()}`;
  pg.on('pageerror',e=>bad.push(`${name()} エラー ${e.message}`));
  pg.on('response',r=>{if(r.status()>=400&&!/favicon/.test(r.url()))bad.push(`${name()} ${r.status()} ${r.url()}`)});
  const wide=async l=>{const o=await pg.evaluate(()=>{const W=document.documentElement.clientWidth,e=[...document.querySelectorAll('body *')].filter(x=>x.offsetParent&&!x.closest('svg,.katex,.katex-display,.tbl,.m1,#strip a')&&x.getBoundingClientRect().right>W+1).concat([...document.querySelectorAll('.m1:not(.sc) .katex-base')].filter(x=>x.offsetWidth&&!x.closest('.tbl')&&x.getBoundingClientRect().right>W-4)).slice(0,2).map(x=>x.className||x.tagName);return document.documentElement.scrollWidth>W+1||e.length?e.join(',')||'?':''});if(o)bad.push(`${name()} ${l} 横はみ出し ${o}`)};
  for(const p of ['','velocity.html','displacement.html']){await pg.goto(base+p);await wide('');if(!p)await pg.screenshot({type:'jpeg',quality:80,path:`${OUT}/index-${w}.jpg`,fullPage:true})}
  for(const c of chs){
    await pg.goto(base+'chapters/'+c);const ids=await pg.$$eval('.spread',a=>a.map(x=>x.id));
    for(let i=0;i<ids.length;i++){
      for(const s of w<861?['l','r']:['l']){
        await wide(ids[i]+s);
        const st=await pg.evaluate(()=>{const o=document.querySelector('.spread.on');return{id:o.id,err:o.querySelectorAll('.katex-error').length,raw:/\\[(\[]/.test(o.textContent.replace(/<annotation[\s\S]*?<\/annotation>/g,'')),cut:[...o.querySelectorAll('.m1')].filter(x=>x.offsetParent&&x.scrollWidth>x.clientWidth+2).length,H:document.documentElement.scrollHeight}});
        if(st.id!==ids[i])bad.push(`${name()} めくり順 ${st.id}≠${ids[i]}`);if(st.err)bad.push(`${name()} 数式エラー ${st.err}`);if(st.raw)bad.push(`${name()} 描かれていない数式`);
        if(SHOT.includes('all')||SHOT.includes(ids[i])||(i<2&&SHOT.includes(c.slice(0,-5)))){await pg.screenshot({type:'jpeg',quality:80,path:`${OUT}/${ids[i]}-${w}${s}.jpg`,fullPage:!SHOT.includes('view')})}
        if(s==='r'||w>860){const n=await pg.$$eval('.spread.on details',a=>{a.forEach(x=>x.open=true);return a.length});if(n)await wide(ids[i]+' 答え');if(SHOT.includes('ans')&&(SHOT.includes(ids[i])||SHOT.includes('all')||SHOT.includes(c.slice(0,-5))))await pg.screenshot({type:'jpeg',quality:80,path:`${OUT}/${ids[i]}-${w}${s}-ans.jpg`,fullPage:true})}
        if(!(i===ids.length-1&&(s==='r'||w>860)))await pg.click('#nx');
      }
    }
    // 記録：「理解した」「解けた」のチェックが、それぞれ残るか。問題の id で直接開けるか
    for(const k of ['data-done','data-q']){const id=await pg.evaluate(k=>([...document.querySelectorAll('.spread')].find(x=>x.querySelector(`[${k}]`))||{}).id,k);if(!id){if(c!=='words.html')bad.push(`${name()} ${k} がない`);continue}const box=`#${id} [${k}] >> nth=0`;
      await pg.goto(base+'chapters/'+c+'#'+id);if(await pg.evaluate(()=>scrollY)>2)bad.push(`${name()} 直接開くと上が隠れる`);if(w<861)await pg.click('#nx');await pg.check(box);await pg.reload();if(w<861)await pg.click('#nx');if(!await pg.isChecked(box))bad.push(`${name()} 記録が残らない ${k}`)}
    const qid=await pg.evaluate(()=>[...document.querySelectorAll('.spread [id*="-q"]')].map(x=>x.id)[0]);if(qid)await pg.goto(base+'chapters/'+c+'#'+qid);if(qid&&!await pg.isVisible('#'+qid))bad.push(`${name()} 問題の id で開けない ${qid}`);
    const links=await pg.$$eval('a[href^="#"]',a=>a.map(x=>x.getAttribute('href').slice(1)));for(const l of links)if(!await pg.evaluate(i=>!!document.getElementById(i),l))bad.push(`${name()} 行き先なし #${l}`);
  }
  await ctx.close();
}
await Promise.all([[1280,800],[375,812],[320,640]].map(one));
await br.close();srv.close();
console.log(bad.length?bad.join('\n'):'問題なし',`\n${chs.length}章を確認`);process.exit(bad.length?1:0);
})();

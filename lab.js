/* 理系サイト共通の見開き：めくる・数式を描く・記録を残す。化学（chem-lab）もこのファイルと lab.css を読む。
   教科ごとの違いは、読み込む前に window.LAB へ書く（書かなければ物理）。
   stores：記録の置き場所 {名前:{k:localStorage のキー, p:その中の項目, v:入れる値}}
   last：「つづきから」の記録のキー　nav：下の帯に番号の列と前後の題名を出す */
(function(){
'use strict';
var D=document,H=D.documentElement,B=D.body;H.classList.add('js');
var $$=function(s,r){return Array.prototype.slice.call((r||D).querySelectorAll(s))};
function get(k,d){try{var v=localStorage.getItem(k);return v==null?d:JSON.parse(v)}catch(e){return d}}
function set(k,v){try{localStorage.setItem(k,JSON.stringify(v))}catch(e){}}
/* 「理解した」は高校物理ノートと同じ記録（physics:done）を使う。問題ごとの印は physics-lab:q */
var L=window.LAB||{},ST=L.stores||{done:{k:'physics:done'},q:{k:'physics-lab:q'}},LAST=L.last||'physics-lab:last';
function marks(n){var s=ST[n],o=get(s.k,{})||{};return s.p?o[s.p]||{}:o}
function mark(n,id,on){var s=ST[n],o=get(s.k,{})||{},t=o;if(s.p)t=o[s.p]=o[s.p]||{};if(on)t[id]=s.v==='time'?Date.now():s.v||1;else delete t[id];set(s.k,o)}
/* 印の書き方：data-done="id"、data-q="id"、または data-m="置き場所:id" */
function ref(c){var d=c.dataset;return d.done?['done',d.done]:d.q?['q',d.q]:d.m?d.m.split(':'):null}
/* 明暗 */
var th=D.getElementById('theme');
th&&th.addEventListener('click',function(){var n=H.dataset.theme==='dark'?'light':'dark';H.dataset.theme=n;try{localStorage.setItem('physics-lab:theme',n)}catch(e){}});
/* 目次の進み具合 */
var done=marks('done');
function cards(){var o=marks('done');$$('.card[data-ids]').forEach(function(c){var a=c.dataset.ids.split(' '),n=a.filter(function(i){return o[i]}).length,e=c.querySelector('em');c.querySelector('.meter i').style.width=n/a.length*100+'%';if(!e.dataset.t)e.dataset.t=e.textContent;e.textContent=e.dataset.t+(n?'・理解した '+n:'')})}
cards();window.addEventListener('storage',cards);
var last=get(LAST,null),rs=D.getElementById('resume');
if(rs&&last&&/^[a-z]+\.html#[\w-]+$/.test(last.u)){rs.href='chapters/'+last.u;rs.textContent='つづきから：'+last.t}
var sp=$$('.spread');if(!sp.length)return;
/* 数式：\( \) と \[ \] を、その見開きを開いたときに描く */
function math(root){
  if(root.dataset.m||!window.katex)return;root.dataset.m=1;
  var w=D.createTreeWalker(root,NodeFilter.SHOW_TEXT),a=[],x;while(x=w.nextNode())if(/\\[(\[]/.test(x.data)&&!x.parentNode.closest('svg'))a.push(x);
  a.forEach(function(t){
    var f=D.createDocumentFragment(),re=/\\\(([\s\S]+?)\\\)|\\\[([\s\S]+?)\\\]/g,i=0,m;
    while(m=re.exec(t.data)){f.append(t.data.slice(i,m.index));var s=D.createElement('span');if(m[1])s.className='m1';
      eqs(m[1]?[m[1]]:cut(m[2])).forEach(function(p){var e=p.box?s.appendChild(D.createElement('span')):s;
        try{katex.render(p.x.replace(/(\d)\s*\\times\s*(?=10\^)/g,'$1{\\,\\times\\,}'),e,{displayMode:!m[1],throwOnError:false,strict:'ignore'})}catch(r){e.textContent=p.x}});
      i=re.lastIndex;
      /* 式のすぐ後の「）」「。」などが、次の行の頭に来ないようにする */
      if(m[1]){var u=t.data.slice(i).match(/^[）」』。、，．]+/),bs=s.querySelectorAll('.katex-base');if(u&&bs.length){var c=bs[bs.length-1].appendChild(D.createElement('span'));c.className='pn';c.textContent=u[0];i+=u[0].length}}
      else s.className='eqs';
      f.append(s)}
    f.append(t.data.slice(i));t.replaceWith(f)});
}
/* 1行に並べた複数の式は、せまい画面では式ごとに段を変える */
function cut(x){var p=x.split(/,?\s*\\qquad|,\s*\\quad/);return p.every(function(y){return y.trim()&&!/\\(begin|end|left|right)\b/.test(y.replace(/\\left[\s\S]*?\\right/g,''))&&y.split('{').length===y.split('}').length})?p:[x]}
function eqs(p){return p.map(function(x){return{x:x,box:p.length>1}})}
/* 行に入りきらない長い式だけ、横に送れる箱にする */
function fit(root){
  root.querySelectorAll('.m1').forEach(function(s){
    s.classList.remove('sc');var p=s.parentNode;while(p&&getComputedStyle(p).display==='inline')p=p.parentNode;
    var w=p.clientWidth,long=false;s.querySelectorAll('.katex-base').forEach(function(b){if(w&&b.offsetWidth>w)long=true});
    if(long)s.classList.add('sc')});
}
D.addEventListener('toggle',function(e){fit(e.target)},true);addEventListener('resize',function(){fit(sp[cur])});
/* 記録 */
function all(){var M={};Object.keys(ST).forEach(function(n){M[n]=marks(n)});return M}
function sync(){var M=all();done=M.done;
  $$('input[data-done],input[data-q],input[data-m]').forEach(function(c){var r=ref(c);c.checked=!!M[r[0]][r[1]]});
  $$('.toc a').forEach(function(a){var r=(a.dataset.i||'').split(':');if(r.length<2)r.unshift('done');a.classList.toggle('ok',!!M[r[0]][r[1]])});
  $$('[data-n]').forEach(function(e){var a=e.dataset.n.split(' ');e.textContent=a.filter(function(x){x=x.split(':');return M[x[0]][x[1]]}).length+' / '+a.length});
  if(L.nav){strip();todo()}}
D.addEventListener('change',function(e){var c=e.target,r=ref(c);
  if(c.id==='hidei')B.classList.toggle('hid',c.checked);
  if(c.id==='hidef'){B.classList.toggle('hidf',c.checked);$$('.fq.open').forEach(function(x){x.classList.remove('open')})}
  if(!r)return;mark(r[0],r[1],c.checked);sync()});
D.addEventListener('click',function(e){var f=e.target.closest('.fq');if(f&&B.classList.contains('hidf'))f.classList.toggle('open')});
window.addEventListener('storage',sync);
/* めくる：広い画面は見開きごと、狭い画面は左ページ→右ページ */
var cur=0,side='l',grp='',narrow=matchMedia('(max-width:860px)'),pv=D.getElementById('pv'),nx=D.getElementById('nx'),wh=D.getElementById('where');
$$('.pg.r').forEach(function(r){r.dataset.t=r.parentNode.dataset.title});
function show(i,s,quiet){
  cur=i;side=s||'l';sp.forEach(function(e,j){e.classList.toggle('on',j===i)});sp[i].dataset.side=side;math(sp[i]);fit(sp[i]);
  var end=i===sp.length-1&&(!narrow.matches||side==='r');pv.disabled=i===0&&(!narrow.matches||side==='l');nx.disabled=end;
  if(!L.nav)nx.textContent=narrow.matches&&side==='l'&&i>1?'解く →':'次へ →';
  wh.innerHTML='<b></b>'+(i+1)+' / '+sp.length+(narrow.matches&&(!L.nav||sp[i].querySelector('.pg.r .q'))?(side==='l'?'　見る':'　解く'):'');wh.firstChild.textContent=sp[i].dataset.title;
  if(L.nav)frame();
  if(i>1)set(LAST,{u:B.dataset.ch+'.html#'+sp[i].id,t:sp[i].dataset.title});
  if(!quiet)window.scrollTo(0,0);
}
/* 下の帯：前後の見開きの題名と、いまのまとまりの番号の列。上の帯：覚える・理解する・解く のどこにいるか */
function ok(e,M){var m=e.dataset.mark;if(!m)return false;m=m.split(':');return !!(M||all())[m[0]][m[1]]}
function lab(b,x,prev,two){
  var s=D.createElement('small'),n=D.createElement('span');b.textContent='';
  if(narrow.matches)n.textContent=prev?'←':two?'解く →':'次へ →';
  else{s.textContent=prev?'← 前へ':'次へ →';n.textContent=x?x.dataset.title:''}
  b.append(s,n)}
function frame(){
  var e=sp[cur];grp=e.dataset.g||'';
  $$('.tabs a').forEach(function(a){if(a.dataset.g===grp)a.setAttribute('aria-current','true');else a.removeAttribute('aria-current')});
  lab(pv,sp[cur-1],true);lab(nx,sp[cur+1],false,side==='l'&&!!e.querySelector('.pg.r .q'));strip()}
function strip(){
  var box=D.getElementById('strip');if(!box)return;var M=all(),a=sp.filter(function(x){return grp&&x.dataset.g===grp});box.textContent='';
  if(a.length<2)return;
  a.forEach(function(x){var k=D.createElement('a');k.href='#'+x.id;k.textContent=x.dataset.no;k.title=x.dataset.title;k.setAttribute('aria-label',x.dataset.no+' '+x.dataset.title);
    if(ok(x,M))k.className='ok';if(x===sp[cur])k.setAttribute('aria-current','true');box.append(k)});
  var c=box.querySelector('[aria-current]');if(c)box.scrollLeft=c.offsetLeft-box.clientWidth/2}
/* 次にやる所：印が付いていない見開きを、必須から順に出す */
function todo(){
  var R={must:0,core:1,skip:2},M=all();
  $$('[data-next]').forEach(function(box){
    var left=sp.filter(function(x){return x.dataset.g===box.dataset.next&&[].some.call(x.querySelectorAll('input[data-m]'),function(c){var r=ref(c);return !M[r[0]][r[1]]})});
    left.sort(function(a,b){return (R[a.dataset.tier]||0)-(R[b.dataset.tier]||0)});box.textContent='';
    if(left[0]){var a=D.createElement('a');a.href='#'+left[0].id;a.textContent=left[0].dataset.title;box.append('次：',a)}else box.textContent='全部に印が付いています'})}
function go(d){
  if(narrow.matches){if(d>0&&side==='l')return show(cur,'r');if(d<0&&side==='r')return show(cur,'l')}
  var i=cur+d;if(i<0||i>=sp.length)return;history.pushState(null,'','#'+sp[i].id);show(i,narrow.matches&&d<0?'r':'l');
}
/* #見開きのid か、その中の問題の id（…-q1）で開く */
function fromHash(){var h=location.hash.slice(1),q=h&&D.getElementById(h),e=q&&q.closest('.spread'),i=sp.indexOf(e),m=e&&q!==e;show(i<0?0:i,m&&q.closest('.pg.r')?'r':'l');if(m)q.scrollIntoView({block:'center'})}
pv.addEventListener('click',function(){go(-1)});nx.addEventListener('click',function(){go(1)});
addEventListener('hashchange',fromHash);addEventListener('popstate',fromHash);
narrow.addEventListener('change',function(){show(cur,side,true)});
D.addEventListener('keydown',function(e){if(e.metaKey||e.ctrlKey||e.altKey)return;if(e.key==='ArrowRight')go(1);if(e.key==='ArrowLeft')go(-1)});
var tx=0,ty=0;D.addEventListener('touchstart',function(e){tx=e.changedTouches[0].clientX;ty=e.changedTouches[0].clientY},{passive:true});
D.addEventListener('touchend',function(e){var t=e.changedTouches[0],dx=t.clientX-tx,dy=t.clientY-ty;if(Math.abs(dx)>70&&Math.abs(dx)>2.5*Math.abs(dy)&&!e.target.closest('.katex-display,.tbl,.m1'))go(dx<0?1:-1)},{passive:true});
addEventListener('beforeprint',function(){sp.forEach(math);$$('details').forEach(function(d){d.open=true})});
sync();fromHash();
})();
/* 合言葉を設定した端末だけ、印をほかの端末とそろえる（/juken/sync/） */
(function(){try{if(/^http/.test(location.protocol)&&localStorage.getItem('marks-sync:v1')){var s=document.createElement('script');s.src='/assets/marks.js';document.head.appendChild(s)}}catch(e){}})();

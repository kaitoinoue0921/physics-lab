/* Physics Lab：見開きをめくる・数式を描く・記録を残す */
(function(){
'use strict';
var D=document,H=D.documentElement,B=D.body;H.classList.add('js');
var $$=function(s,r){return Array.prototype.slice.call((r||D).querySelectorAll(s))};
function get(k,d){try{var v=localStorage.getItem(k);return v==null?d:JSON.parse(v)}catch(e){return d}}
function set(k,v){try{localStorage.setItem(k,JSON.stringify(v))}catch(e){}}
/* 「理解した」は高校物理ノートと同じ記録（physics:done）を使う。問題ごとの印は physics-lab:q */
var DONE='physics:done',Q='physics-lab:q';
/* 明暗 */
var th=D.getElementById('theme');
th&&th.addEventListener('click',function(){var n=H.dataset.theme==='dark'?'light':'dark';H.dataset.theme=n;try{localStorage.setItem('physics-lab:theme',n)}catch(e){}});
/* 目次の進み具合 */
var done=get(DONE,{});
$$('.card[data-ids]').forEach(function(c){var a=c.dataset.ids.split(' '),n=a.filter(function(i){return done[i]}).length;c.querySelector('.meter i').style.width=n/a.length*100+'%';if(n)c.querySelector('em').textContent+='・理解した '+n});
var last=get('physics-lab:last',null),rs=D.getElementById('resume');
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
function sync(){done=get(DONE,{});var q=get(Q,{});$$('[data-done]').forEach(function(c){c.checked=!!done[c.dataset.done]});$$('[data-q]').forEach(function(c){c.checked=!!q[c.dataset.q]});$$('.toc a').forEach(function(a){a.classList.toggle('ok',!!done[a.dataset.i])})}
D.addEventListener('change',function(e){var c=e.target,k=c.dataset.done?DONE:c.dataset.q?Q:0;
  if(c.id==='hidei')B.classList.toggle('hid',c.checked);
  if(!k)return;var o=get(k,{}),i=c.dataset.done||c.dataset.q;if(c.checked)o[i]=1;else delete o[i];set(k,o);sync()});
window.addEventListener('storage',sync);
/* めくる：広い画面は見開きごと、狭い画面は左ページ→右ページ */
var cur=0,side='l',narrow=matchMedia('(max-width:860px)'),pv=D.getElementById('pv'),nx=D.getElementById('nx'),wh=D.getElementById('where');
$$('.pg.r').forEach(function(r){r.dataset.t=r.parentNode.dataset.title});
function show(i,s,quiet){
  cur=i;side=s||'l';sp.forEach(function(e,j){e.classList.toggle('on',j===i)});sp[i].dataset.side=side;math(sp[i]);fit(sp[i]);
  var end=i===sp.length-1&&(!narrow.matches||side==='r');pv.disabled=i===0&&(!narrow.matches||side==='l');nx.disabled=end;
  nx.textContent=narrow.matches&&side==='l'&&i>1?'解く →':'次へ →';
  wh.innerHTML='<b></b>'+(i+1)+' / '+sp.length+(narrow.matches?(side==='l'?'　見る':'　解く'):'');wh.firstChild.textContent=sp[i].dataset.title;
  if(i>1)set('physics-lab:last',{u:B.dataset.ch+'.html#'+sp[i].id,t:sp[i].dataset.title});
  if(!quiet)window.scrollTo(0,0);
}
function go(d){
  if(narrow.matches){if(d>0&&side==='l')return show(cur,'r');if(d<0&&side==='r')return show(cur,'l')}
  var i=cur+d;if(i<0||i>=sp.length)return;history.pushState(null,'','#'+sp[i].id);show(i,narrow.matches&&d<0?'r':'l');
}
function fromHash(){var h=location.hash.slice(1),m=h.match(/^(.*)-q\d+$/),i=sp.findIndex(function(e){return e.id===(m?m[1]:h)});show(i<0?0:i,m?'r':'l');if(m){var q=D.getElementById(h);q&&q.scrollIntoView({block:'center'})}}
pv.addEventListener('click',function(){go(-1)});nx.addEventListener('click',function(){go(1)});
addEventListener('hashchange',fromHash);addEventListener('popstate',fromHash);
narrow.addEventListener('change',function(){show(cur,side,true)});
D.addEventListener('keydown',function(e){if(e.metaKey||e.ctrlKey||e.altKey)return;if(e.key==='ArrowRight')go(1);if(e.key==='ArrowLeft')go(-1)});
var tx=0,ty=0;D.addEventListener('touchstart',function(e){tx=e.changedTouches[0].clientX;ty=e.changedTouches[0].clientY},{passive:true});
D.addEventListener('touchend',function(e){var t=e.changedTouches[0],dx=t.clientX-tx,dy=t.clientY-ty;if(Math.abs(dx)>70&&Math.abs(dx)>2.5*Math.abs(dy)&&!e.target.closest('.katex-display,.tbl,.m1'))go(dx<0?1:-1)},{passive:true});
addEventListener('beforeprint',function(){sp.forEach(math);$$('details').forEach(function(d){d.open=true})});
sync();fromHash();
})();

'use strict';
const $ = id => document.getElementById(id);
const paths = {
  grip:'M9 5h.1M15 5h.1M9 12h.1M15 12h.1M9 19h.1M15 19h.1',
  trash:'M4 6h16M9 6V3h6v3M6 6l1 15h10l1-15M10 10v7M14 10v7',
  menu:'M3 5h18M3 12h18M3 19h18',right:'m9 5 7 7-7 7',down:'m5 9 7 7 7-7',up:'m5 15 7-7 7 7',
  search:'M17 10a7 7 0 1 1-14 0 7 7 0 0 1 14 0Zm-2 5 6 6',
  refresh:'M20 11a8 8 0 1 0-2 7M20 4v7h-7',moon:'M20 15A9 9 0 0 1 9 3a9 9 0 1 0 11 12Z',
  sun:'M17 12a5 5 0 1 1-10 0 5 5 0 0 1 10 0ZM12 2v2m0 16v2M2 12h2m16 0h2M5 5l1 1m12 12 1 1M5 19l1-1M18 6l1-1',
  type:'M2 19 8 4l6 15M4 14h8m5 0c0-4 5-4 5 0v5m0-5c-8-1-6 8 0 4',
  keys:'M3 5h18v14H3ZM6 9h.1M10 9h.1M14 9h.1M18 9h.1M6 12h.1M10 12h.1M14 12h.1M18 12h.1M9 15h6',
  all:'M3 3h7v7H3zM14 3h7v7h-7zM3 14h7v7H3zM14 14h7v7h-7z',
  star:'m12 2 3 6.4 7 1-5 5 .98 7L12 18l-6 3.4 1-7-5-5 7-1Z',
  back:'M20 12H4m7-7-7 7 7 7',
  ds:'m2 7 10-5 10 5-10 5Zm0 5 10 5 10-5M2 17l10 5 10-5',
  str:'M5 4h14M12 4v16M8 20h8M5 4v3m14-3v3',
  math:'M19 6V4H5l7 8-7 8h14v-2',dp:'M3 4h6v5H3ZM15 15h6v5h-6ZM6 9v8h9M9 6h9v9',
  geo:'M3 20 11 3l10 17H3Zm8-17v17m0-4h4v4',
  game:'M8 7H6q-2 0-3 5L2 17q0 4 3 2l4-4h6l4 4q3 2 3-2l-1-5q-1-5-3-5H8ZM6 11h4M8 9v4m7-2h.1m2.9-2h.1',
  prune:'M3 4h18l-7 8v6l-4 2v-8L3 4Z',
  greedy:'M3 20h18M5 16l5-6 4 3 6-9m-6 1 6-1 1 6',
  idea:'M9 18h6m-5 3h4M9 15c0-3-4-3-4-7a7 7 0 0 1 14 0c0 4-4 4-4 7H9Z',
  graph:'M14.5 5a2.5 2.5 0 1 1-5 0 2.5 2.5 0 0 1 5 0ZM7 18a2.5 2.5 0 1 1-5 0 2.5 2.5 0 0 1 5 0Zm15 0a2.5 2.5 0 1 1-5 0 2.5 2.5 0 0 1 5 0ZM11 7l-6 9m8-9 6 9M7 18h10',
  blind:'M2 3l20 18M4 7q-2 2-3 5 6 10 16 6M8 5q9-3 15 7l-3 4M9 10a3 3 0 0 0 5 5',
  shuffle:'M3 6h3c5 0 7 12 12 12h3m-3-3 3 3-3 3M3 18h3q2 0 4-3M14 9q2-3 4-3h3m-3-3 3 3-3 3',
  check:'m4 12 5 5L20 6',close:'M5 5l14 14M5 19 19 5',open:'M14 3h7v7m0-7L10 14M10 5H4v15h15v-6'
};
const icon = key => '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="'+paths[key]+'"/></svg>';
const esc = v => String(v ?? '').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
document.querySelectorAll('[data-icon]').forEach(b=>b.insertAdjacentHTML('afterbegin',icon(b.dataset.icon)));
const modules = {
  all:['全部题目','all','All problems'], stars:['星标复做','star','Review'],
  数据结构:['数据结构','ds','Data Structures'], 字符串:['字符串','str','Strings'], 数学:['数学','math','Mathematics'],
  DP:['动态规划','dp','Dynamic Programming'], 图论:['图论','graph','Graph Theory'],
  计算几何:['计算几何','geo','Geometry'], 博弈论:['博弈论','game','Game Theory'],
  贪心:['贪心','greedy','Greedy'], 枚举优化:['枚举优化','prune','Enumeration'], 'Ad Hoc':['Ad Hoc','idea','Ad Hoc']
};
const luogu=['暂无评定','入门','普及-','普及','普及+/提高-','提高','提高+/省选-','省选/NOI-','NOI/NOI+/CTS'];
const levels=['简单','普通','困难'];
let directory={};
let data=[], view='all', inTopic=false, section=null, tab=0, blind=false, current=null, visible=[], order=[], locked=false, scale=15;
const historySet=new Set(), folds=new Set();
let toastTimer, drawMode=false, revealed=false;
function notify(msg){
  clearTimeout(toastTimer);
  $('toast').textContent=msg;
  toastTimer=setTimeout(()=>$('toast').textContent='',2700);
}
async function api(op, args={}){
  const res=await fetch('/api',{method:'POST',headers:{'X-Session':location.hash.slice(1),'Content-Type':'application/json'},body:JSON.stringify({op,...args})});
  const obj=await res.json();
  if(!res.ok)throw Error(obj.error||'会话已结束，请重新打开程序。');
  return obj;
}
const unique=rows=>[...new Map(rows.map(r=>[r.url,r])).values()];
function source(url){
  if(url.startsWith('../Contest/'))return '本地';
  try{return ({'codeforces.com':'Codeforces','atcoder.jp':'AtCoder','www.luogu.com.cn':'洛谷','qoj.ac':'QOJ','cses.fi':'CSES'})[new URL(url).hostname]||'其他'}catch{return '其他'}
}
const bands={
  Codeforces:{tag:'CF',cuts:[1200,1400,1600,1900,2100,2400],tones:['gray','green','cyan','blue','purple','orange','red']},
  AtCoder:{tag:'AT',cuts:[400,800,1200,1600,2000,2400,2800],tones:['gray','brown','green','cyan','blue','yellow','orange','red']}
};
function filters(label,items){
  const group=document.createElement('optgroup');
  group.label=label;
  for(const [text,value] of items)group.append(new Option(text,value));
  $('level').append(group);
}
filters('QOJ · 本地赛题',levels.map(s=>[s,s]));
filters('洛谷',luogu.slice(1).map((s,i)=>[s,'LG'+(i+1)]));
for(const [name,{tag,cuts,tones}] of Object.entries(bands)){
  filters(name,tones.map((tone,i)=>[tag+' '+(!i?'<'+cuts[0]:i===cuts.length?cuts[i-1]+'+':cuts[i-1]+'–'+(cuts[i]-1)),tag+i]));
}
function band(r){
  if(r.level==null)return '未分级';
  if(r.src==='洛谷')return 'LG'+r.level;
  const scale=bands[r.src];
  return scale?scale.tag+scale.cuts.filter(x=>r.level>=x).length:r.level;
}
function badge(r){
  const {level,src}=r;
  if(level==null)return '<span class="badge lv5">未分级</span>';
  const scale=bands[src];
  const tone=scale?'score-'+scale.tones[scale.cuts.filter(x=>level>=x).length]:
    src==='洛谷'?'lg'+Number(level):'lv'+({'简单':1,'普通':2,'困难':4}[level]||5);
  const info=scale||src==='洛谷'?(r.rating?.[0]===(scale?.tag||'LG')?
    (src==='AtCoder'?'AtCoder Problems 估值':src+' 难度'):'手动录入'):'人工估档';
  return '<span class="badge '+tone+'" title="'+esc(info)+'">'+esc(src==='洛谷'?luogu[level]:level)+'</span>';
}
function logo(r){
  const [key,abbr]=({Codeforces:['cf','<i></i><i></i><i></i>'],AtCoder:['at','At'],洛谷:['lg','洛'],QOJ:['oj','Q'],本地:['oj','XC'],CSES:['cs','CS']})[r.src]||['','OJ'];
  return '<span class="logo '+key+'" title="'+r.src+'">'+abbr+'</span>';
}
function subset(key){
  if(key==='all')return data;
  if(key==='stars')return data.filter(r=>r.star);
  return data.filter(r=>r.mod===key);
}
const isXCPC=r=>r.src==='本地'||r.url.includes('qoj.ac/contest/')||/ICPC|CCPC|UCup/i.test(r.title);
const compact=matchMedia('(max-width:600px)');
const chapterOf=s=>s.split(' › ')[0];
function sectionName(s){
  return s.replace(/^(\d+\s*|[一二三四五六七八九十]+、)/,'')||'未分组';
}
const sep=' › ';
function topicTree(key){
  const node=(name,path)=>({name,path,children:new Map(),rows:[]});
  const root=node('',null);
  function branch(path){
    let n=root;
    const nodes=[root];
    for(const name of path.split(sep).filter(Boolean)){
      if(!n.children.has(name)){
        n.children.set(name,node(name,n.path?n.path+sep+name:name));
      }
      n=n.children.get(name);
      nodes.push(n);
    }
    return nodes;
  }
  for(const path of directory[key]||[])branch(path);
  for(const row of subset(key))for(const n of branch(row.section))n.rows.push(row);
  return root;
}
function trail(root,path){
  const nodes=[root];
  if(path)for(const part of path.split(sep)){
    const next=nodes.at(-1).children.get(part);
    if(!next)break;
    nodes.push(next);
  }
  return nodes;
}
function progressOf(n){
  const rows=unique(n.rows);
  return [rows.filter(r=>r.done).length,rows.length];
}
function sectionMenu(){
  const root=topicTree(view);
  const open=trail(root,section);
  section=open.at(-1).path;
  function branch(n,depth,index){
    const [done,total]=progressOf(n);
    const active=n.path===section;
    const label=!depth?'全部小节':blind?'小节 '+index:depth>1?n.name:sectionName(n.name);
    const num=blind?index:(n.name.match(/^(\d+) /)?.[1]||n.name.match(/^(.+?)、/)?.[1]||index);
    const prefix=!depth?icon('all'):depth===1?'<span class="num">'+esc(num)+'</span>':'';
    let html='<button class="'+(depth<2?'chapter':'subtopic')+(active?' active':'')+'" data-section="'+esc(n.path)+'">'+
      prefix+'<span>'+esc(label)+'</span><small>'+done+'/'+total+'</small></button>';
    if(open.includes(n)&&n.children.size){
      const inner=[...n.children.values()].map((c,i)=>branch(c,depth+1,i+1)).join('');
      html+=depth?'<div class="subtopics">'+inner+'</div>':inner;
    }
    return html;
  }
  return '<div class="navhead"><button data-back>'+icon('back')+'返回上一级</button>'+
    '<div class="navtitle">'+modules[view][0]+' · 小节目录</div></div>'+branch(root,0,0);
}
function summary(){
  let nav='';
  if(inTopic)nav=sectionMenu();
  else{
    nav='<div class="navtitle">训练</div>';
    for(const [key,[label,symbol]] of Object.entries(modules)){
      if(key==='数据结构')nav+='<div class="navtitle">专项题单</div>';
      nav+='<button data-view="'+key+'" class="'+(view===key?'active':'')+'">'+icon(symbol)+label+'<small>'+unique(subset(key)).length+'</small></button>';
    }
  }
  const scroll=$('nav').scrollTop;
  $('nav').innerHTML=nav;
  $('nav').scrollTop=scroll;
  const all=unique(data), done=all.filter(r=>r.done).length, ratio=Math.round(100*done/(all.length||1));
  $('total').innerHTML='<div class="ring" style="--pct:'+ratio+'%"><b>'+ratio+'%</b></div><div><small>总训练进度</small><b>'+done+' / '+all.length+'</b> 题</div>';
  const [label,symbol,en]=modules[view];
  paintTopic(symbol);
  $('current').textContent=$('heading').textContent=label;
  $('kicker').innerHTML=icon(symbol)+en;
}
function matches(){
  const terms=$('q').value.trim().toLowerCase().split(/\s+/);
  const src=$('source').value, lv=$('level').value;
  const base=subset(view).filter(r=>{
    if(section!==null && r.section!==section && !r.section.startsWith(section+sep))return false;
    if(src==='XCPC' ? !isXCPC(r) : src!=='全部来源' && r.src!==src)return false;
    if(lv!=='全部难度' && band(r)!==lv)return false;
    const text=[r.title,r.full,r.url,...(blind?[]:[r.mod,r.section,r.tip])].join(' ').toLowerCase();
    return terms.every(q=>q==='新增'?r.rating?.includes('新增'):text.includes(q));
  });
  const rows=unique(base), count=rows.filter(r=>r.done).length;
  const pct=+(100*count/(rows.length||1)).toFixed(1);
  $('summary').innerHTML='已完成 <b>'+count+' / '+rows.length+'</b> 题 <span class="pct"> ·　'+pct+'%</span>';
  $('bar').style.width=pct+'%';
  $('tabs').innerHTML=['全部','未完成','已完成'].map((name,i)=>'<button data-tab="'+i+'" class="'+(tab===i?'active':'')+'">'+name+' <small>'+[rows.length,rows.length-count,count][i]+'</small></button>').join('');
  const filtered=base.filter(r=>!tab||r.done===(tab===2));
  if(!blind)return filtered;
  const ids=new Map(order.map((x,i)=>[x,i]));
  return unique(filtered).sort((a,b)=>ids.get(a.id)-ids.get(b.id));
}
function row(r){
  return '<div class="grid row '+(r.done?'done ':'')+(current===r?'chosen':'')+'" data-id="'+r.id+'" tabindex="0">'+
    '<div class="rowTools">'+(blind?'':'<button class="icon grip" title="在本小节内拖动排序，也可用上下键" aria-label="拖动排序">'+icon('grip')+'</button>')+
    '<button class="icon" data-job="done" title="'+(r.done?'取消完成':'标记完成')+'"><span class="tick">'+(r.done?icon('check'):'')+'</span></button></div>'+
    '<div class="title">'+logo(r)+'<span>'+esc(blind?r.full:r.title)+'</span></div>'+
    (blind?'<div></div><div></div>':'<div>'+badge(r)+'</div><div class="tip">'+esc(r.tip)+'</div>')+
    '<div class="rowTools"><button class="icon star '+(r.star?'on':'')+'" data-job="star" title="'+(r.star?'取消复做':'加入复做')+'">'+icon('star')+'</button>'+
    (blind?'':'<button class="icon remove" data-job="remove" title="删除题目">'+icon('trash')+'</button>')+'</div></div>';
}
function render(top=false){
  summary();
  visible=matches();
  const manage=$('manage');
  manage.hidden=blind||!inTopic;
  manage.innerHTML=manage.hidden?'':'<span>'+esc(section||'全部小节')+'</span>'+
    '<button class="outline" id="manageOutline">目录管理</button>'+
    '<button id="newSection">＋ 添加小节</button>'+
    (section&&data.some(r=>r.mod===view&&r.section===section)&&!visible.length?'<button id="newQuestion" class="outline">＋ 添加题目</button>':'');
  document.body.classList.toggle('blind',blind);
  $('blind').setAttribute('aria-pressed',String(blind));
  let html='';
  if(blind)html=visible.map(row).join('');
  else{
    const groups=new Map();
    for(const r of visible){
      const k=r.mod+'|'+r.section;
      if(!groups.has(k))groups.set(k,[]);
      groups.get(k).push(r);
    }
    const indices=new Map();
    for(const r of data){
      if(!indices.has(r.mod))indices.set(r.mod,new Set());
      indices.get(r.mod).add(chapterOf(r.section));
    }
    for(const [key,group] of groups){
      const {mod,section}=group[0], folded=folds.has(key);
      const pieces=section.split(sep);
      const start=pieces.findIndex(x=>/^\d+ /.test(x));
      const title=pieces.slice(Math.max(0,start)).map((name,i)=>i?name:sectionName(name)).join(sep);
      const number=pieces[start]?.match(/^\d+/)?.[0]||String([...indices.get(mod)].indexOf(chapterOf(section))+1).padStart(2,'0');
      html+='<div class="groupLine"><button class="group" data-fold="'+esc(key)+'" aria-expanded="'+!folded+'">'+icon(folded?'right':'down')+'<span class="seq">'+number+'</span>'+
        esc((view===mod?'':modules[mod][0]+' · ')+(title||'未分组'))+'<small>'+group.filter(r=>r.done).length+' / '+group.length+'</small></button>'+
        '<button class="addHere" data-add="'+group[0].id+'" title="在此分组添加题目">＋ 添加题目</button></div>';
      const reading=group[0].reading;
      if(!folded && reading && reading[1].startsWith('https://')){
        html+='<a class="reading" href="'+esc(reading[1])+'" target="_blank" rel="noopener noreferrer">相关阅读　'+esc(reading[0])+' ↗</a>';
      }
      if(!folded)html+=group.map(row).join('');
    }
  }
  if(!html&&!blind&&inTopic&&section&&!data.some(x=>x.mod===view&&(x.section===section||x.section.startsWith(section+sep)))){
    html='<div class="empty">这个小节还没有题目<br><br><button class="primary" id="firstQuestion">＋ 添加第一道题</button></div>';
  }
  $('rows').innerHTML=html||'<div class="empty">'+(view==='stars'&&!data.some(r=>r.star)?'点击题目右侧的星标，把它加入复做列表。':'没有匹配的题目')+'<br><br><button class="outline" id="reset">重置筛选</button></div>';
  if(top)window.scrollTo(0,0);
}
function reset(){
  $('q').value='';$('source').selectedIndex=$('level').selectedIndex=tab=0;
  folds.clear();current=null;render(true);
}
function show(html,quick=false){
  $('inside').innerHTML='<div class="top">'+html;
  const modal=$('modal');
  if(!modal.open){
    // 大列表启用原生模态会让整页重新计算 inert 状态，详情使用独立遮罩。
    modal.classList.toggle('quick',quick);
    if(quick)modal.show();
    else modal.showModal();
  }
  modal.scrollTop=0;
  $('inside').querySelector('[data-job="url"]')?.focus({preventScroll:true});
}
const closeBtn='<button class="icon" data-job="close" title="关闭">'+icon('close')+'</button></div>';
function detail(r,random=false,keep=false){
  if(!keep)revealed=false;
  current=r;drawMode=random;
  const hide=blind&&!revealed;
  show(logo(r)+esc(r.src)+(random?' · 随机抽题':'')+closeBtn+
    '<h2>'+esc(r.title)+'</h2>'+
    (hide?'<button class="outline" data-job="reveal">查看训练点</button>':badge(r)+'<p>'+esc(modules[r.mod][0]+' · '+r.section)+'</p><div class="hint">'+esc(r.tip)+'</div>')+
    (r.url.includes('#problem-')?'<p>在 QOJ 比赛页选择 '+esc(r.url.split('#problem-')[1])+' 题。</p>':'')+
    '<div class="actions"><button class="primary" data-job="url">'+icon('open')+'打开题面</button>'+
    (r.contest&&r.url.split('#')[0]!==r.contest?'<button class="outline" data-job="contest">比赛入口</button>':'')+
    (r.solution?'<button class="outline" data-job="solution">查看题解</button>':'')+'</div>'+
    '<div class="actions"><button class="outline" data-job="done">'+icon('check')+(r.done?'取消完成':'标记完成')+'</button>'+
    '<button class="outline star '+(r.star?'on':'')+'" data-job="star">'+icon('star')+(r.star?'取消复做':'加入复做')+'</button>'+
    (blind?'':'<button class="outline" data-job="edit">编辑题目</button><button class="outline removeText" data-job="remove">删除题目</button>')+
    (random?'<button data-job="next">换一题</button>':'')+'</div>',true);
}
function draw(){
  const pool=unique(visible.filter(r=>!r.done||tab===2||view==='stars'));
  if(!pool.length){$('modal').close();notify('当前没有可抽的题，请调整筛选条件。');return}
  let choices=pool.filter(r=>!historySet.has(r.url));
  if(!choices.length){pool.forEach(r=>historySet.delete(r.url));choices=pool}
  const r=choices[Math.floor(Math.random()*choices.length)];
  historySet.add(r.url);detail(r,true);
}
async function job(op,r){
  if(locked)return;
  if(op==='close')return $('modal').close();
  if(op==='remove'&&!blind)return confirmRemove(r);
  if(op==='edit')return editor('edit',r.mod,r.section,r);
  if(op==='next')return draw();
  if(op==='reveal'){revealed=true;return detail(r,drawMode,true)}
  locked=true;
  try{
    if(op==='load'){
      install(await api('load'));render();return;
    }
    if(op==='done'||op==='star'){
      const old=r[op];
      await api(op,{url:r.url,old});
      data.filter(x=>x.url===r.url).forEach(x=>x[op]=!old);
      render();
      if($('modal').open&&current===r)detail(r,drawMode,true);
      else{
        document.querySelector('[data-id="'+r.id+'"]')?.focus({preventScroll:true});
        notify(op==='star'?(old?'已移出复做':'已加入复做'):(old?'已取消完成':'已打卡'));
      }
    }else await api('open',{key:op,url:r.url});
  }catch(e){
    $('modal').close();
    const msg=e.message==='Failed to fetch'?'连接已断开，请重新启动题单打卡。':e.message;
    if(!data.length)$('rows').innerHTML='<div class="empty">'+esc(msg)+'</div>';
    notify(msg);
  }finally{locked=false}
}
function shuffle(){
  order=data.map(r=>r.id);
  for(let i=order.length-1;i>0;i--){
    const j=Math.floor(Math.random()*(i+1));
    [order[i],order[j]]=[order[j],order[i]];
  }
}
function zoom(n){
  scale=Math.max(12,Math.min(20,n));
  document.documentElement.style.setProperty('--size',scale+'px');
  notify('列表字号 '+scale+' px');
}
$('nav').onclick=e=>{
  const b=e.target.closest('button');if(!b)return;
  if(b.hasAttribute('data-back')){
    inTopic=false;
    summary();
    $('nav').scrollTop=0;
    return;
  }
  if(b.hasAttribute('data-section')){
    section=b.dataset.section||null;
    current=null;folds.clear();render(true);
    const active=$('nav').querySelector('.active');
    if(active){
      const panel=$('nav'), head=panel.querySelector('.navhead');
      const y=active.getBoundingClientRect().top-panel.getBoundingClientRect().top;
      if(y<head.offsetHeight || y+active.offsetHeight>panel.clientHeight)
        panel.scrollTop+=y-head.offsetHeight-5;
    }
  }else{
    view=b.dataset.view;
    inTopic=view!=='all'&&view!=='stars';
    section=null;
    reset();
    $('nav').scrollTop=0;
    if(inTopic)return;
  }
  if(compact.matches)document.body.classList.remove('toggled');
};
compact.addEventListener('change',()=>document.body.classList.remove('toggled'));
$('tabs').onclick=e=>{
  const b=e.target.closest('[data-tab]');if(!b)return;
  tab=+b.dataset.tab;render(true);
};
let lastRowClick=null;
$('manage').onclick=e=>{
  if(e.target.id==='manageOutline')return manageOutline();
  if(e.target.id==='newSection')editor('section',view,section);
  if(e.target.id==='newQuestion')editor('add',view,section);
};
$('rows').onclick=e=>{
  if(e.target.closest('.grip')||locked)return;
  if(e.target.id==='firstQuestion')return editor('add',view,section);
  const add=e.target.closest('[data-add]');
  if(add){
    const r=data[+add.dataset.add];
    return editor('add',r.mod,r.section);
  }
  const g=e.target.closest('[data-fold]');
  if(g){
    const k=g.dataset.fold;
    folds.has(k)?folds.delete(k):folds.add(k);render();return;
  }
  if(e.target.id==='reset'){if(view==='stars')view='all';section=null;reset();return}
  const el=e.target.closest('[data-id]');if(!el)return;
  const r=data[+el.dataset.id],b=e.target.closest('[data-job]');
  if(b){current=r;job(b.dataset.job,r);return}
  lastRowClick=e.detail?{x:e.clientX,y:e.clientY,time:e.timeStamp,r}:null;
  detail(r);
};
$('modal').onclick=e=>{
  // 详情立即弹出后，第二次点击会落在对话框或遮罩上。
  const first=lastRowClick;
  lastRowClick=null;
  if(first&&e.detail&&current===first.r&&e.timeStamp-first.time<420&&
      Math.hypot(e.clientX-first.x,e.clientY-first.y)<=5){
    e.preventDefault();
    $('modal').close();
    return job('url',first.r);
  }
  if(e.target===$('modal'))return $('modal').close();
  const b=e.target.closest('[data-job]');if(b)job(b.dataset.job,current);
};
$('modal').onclose=()=>{
  lastRowClick=null;
  document.querySelector('.chosen')?.classList.remove('chosen');
  if(current){
    const row=document.querySelector('[data-id="'+current.id+'"]');
    row?.classList.add('chosen');
    if($('modal').classList.contains('quick'))row?.focus({preventScroll:true});
  }
};
$('q').oninput=$('source').onchange=$('level').onchange=()=>{folds.clear();render(true)};
$('blind').onclick=()=>{blind=!blind;shuffle();folds.clear();render(true)};
$('draw').onclick=draw;
$('reload').onclick=()=>job('load');
$('menu').onclick=$('shade').onclick=()=>document.body.classList.toggle('toggled');
$('theme').onclick=()=>{$('theme').innerHTML=icon(document.documentElement.classList.toggle('dark')?'sun':'moon')};
$('zoom').onclick=()=>zoom(scale>=18?14:scale+2);
$('up').onclick=()=>window.scrollTo({top:0,behavior:'smooth'});
window.onscroll=()=>$('up').classList.toggle('visible',scrollY>420);
$('help').onclick=()=>show(icon('keys')+'快捷键'+closeBtn+[['搜索题目','Ctrl F'],['查看详情','单击题目'],['打开题面','双击题目 / Enter'],['切换完成状态','Space'],['上下选择题目','↑ ↓'],['调整列表字号','Ctrl + / −'],['关闭详情','Esc']].map(([a,b])=>'<div class="shortcut">'+a+'<kbd>'+b+'</kbd></div>').join(''));
document.onkeydown=e=>{
  if(drag&&e.key==='Escape'){stopDrag({pointerId:drag.id,type:'cancel'});return}
  const modal=$('modal');
  if(modal.open&&modal.classList.contains('quick')){
    if(e.key==='Escape'){e.preventDefault();modal.close();return}
    if(e.key==='Tab'){
      const buttons=[...modal.querySelectorAll('button:enabled,input:enabled,select:enabled,textarea:enabled')];
      if(!modal.contains(document.activeElement)||document.activeElement===(e.shiftKey?buttons[0]:buttons.at(-1))){
        e.preventDefault();
        (e.shiftKey?buttons.at(-1):buttons[0])?.focus();
      }
      return;
    }
  }
  if(modal.open&&($('editor')||$('outlineForm')))return;
  if(e.ctrlKey&&['+','=','-'].includes(e.key)){e.preventDefault();zoom(scale+(e.key==='-'?-1:1));return}
  if($('modal').open){
    if(e.key===' '&&!$('removeNow')&&current&&!e.repeat&&$('inside').querySelector('h2')){e.preventDefault();job('done',current)}
    return;
  }
  if(e.ctrlKey&&e.key.toLowerCase()==='f'){e.preventDefault();$('q').focus();$('q').select();return}
  if(e.target.matches('input,select'))return;
  if(e.key==='?')return $('help').click();
  const row=e.target.closest('[data-id]');
  if(e.key==='ArrowUp'||e.key==='ArrowDown'){
    const items=[...document.querySelectorAll('[data-id]')];if(!items.length)return;
    e.preventDefault();
    const pos=items.indexOf(row||document.querySelector('.chosen'));
    const next=items[Math.max(0,Math.min(items.length-1,pos+(e.key==='ArrowUp'?-1:1)))];
    current=data[+next.dataset.id];next.focus();next.scrollIntoView({block:'nearest'});return;
  }
  if(e.target.matches('button'))return;
  const r=row?data[+row.dataset.id]:current;
  if(r&&visible.includes(r)&&!e.repeat&&[' ','Enter'].includes(e.key)){
    e.preventDefault();current=r;job(e.key===' '?'done':'url',r);
  }
};
async function arrange(op,args){
  if(locked)return;
  locked=true;
  try{
    const payload=await api(op,args);
    install(payload);
    $('modal').close();
    render();
    if(op==='delete'){
      notify('已从当前小节删除');
      clearTimeout(toastTimer);
      const undo=document.createElement('button');
      undo.textContent='撤销';undo.id='undoDelete';
      undo.onclick=()=>arrange('undo',{token:payload.undo});
      $('toast').append(undo);
      toastTimer=setTimeout(()=>$('toast').textContent='',10000);
    }else notify(op==='undo'?'已恢复题目':'排序已保存');
  }catch(err){$('modal').close();notify(err.message)}
  finally{locked=false}
}
function confirmRemove(r){
  current=r;
  const shared=data.some(x=>x.url===r.url&&x!==r);
  show('删除题目'+closeBtn+'<h2>'+esc(r.title)+'</h2><p>'+esc(modules[r.mod][0]+' · '+r.section)+'</p>'+
    '<div class="hint">'+(shared?'只从本小节移除，其他小节中的同题、打卡和星标会保留。':'删除这条记录会一并移除它的打卡、星标和手动难度。题面文件不受影响。')+'</div>'+
    '<div class="actions"><button class="outline" data-job="close">取消</button><button class="danger" id="removeNow">确认删除</button></div>');
  $('removeNow').onclick=()=>arrange('delete',{mod:r.mod,section:r.section,url:r.url,title:r.title,tip:r.tip,done:r.done});
  $('inside').querySelector('.outline').focus();
}
function moveRow(r,t,after){
  if(!t||r===t||r.mod!==t.mod||r.section!==t.section)return;
  return arrange('move',{mod:r.mod,section:r.section,url:r.url,target:t.url,after});
}
let drag=null;
function markDrop(){
  if(!drag)return;
  const d=drag;
  d.target?.classList.remove('dropBefore','dropAfter');
  const el=document.elementFromPoint(d.x,d.y)?.closest('.row');
  const t=el&&data[+el.dataset.id];
  d.target=null;
  if(t&&t!==d.r&&t.mod===d.r.mod&&t.section===d.r.section){
    d.target=el;
    const rect=el.getBoundingClientRect();
    const fraction=(d.y-rect.top)/rect.height;
    d.after=fraction>0.65||(fraction>=0.35&&t.id>d.r.id);
    el.classList.add(d.after?'dropAfter':'dropBefore');
  }
}
function scrollDrag(){
  if(!drag)return;
  const y=drag.y, top=$('columns').getBoundingClientRect().bottom;
  const speed=y>innerHeight-55?12:y<top+35?-12:0;
  if(speed){window.scrollBy(0,speed);markDrop()}
  drag.frame=requestAnimationFrame(scrollDrag);
}
function stopDrag(e){
  if(!drag||e.pointerId!==drag.id)return;
  const d=drag;
  drag=null;
  cancelAnimationFrame(d.frame);
  d.row.classList.remove('moving');
  d.target?.classList.remove('dropBefore','dropAfter');
  document.body.classList.remove('dragging');
  if(e.type==='pointerup'&&d.target)moveRow(d.r,data[+d.target.dataset.id],d.after);
  else if(e.type==='pointerup'&&d.frame)notify('请拖到同一小节的另一道题上');
}
$('rows').onpointerdown=e=>{
  const handle=e.target.closest('.grip');
  if(!handle||e.button!==0||locked||drag||blind)return;
  const row=handle.closest('.row');
  handle.setPointerCapture(e.pointerId);
  drag={row,r:data[+row.dataset.id],id:e.pointerId,x:e.clientX,y:e.clientY};
  row.classList.add('moving');document.body.classList.add('dragging');
};
$('rows').onpointermove=e=>{
  if(!drag||e.pointerId!==drag.id)return;
  drag.x=e.clientX;drag.y=e.clientY;
  markDrop();
  if(!drag.frame)drag.frame=requestAnimationFrame(scrollDrag);
};
$('rows').onpointerup=$('rows').onpointercancel=$('rows').onlostpointercapture=stopDrag;
$('rows').addEventListener('keydown',e=>{
  if(!e.target.closest('.grip')||!['ArrowUp','ArrowDown'].includes(e.key))return;
  e.stopPropagation();e.preventDefault();
  const r=data[+e.target.closest('.row').dataset.id],down=e.key==='ArrowDown';
  const target=visible[visible.indexOf(r)+(down?1:-1)];
  moveRow(r,target,down)?.then(()=>{
    const saved=data.find(x=>x.mod===r.mod&&x.section===r.section&&x.url===r.url);
    if(saved)document.querySelector('[data-id="'+saved.id+'"] .grip')?.focus();
  });
});
async function manageOutline(){
  if(locked||blind||!inTopic)return;
  const mod=view;
  let result;
  locked=true;
  try{result=await api('outline',{mod})}
  catch(err){notify(err.message);return}
  finally{locked=false}
  if(view!==mod||blind||!inTopic)return;
  const {items,rev}=result, children=new Map();
  if(!items.length)return notify('当前专题没有章节');
  for(const item of items){
    if(!children.has(item.parent))children.set(item.parent,[]);
    children.get(item.parent).push(item);
  }
  const currentItem=items.find(x=>x.path===section);
  let active=currentItem||items[0],parent=active.parent;
  const siblings=()=>children.get(parent);
  const flatten=(id=-1)=> (children.get(id)||[]).flatMap(x=>[x,...flatten(x.id)]);
  const number=x=>String(children.get(-1).indexOf(x)+1).padStart(2,'0');
  const nameOf=x=>(x.parent===-1?number(x)+' ':'')+x.name.trim();
  const pathOf=x=>x.parent===-1?nameOf(x):pathOf(items[x.parent])+sep+nameOf(x);
  show(esc(modules[mod][0])+' · 目录管理'+closeBtn+
    '<form id="outlineForm"><select id="scope" aria-label="选择大节或小节"></select>'+
    '<small>拖动左侧手柄或点箭头排序，点标题编辑。保存时自动更新大节编号。</small>'+
    '<div id="outlineList"></div>'+
    '<label><span id="outlineLabel"></span><input id="outlineName" required maxlength="100"></label>'+
    '<label>方法介绍<textarea id="outlineIntro" rows="3" maxlength="3000" placeholder="可选，使用纯文本"></textarea></label>'+
    '<div role="alert"></div><div class="actions"><button type="button" class="outline" data-job="close">取消</button>'+
    '<button class="primary" type="submit">保存目录</button></div></form>');
  const form=$('outlineForm'),scope=$('scope'),list=$('outlineList');
  function options(){
    scope.innerHTML='<option value="-1">大节排序与编辑</option>'+
      flatten().filter(x=>children.has(x.id)).map(x=>'<option value="'+x.id+'">小节 · '+esc(pathOf(x))+'</option>').join('');
    scope.value=parent;
  }
  function select(item,scroll=true){
    active=item;
    const group=siblings();
    list.innerHTML=group.map((x,i)=>'<div class="outlineRow'+(x===active?' selected':'')+'" data-pos="'+i+'">'+
      '<button type="button" class="icon grip" title="拖动排序">'+icon('grip')+'</button>'+
      '<button type="button" class="outlineTitle">'+esc(nameOf(x))+'</button>'+
      '<button type="button" class="icon" data-shift="-1" title="上移" '+(i?'':'disabled')+'>↑</button>'+
      '<button type="button" class="icon" data-shift="1" title="下移" '+(i===group.length-1?'disabled':'')+'>↓</button></div>').join('');
    $('outlineLabel').textContent=parent===-1?'大节名称（无需填写编号）':'小节名称';
    $('outlineName').value=active.name;
    $('outlineIntro').value=active.intro;
    if(scroll)list.querySelector('.selected').scrollIntoView({block:'nearest'});
    options();
  }
  function shift(from,to){
    const group=siblings();
    if(from===to||to<0||to>=group.length)return;
    const [moved]=group.splice(from,1);
    group.splice(to,0,moved);
    select(moved);
  }
  $('outlineName').oninput=e=>{
    active.name=e.target.value;
    list.querySelector('.selected .outlineTitle').textContent=nameOf(active);
    options();
  };
  $('outlineIntro').oninput=e=>active.intro=e.target.value;
  scope.onchange=()=>{parent=Number(scope.value);list.scrollTop=0;select(siblings()[0])};
  list.onclick=e=>{
    const row=e.target.closest('.outlineRow');
    if(!row||e.target.closest('.grip'))return;
    const index=Number(row.dataset.pos);
    if(e.target.dataset.shift)shift(index,index+Number(e.target.dataset.shift));
    else select(siblings()[index],false);
  };
  list.onpointerdown=e=>{
    const grip=e.target.closest('.grip');
    if(!grip||e.button!==0||locked)return;
    const row=grip.closest('.outlineRow'),from=Number(row.dataset.pos);
    grip.setPointerCapture(e.pointerId);
    row.classList.add('moving');
    let target,frame,y=e.clientY;
    function mark(){
      target?.classList.remove('dropAfter','dropBefore');
      const rect=list.getBoundingClientRect();
      if(y<rect.top+20)list.scrollTop-=6;
      if(y>rect.bottom-20)list.scrollTop+=6;
      target=document.elementFromPoint(rect.left+40,Math.min(rect.bottom-4,Math.max(rect.top+4,y)))?.closest('.outlineRow');
      if(target&&target!==row)target.classList.add(+target.dataset.pos>from?'dropAfter':'dropBefore');
      frame=requestAnimationFrame(mark);
    }
    grip.onpointermove=ev=>{y=ev.clientY;if(!frame)mark()};
    grip.onpointerup=grip.onpointercancel=grip.onlostpointercapture=ev=>{
      cancelAnimationFrame(frame);
      grip.onpointermove=grip.onpointerup=grip.onpointercancel=grip.onlostpointercapture=null;
      row.classList.remove('moving');
      target?.classList.remove('dropAfter','dropBefore');
      if(ev.type==='pointerup'&&target)shift(from,Number(target.dataset.pos));
    };
  };
  form.onsubmit=async e=>{
    e.preventDefault();
    if(locked)return;
    locked=true;
    const alert=form.querySelector('[role=alert]');
    form.inert=true;
    try{
      const entries=flatten().map(({id,name,intro})=>({id,name,intro}));
      install(await api('saveOutline',{mod,rev,items:entries}));
      section=currentItem?pathOf(currentItem):null;
      folds.clear();$('modal').close();render();
      $('nav').querySelector('.active')?.scrollIntoView({block:'nearest'});
      notify('目录已保存');
    }catch(err){alert.textContent=err.message}
    finally{locked=false;form.inert=false}
  };
  select(active);
}
function install(payload){
  if(!payload.directory||!('undo' in payload))throw Error('请关闭旧窗口，重新双击题单打卡.pyw 启动新版。');
  directory=payload.directory;
  data=payload.rows.map((v,id)=>({...v,id,src:source(v.url)}));
  const missing=$('level').querySelector('[value="未分级"]');
  if(data.some(r=>r.level==null)){
    if(!missing)$('level').append(new Option('未分级','未分级'));
  }else if(missing)missing.remove();
  current=null;shuffle();
}
function editor(op,mod,path,r=null){
  if(locked||blind)return;
  const creating=op==='section', editing=op==='edit';
  const title=creating?'添加小节':editing?'编辑题目':'添加题目';
  const chapters=directory[mod].filter(s=>!s.includes(sep));
  const chapter=path?chapterOf(path):chapters[0];
  const shared=r&&data.some(x=>x!==r&&x.url===r.url);
  const fixed=shared||r?.url.startsWith('../');
  const options=(list,selected)=>list.map(s=>'<option'+(s===selected?' selected':'')+'>'+esc(s)+'</option>').join('');
  show(esc(modules[mod][0])+closeBtn+
    '<form id="editor"><strong>'+title+'</strong>'+
    (creating?
      '<label>所属章节<select name="chapter">'+options(chapters,chapter)+'</select></label>'+
      '<label>小节名称<input name="name" maxlength="80" required placeholder="例如：区间内的不同值"></label>'+
      '<label>方法介绍（选填）<input name="intro" maxlength="500" placeholder="写一句关键观察"></label>':
      '<p class="location">'+esc(path)+'</p>'+
      '<label>题目名称<input name="title" maxlength="300" required value="'+esc(r?.title||'')+'" placeholder="题号和题名"></label>'+
      '<label>题面链接<input name="url" required maxlength="2048" '+(fixed?'readonly':'')+' value="'+esc(r?.url||'')+'" placeholder="https://"></label>'+
      '<div id="difficultyInput"></div>'+
      '<label>介绍（主要训练点）<textarea name="tip" rows="3" maxlength="1500" placeholder="写下最值得练习的一步">'+esc(r?.tip||'')+'</textarea></label>'+
      '<small id="editNote"></small>')+
    '<div role="alert"></div><div class="actions"><button type="button" class="outline" data-job="close">取消</button>'+
    '<button class="primary" type="submit">'+(editing?'保存修改':title)+'</button></div></form>');
  const form=$('editor'), fields=form.elements;
  if(!creating){
    const check=()=>{
      const url=fields.url.value.trim(), kind=source(url);
      const existing=data.find(x=>x.url===url);
      const match=!editing&&existing;
      const box=$('difficultyInput'), score=existing?.level;
      const native=existing&&Number.isInteger(existing.rating?.[1])&&['LG','CF','AT'].includes(existing.rating[0]);
      box.innerHTML='';
      if((match&&score!=null)||native){
        box.innerHTML='<label>难度　'+badge(existing)+'</label>';
      }else if(kind==='QOJ'||kind==='本地'){
        box.innerHTML='<fieldset><legend>难度</legend>'+levels.map((s,i)=>'<label><input type="radio" name="level" value="'+s+'" '+((score||'普通')===s?'checked':'')+'><span>'+s+'<small>'+['铜牌','银牌','金牌'][i]+'</small></span></label>').join('')+'</fieldset>';
      }else if(kind==='洛谷'){
        box.innerHTML='<label>洛谷难度<select name="level">'+luogu.map((s,i)=>'<option value="'+(i||'')+'" '+(score===i?'selected':'')+'>'+s+'</option>').join('')+'</select></label>';
      }else if(bands[kind]){
        box.innerHTML='<label>'+kind+' 分数（选填）<input type="number" name="level" min="-9999" max="9999" step="1" placeholder="无分数可留空" value="'+(Number.isInteger(score)?score:'')+'"></label>';
      }
      $('editNote').textContent=match?'已收录此链接，将沿用已有难度和进度。':
        shared?'此题在多个小节出现，题名和介绍只改本处。':
        fixed?'本地题面由赛题索引定位，链接不可修改。':
        editing&&url!==r.url?'更换链接将保留打卡和星标，原链接的题解不会迁移。':'';
    };
    fields.url.oninput=check;check();
  }
  form.querySelector('input').focus();
  $('modal').scrollTop=0;
  form.onsubmit=async e=>{
    e.preventDefault();
    if(locked)return;
    const args=Object.fromEntries(new FormData(form));
    args.mod=mod;
    args.section=creating?args.chapter:path;
    if(!creating){
      const existing=data.find(x=>x.url===args.url.trim());
      if(!fields.level)args.level=existing?.level??null;
      else if(fields.level.value==='')args.level=null;
      else args.level=levels.includes(fields.level.value)?fields.level.value:Number(fields.level.value);
      args.tip=args.tip.replace(/[\r\n]+/g,' ');
    }
    if(editing)args.old={title:r.title,tip:r.tip,url:r.url,level:r.level};
    const submit=form.querySelector('[type=submit]');
    locked=true;submit.disabled=true;
    try{
      install(await api(op,args));
      $('modal').close();
      if(!editing){
        view=mod;inTopic=true;
        section=creating?args.chapter+sep+args.name.trim():path;
        reset();
      }else render();
      if(!creating){
        const saved=data.find(x=>x.mod===mod&&x.section===path&&x.url===args.url.trim());
        if(saved){
          current=saved;
          const el=document.querySelector('[data-id="'+saved.id+'"]');
          el?.classList.add('chosen');
          if(!editing)el?.scrollIntoView({block:'center'});
        }
      }
      $('nav').querySelector('.active')?.scrollIntoView({block:'nearest'});
      notify(creating?'小节已创建，可以添加题目了':editing?'修改已保存':'已添加题目');
    }catch(err){
      form.querySelector('[role=alert]').textContent=err.message;
    }finally{locked=false;submit.disabled=false}
  };
}
setInterval(()=>api('ping').catch(()=>{}),30000);
job('load');

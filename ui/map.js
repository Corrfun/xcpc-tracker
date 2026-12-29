'use strict';

const byId=id=>document.getElementById(id);
const sep=' › ';
let mapping=false, mapScale=1;
function topicTree(key){
  const node=(name,path,parent)=>({name,path,parent,children:new Map(),rows:[]});
  const root=node('',null,null);
  for(const row of subset(key)){
    let n=root;
    n.rows.push(row);
    for(const name of row.section.split(sep).filter(Boolean)){
      if(!n.children.has(name)){
        n.children.set(name,node(name,n.path?n.path+sep+name:name,n));
      }
      n=n.children.get(name);
      n.rows.push(row);
    }
  }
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
function guide(n){
  return routes[view]?.[n.name] || [n.name,n.rows.find(r=>r.section===n.path)?.note||''];
}
function plainNote(text){
  const signs={sum:'∑',mid:'∣',gcd:'gcd',varphi:'φ',mu:'μ',lfloor:'⌊',rfloor:'⌋'};
  return text.replace(/\x60/g,'').replace(/\$(.+?)\$/g,(_,math)=>math
    .replace(/\\binom jk/g,'C(j,k)').replace(/\\ /g,' ')
    .replace(/\\([a-z]+)/g,(raw,key)=>signs[key]||raw));
}
function mapNode(n,center,selected){
  const [done,total]=progressOf(n);
  const title=n.name||modules[view][0], question=guide(n)[0];
  const hint=!center && !n.children.size && title===question?plainNote(guide(n)[1]):'';
  const state=done===total?' complete':done?' started':'';
  return '<button class="branch'+(center?' anchor':'')+state+'" data-path="'+esc(n.path)+'" aria-pressed="'+(selected===n)+'">'+
    '<span><small>'+(title===question?'练习方向':esc(title))+'</small><em>'+done+' / '+total+'</em></span>'+
    '<b>'+esc(question)+'</b>'+(hint?'<div class="branchTip">'+esc(hint)+'</div>':'')+'</button>';
}
function routeInfo(n){
  const [q,tip,...links]=guide(n);
  const [done,total]=progressOf(n);
  let html='<small>'+esc(n.name||modules[view][0])+' · '+done+' / '+total+'</small><h2>'+esc(q)+'</h2>'+
    '<p>'+esc(plainNote(tip))+'</p><button class="primary" id="practice">进入练习 '+icon('right')+'</button>';
  for(const [key,title] of links){
    const row=subset(key).find(r=>r.section.split(sep).includes(title));
    if(!row)continue;
    const path=row.section.split(sep);
    html+='<button class="related" data-topic="'+esc(key)+'" data-path="'+esc(path.slice(0,path.indexOf(title)+1).join(sep))+'">'+
      esc(modules[key][0]+' · '+sectionName(title))+icon('right')+'</button>';
  }
  if(n.children.size===0){
    for(const r of unique(n.rows).slice(0,2)){
      html+='<button class="sample" data-example="'+r.id+'"><b>'+esc(r.title)+'</b>'+esc(r.tip)+'</button>';
    }
  }else if(!n.parent)html+='<p class="mapHint">点分支继续判断，点中心退回上层。拖动画布平移，Ctrl + 滚轮缩放。</p>';
  return html;
}
function renderMap(){
  const available=!!routes[view]&&!blind;
  if(!available)mapping=false;
  byId('modes').hidden=!available;
  byId('toMap').setAttribute('aria-pressed',String(mapping));
  byId('toList').setAttribute('aria-pressed',String(!mapping));
  document.body.classList.toggle('mapping',mapping);
  if(!mapping)return false;
  const path=trail(topicTree(view),section);
  const active=path.at(-1);
  section=active.path;
  const center=active.children.size?active:active.parent||active;
  byId('trail').innerHTML=path.map(n=>'<button data-path="'+esc(n.path)+'">'+esc(n.name||modules[view][0])+'</button>').join(icon('right'));
  byId('tree').innerHTML=mapNode(center,true,active)+'<div class="fork">'+[...center.children.values()].map(n=>
    '<div>'+mapNode(n,false,active)+'</div>').join('')+'</div>';
  byId('routeInfo').innerHTML=routeInfo(active);
  byId('practice').disabled=!active.rows.length;
  scaleMap(mapScale,true);
  return true;
}
function scaleMap(next,reset=false){
  const area=byId('canvas'),tree=byId('tree');
  const x=(area.scrollLeft+area.clientWidth/2)/mapScale;
  const y=(area.scrollTop+area.clientHeight/2)/mapScale;
  mapScale=Math.min(1.8,Math.max(.5,Math.round(next*10)/10));
  tree.style.zoom=mapScale;
  byId('mapReset').textContent=Math.round(mapScale*100)+'%';
  area.scrollLeft=reset?0:x*mapScale-area.clientWidth/2;
  area.scrollTop=reset?0:y*mapScale-area.clientHeight/2;
  const selected=tree.querySelector('.fork [aria-pressed=true]');
  if(reset&&selected)area.scrollTop+=selected.getBoundingClientRect().top-area.getBoundingClientRect().top-area.clientHeight/2+35;
}
function switchMode(on){
  mapping=on;
  current=null;
  render(true);
}
byId('toMap').onclick=()=>switchMode(true);
byId('toList').onclick=()=>switchMode(false);
byId('q').onfocus=()=>{if(mapping)switchMode(false)};
byId('mind').onclick=e=>{
  const b=e.target.closest('button');
  if(!b)return;
  if(b.id==='practice'){mapping=false;reset();return}
  if(b.id==='mapReset')return scaleMap(1,true);
  if(b.dataset.step)return scaleMap(mapScale+Number(b.dataset.step));
  if(b.dataset.example!==undefined){
    current=data[+b.dataset.example];
    return detail(current,false);
  }
  if(b.dataset.path===undefined)return;
  if(b.dataset.topic)view=b.dataset.topic;
  inTopic=true;
  const previous=section;
  section=b.dataset.path||null;
  if(b.classList.contains('anchor')&&section&&b.dataset.path===previous) section=section.split(sep).slice(0,-1).join(sep)||null;
  current=null;
  render(true);
  byId('nav').querySelector('.active')?.scrollIntoView({block:'nearest'});
};
const area=byId('canvas');
area.onwheel=e=>{
  if(!e.ctrlKey)return;
  e.preventDefault();
  scaleMap(mapScale+(e.deltaY<0 ? .1 : -.1));
};
area.onpointerdown=e=>{
  if(e.button!==0||e.pointerType==='touch'||e.target.closest('button'))return;
  area.setPointerCapture(e.pointerId);
  const x=e.clientX+area.scrollLeft,y=e.clientY+area.scrollTop;
  area.onpointermove=ev=>area.scrollTo(x-ev.clientX,y-ev.clientY);
  area.onlostpointercapture=()=>{area.onpointermove=null};
};

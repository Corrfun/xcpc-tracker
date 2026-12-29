'use strict';
// Shared lighting and drawing primitives for the topic banners.
const paintTopic = (() => {
  const colors = {
    all:  ['#263baf','#5061e7','#3274ea','#3457d9','#97f5ff'],
    star: ['#934322','#c56326','#ea9541','#ad5017','#ffed9c'],
    ds:   ['#203fbd','#345fee','#5450d8','#315eea','#93f5ff'],
    str:  ['#006354','#078575','#17a39b','#047967','#99ffd6'],
    math: ['#49229a','#7740cf','#a052db','#7540c8','#efc2ff'],
    dp:   ['#075080','#0877ac','#10a4b5','#006e9c','#9effee'],
    graph:['#9b304b','#cb4562','#ec7a63','#ba365a','#ffd2ad'],
    geo:  ['#145954','#1e8073','#5eab72','#147665','#d5ff9e'],
    game: ['#392576','#6042ad','#4b7acd','#5944ba','#a5ebff'],
    prune: ['#793062','#ac417b','#da6b87','#9f336f','#ffe1ac'],
    greedy: ['#145738','#21824a','#72aa38','#197341','#e5ff9d'],
    idea: ['#92401d','#c45a22','#f79546','#b54b16','#ffe69a']
  };
  const path=(d,fill='none',width=2)=>`<path d="${d}" fill="${fill}" stroke-width="${width}"/>`;
  const dot=(x,y,r,fill='url(#glass)')=>`<circle cx="${x}" cy="${y}" r="${r}" fill="${fill}"/>`;
  const move=(x,y,body,tf='')=>`<g transform="translate(${x} ${y}) ${tf}">${body}</g>`;
  const glass='url(#glass)', shade='url(#shadeFill)';
  const tile=(x,y,bright)=>move(x,y,
    path('M-21 0v7L0 18l21-11V0',shade,1)+path('M-21 0 0-11 21 0 0 11Z',bright?glass:'var(--middle)',1));
  const art={
    star:()=>move(0,0,[-1,1,0].map(i=>move(i*80,i?12:0,path("M0-65 20-22 67-16 33 16 42 63 0 40-42 63-33 16-67-16-20-22Z",i?shade:glass,3),"rotate("+i*18+") scale("+(i ? 0.5 : 1)+")")).join("")),
    all:()=>[-1,1,0].map(i=>move(i*61,i?5:-4,
      '<rect x="-45" y="-54" width="90" height="116" rx="13" fill="url(#shadeFill)"/>'+
      '<rect x="-45" y="-60" width="90" height="116" rx="13" fill="url(#glass)"/>'+
      '<g stroke="var(--start)" stroke-width="4">'+
      [0,1,2].map(j=>move(-30,22*j-22,path('M0 0l4 4 8-9M21 0h36','none',4))).join('')+'</g>',
      'rotate('+i*17+')')).join(''),
    str:()=>'<g transform="rotate(-11)">'+
      path('M-124 -22H124M-38 33H123M-89 4v27h36','none',2)+
      [...'ABABAABA'].map((a,i)=>move((i<5?i-2:i-6)*46+(i<5?0:46),i<5?-22:33,
        '<rect x="-20" y="-18" width="40" height="46" rx="8" fill="url(#shadeFill)"/>'+
        '<rect x="-20" y="-22" width="40" height="44" rx="8" fill="'+(i<2?'var(--middle)':glass)+'"/>'+
        '<text y="8" text-anchor="middle" font-family="Consolas,monospace" font-size="25" font-weight="bold" stroke="none" fill="'+(i<2?'white':'var(--start)')+'">'+a+'</text>')).join('')+'</g>',
    math:()=>[-25,25].map(a=>'<ellipse rx="124" ry="42" transform="rotate('+a+')" stroke-opacity=".7"/>').join('')+
      dot(-101,-51,7)+dot(87,-62,5)+dot(102,13,9)+
      path('M-33-48H41v21H31l-5-8h-33L23 0-8 35h36l5-10h10v24h-80v-9L0 0-33-39Z',glass),
    dp:()=>Array.from({length:25},(_,i)=>{
      const a=Math.floor(i/5),b=i%5,lit=[0,1,6,11,12,13,18,19,24].includes(i);
      return tile((b-a)*23,(a+b-4)*13+(lit?-8:3),lit);
    }).join(''),
    graph:()=>{
      const points=[[-108,12],[-55,-49],[-40,51],[12,-5],[67,-54],[69,47],[112,-8]];
      const edges=[[0,1],[0,2],[1,2],[1,3],[2,3],[3,4],[3,5],[4,5],[4,6],[5,6]];
      return edges.map(([a,b])=>path('M'+points[a]+'L'+points[b],'none',2)).join('')+
        path('M-108 12-55-49 12-5 69 47 112-8','none',5)+
        points.map(([x,y],i)=>dot(x,y+4,15,shade)+dot(x,y,15,i===2||i===4?'var(--middle)':glass)).join('');
    },
    geo:()=>'<g stroke-dasharray="4 5">'+dot(0,0,74,'none')+path('M-130 24h260M-34-80V80')+'</g>'+
      '<g fill-opacity=".33">'+path('M-97 50-27-59 97 16 42 61Z',glass,2)+'</g>'+
      path('M-97 50 97 16M-27-59 42 61M-38-43l14 9 10-15','none',2)+
      [[-97,50],[-27,-59],[97,16],[42,61]].map(p=>dot(...p,7)).join(''),
    game:()=>Array.from({length:16},(_,i)=>tile((i%4-Math.floor(i/4))*22,(i%4+Math.floor(i/4))*10+29,(i%2+Math.floor(i/4))%2)).join('')+
      move(36,15,path('M-27 24h54v-9l-9-7-4-32 10-8v-25H13v10H5v-10H-5v10h-8v-10h-11v25l10 8-4 32-9 7Z',shade))+
      move(-25,7,path('M-41 34h79l-6-13C38-12 24-51-4-58l-18-13 2 20-26 29 10 12 26-10Q-9-6-30 6L-36 21Z',glass)+
        dot(-18,-34,3,'var(--start)')+'<g stroke="var(--middle)">'+path('M-36 21H32M0-48Q26-25 17 10','none',4)+'</g>'),
    prune:()=>path('M0-45V-25H-65V0M0-25H65V0M-65 0V23H-103V52M-65 23H-27V52M65 0V23H27V52M65 23H103V52','none',3)+
      path('M0-45V-25H65V23H27V52','none',6)+dot(0,-45,13)+dot(-65,0,10,shade)+dot(65,0,12)+
      dot(-103,52,8,shade)+dot(-27,52,8,shade)+dot(103,52,8,shade)+dot(27,52,15)+
      '<path d="M19 52l6 6 10-13" stroke="var(--start)" stroke-width="4"/>',
    greedy:()=>[0,1,2,3].map(i=>move(i*49-75,47,
      '<rect x="-17" y="'+(-14-i*19)+'" width="34" height="'+(27+i*19)+'" rx="6" fill="url(#shadeFill)"/>'+
      '<rect x="-17" y="'+(-20-i*19)+'" width="34" height="'+(27+i*19)+'" rx="6" fill="url(#glass)"/>')).join('')+
      path('M-99 5-49-37-14-18 73-70M43-73 73-70 62-42','none',6),
    idea:()=>Array.from({length:9},(_,i)=>move(0,-9,path('M0-55V-68','none',4),'rotate('+((i-4)*31)+')')).join('')+
      path('M-21 35C-21 19-45 15-45-14a45 45 0 1 1 90 0C45 15 21 19 21 35Z',glass)+
      '<g stroke="var(--start)">'+path('M-8 35V12L-20-6l11-5L0-1 9-11 20-6 8 12V35','none',4)+'</g>'+
      path('M-18 45h36M-15 56h30M-6 67H6','none',6)
  };
  let last;
  return key=>{
    if(key===last)return;
    last=key;
    const hero=document.querySelector('.hero');
    colors[key].forEach((v,i)=>document.documentElement.style.setProperty('--'+['start','middle','end','toneMain','glint'][i],v));
    hero.dataset.art=key;
    const slot=document.getElementById('illustration');
    if(key==='ds'){slot.innerHTML='';return}
    slot.innerHTML=`<svg viewBox="0 0 600 180" fill="none" stroke="white" stroke-linecap="round" stroke-linejoin="round">
      <defs>
        <linearGradient id="glass" x2=".8" y2="1"><stop stop-color="white"/><stop offset=".6" stop-color="var(--glint)"/><stop offset="1" stop-color="var(--glint)" stop-opacity=".8"/></linearGradient>
        <linearGradient id="shadeFill"><stop stop-color="var(--middle)"/><stop offset="1" stop-color="var(--start)"/></linearGradient>
        <pattern id="net" width="70" height="40" patternUnits="userSpaceOnUse"><path d="M0 20 35 0 70 20 35 40Z" opacity=".18" stroke-width=".8"/><circle cx="35" r="1.2" fill="white" opacity=".4"/></pattern>
      </defs>
      <rect width="600" height="180" fill="url(#net)" stroke="none"/>
      <g opacity=".52" stroke-dasharray="4 6"><path d="M44 151 241 38 472 170 611 90M124 33 317 143 570 0"/></g>
      <g fill="white" stroke="none"><path id="spark" d="M0-10 2-2 10 0 2 2 0 10-2 2-10 0-2-2Z" transform="translate(211 78)"/><use href="#spark" x="325" y="-44"/><use href="#spark" x="298" y="59"/></g>
      ${dot(246,139,4)}${dot(302,30,3)}${dot(562,90,4)}
      <g transform="translate(389 90)" stroke-width="1.5">${art[key]()}</g>
    </svg>`;
  };
})();
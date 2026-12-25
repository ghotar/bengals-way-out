{
const D=JSON.parse(document.getElementById('data').textContent);
const NAME={WB:'West Bengal',BD:'Bangladesh',JV:'Java',CT:'Central Thailand',NE:'Northeast Thailand',SL:'Sri Lanka'};
const NS='http://www.w3.org/2000/svg';
const css=v=>`var(--${v})`;const col=k=>css('c'+k);
const pts=s=>s.p||s.v.map((v,i)=>[s.y0+i,v]);
const nm=s=>s.name||NAME[s.k];
const el=(p,t,a={},x)=>{const e=document.createElementNS(NS,t);for(const k in a)e.setAttribute(k,a[k]);if(x!=null)e.textContent=x;p&&p.appendChild(e);return e};
const h=(p,t,c,x)=>{const e=document.createElement(t);if(c)e.className=c;if(x!=null)e.textContent=x;p&&p.appendChild(e);return e};
const F={n0:v=>Math.round(v).toLocaleString('en-US'),n1:v=>(+v).toFixed(1),n2:v=>(+v).toFixed(2),usd:v=>'$'+Math.round(v).toLocaleString('en-US'),usdk:v=>v>=1000?'$'+(+(v/1000).toFixed(1))+'k':'$'+v,pc:v=>(+(+v).toFixed(1))+'%',m1:v=>(+(+v).toFixed(1))+'',ms:v=>(v>0?'+':v<0?'−':'')+Math.abs(v).toFixed(1)};
const tip=h(document.body,'div','tip');tip.setAttribute('role','status');
function showTip(x,y,title,rows){tip.replaceChildren();h(tip,'b','',title);for(const [c,n,v] of rows){const r=h(tip,'div','tr');const s=h(r,'i');s.style.background=c;h(r,'span','',n);h(r,'em','',v)}tip.style.display='block';const w=tip.offsetWidth,hh=tip.offsetHeight;tip.style.left=Math.max(6,Math.min(innerWidth-w-6,x+14+w>innerWidth?x-w-14:x+14))+'px';tip.style.top=Math.max(6,y-hh-12<6?y+16:y-hh-12)+'px'}
const hideTip=()=>{tip.style.display='none'};
function ticks(a,b,n,log){if(log){const o=[];for(let e=Math.floor(Math.log10(a));e<=Math.ceil(Math.log10(b));e++)for(const m of(n>6?[1,2,5]:[1,2,5])){const v=m*10**e;if(v>=a*.999&&v<=b*1.001)o.push(v)}return o.length>7?o.filter(v=>/^1/.test(String(v))||/^5/.test(String(v))):o}
 const st=(b-a)/n,p=10**Math.floor(Math.log10(st)),q=st/p,s=(q<1.5?1:q<3.5?2:q<7.5?5:10)*p,o=[];for(let v=Math.ceil(a/s-1e-9)*s;v<=b+s*1e-6;v+=s)o.push(+v.toFixed(8));return o}
const scale=(a,b,p,q,log)=>{const f=log?Math.log:x=>x;return v=>p+(q-p)*(f(v)-f(a))/(f(b)-f(a))};
function frame(host,o){const W=host.clientWidth,H=o.h||(W<420?230:280);const m={t:o.title?26:12,r:o.r??14,b:o.xl?42:26,l:o.l??46};
 const s=el(host,'svg',{width:W,height:H,viewBox:`0 0 ${W} ${H}`,role:'img',tabindex:0,'aria-label':(o.title?o.title+'. ':'')+(o.aria||'Chart; the numbers are in the table below')});
 if(o.title)el(s,'text',{x:0,y:15,class:'pt'},o.title);
 const x=scale(o.x[0],o.x[1],m.l,W-m.r,o.logx),y=o.inv?scale(o.y[0],o.y[1],m.t,H-m.b,o.log):scale(o.y[0],o.y[1],H-m.b,m.t,o.log);
 for(const v of ticks(o.y[0],o.y[1],H<200?3:5,o.log)){el(s,'line',{x1:m.l,x2:W-m.r,y1:y(v),y2:y(v),class:v===0?'base':'grid'});el(s,'text',{x:m.l-6,y:y(v)+4,class:'ax','text-anchor':'end'},(o.fmt||F.n0)(v))}
 for(const v of(o.xt||ticks(o.x[0],o.x[1],Math.max(2,Math.floor((W-m.l-m.r)/64)),o.logx))){const px=x(v);el(s,'text',{x:Math.min(px,W-18),y:H-m.b+17,class:'ax','text-anchor':'middle'},(o.xfmt||String)(v))}
 if(o.xl)el(s,'text',{x:(m.l+W-m.r)/2,y:H-4,class:'ax','text-anchor':'middle'},o.xl);
 return{s,x,y,W,H,m}}
const dash={proj2x:'5 3',proj:'6 4',proj2:'2 4'};
const dpath=(p,x,y)=>'M'+p.map(a=>x(a[0]).toFixed(1)+' '+y(a[1]).toFixed(1)).join('L');
function line(host,o){const S=o.s,all=S.flatMap(pts),W=host.clientWidth;
 const xs=o.x||[Math.min(...all.map(a=>a[0])),Math.max(...all.map(a=>a[0]))];
 const lab=o.lab!==false&&W>=520;
 const g=frame(host,{...o,x:xs,r:lab?(o.labw||128):14});const{s,x,y,H,m}=g;
 for(const b of o.bands||[]){el(s,'rect',{x:x(b[0]),y:m.t,width:x(b[1])-x(b[0]),height:H-m.t-m.b,class:'band'});if(W>420)el(s,'text',{x:x(b[0])+3,y:m.t+12,class:'nt'},b[2])}
 for(const r of o.ref||[]){el(s,'line',{x1:m.l,x2:W-g.m.r,y1:y(r[0]),y2:y(r[0]),class:'ref'});el(s,'text',{x:m.l+4,y:y(r[0])-5,class:'nt'},r[1])}
 for(const v of o.vl||[]){el(s,'line',{x1:x(v[0]),x2:x(v[0]),y1:m.t,y2:H-m.b,class:'ref'});if(W>420)el(s,'text',{x:x(v[0])+4,y:m.t+12,class:'nt'},v[1])}
 const ends=[];
 for(const q of S){const p=pts(q).filter(a=>a[0]>=xs[0]&&a[0]<=xs[1]);if(!p.length)continue;const c=col(q.k);
  if(q.kind!=='pts')el(s,'path',{d:dpath(p,x,y),fill:'none',stroke:c,'stroke-width':q.kind==='thin'?1.4:2.4,'stroke-opacity':q.kind==='thin'?.6:1,'stroke-dasharray':dash[q.kind]||'','stroke-linejoin':'round'});
  if(/pts/.test(q.kind)&&p.length<40)for(const a of p)el(s,'circle',{cx:x(a[0]),cy:y(a[1]),r:q.kind==='pts'?5:4,fill:q.kind==='linepts2'?css('bg'):c,stroke:q.kind==='linepts2'?c:css('bg'),'stroke-width':2});
  const e=p[p.length-1];if(!/thin|proj2$/.test(q.kind)&&!q.nolab)ends.push({k:q.k,n:nm(q),x:e[0],y:y(e[1]),px:x(e[0])})}
 if(lab){const by={};for(const e of ends){const id=e.n;if(!by[id]||by[id].x<e.x)by[id]=e}const L=Object.values(by).filter(e=>e.px>W-g.m.r-70).sort((a,b)=>a.y-b.y);
  for(let i=1;i<L.length;i++)L[i].y=Math.max(L[i].y,L[i-1].y+15);const ov=L.length?L[L.length-1].y-(H-m.b):0;if(ov>0)L.forEach(e=>e.y-=ov);
  for(const e of L){el(s,'circle',{cx:W-g.m.r+9,cy:e.y,r:4,fill:col(e.k)});el(s,'text',{x:W-g.m.r+17,y:e.y+4,class:'lb'},e.n)}}
 const cur=el(s,'line',{y1:m.t,y2:H-m.b,class:'cur',visibility:'hidden'});const dots=el(s,'g');
 const years=[...new Set(all.map(a=>a[0]))].filter(v=>v>=xs[0]&&v<=xs[1]).sort((a,b)=>a-b);let at=years[years.length-1];
 const go=(yr,cx,cy)=>{at=yr;cur.setAttribute('x1',x(yr));cur.setAttribute('x2',x(yr));cur.setAttribute('visibility','visible');dots.replaceChildren();const rows=[];
  for(const q of S){const p=pts(q);let b=null;for(const a of p)if(!b||Math.abs(a[0]-yr)<Math.abs(b[0]-yr))b=a;if(!b||Math.abs(b[0]-yr)>(p.length<16?3:0))continue;rows.push([col(q.k),nm(q)+(/proj/.test(q.kind)&&!q.name?' (projection)':'')+(b[0]!==yr?` (${b[0]})`:''),(o.tf||o.fmt||F.n0)(b[1])]);el(dots,'circle',{cx:x(b[0]),cy:y(b[1]),r:4,fill:col(q.k),stroke:css('bg'),'stroke-width':1.5})}
  if(rows.length)showTip(cx,cy,(o.xname||'')+yr,rows);else hideTip()};
 const off=()=>{hideTip();cur.setAttribute('visibility','hidden');dots.replaceChildren()};
 s.addEventListener('pointermove',e=>{const r=s.getBoundingClientRect(),px=e.clientX-r.left;let b=years[0];for(const v of years)if(Math.abs(x(v)-px)<Math.abs(x(b)-px))b=v;go(b,e.clientX,e.clientY)});
 s.addEventListener('pointerleave',off);s.addEventListener('blur',off);
 s.addEventListener('keydown',e=>{const d=e.key==='ArrowRight'?1:e.key==='ArrowLeft'?-1:0;if(!d)return;e.preventDefault();const i=Math.max(0,Math.min(years.length-1,years.indexOf(at)+d)),r=s.getBoundingClientRect();go(years[i],r.left+x(years[i]),r.top+40)});
}
function multi(host,list,min=250){const g=h(host,'div','grid');g.style.setProperty('--min',min+'px');return list.map(f=>{const c=h(g,'div','cell');return[c,f]}).map(([c,f])=>f(c))}
function path(host,o){const g=frame(host,{...o,r:16}),{s,x,y}=g;
 for(const q of o.paths){const t=o.upto?q.t.filter(a=>a[0]<=o.upto):q.t;if(!t.length)continue;const p=t.map(a=>[a[1],a[2]]);
  el(s,'path',{d:dpath(p,x,y),fill:'none',stroke:col(q.k),'stroke-width':2.2,'stroke-linejoin':'round'});
  t.forEach((a,i)=>{const last=i===t.length-1,mk=o.marks?o.marks.includes(a[0]):a[0]%10===0;if(!last&&!mk&&i)return;const c=el(s,'circle',{cx:x(a[1]),cy:y(a[2]),r:last?7:3.5,fill:col(q.k),stroke:css('bg'),'stroke-width':1.5});
   if(last||i===0)el(s,'text',{x:x(a[1])+(last&&x(a[1])>g.W-(g.W>520?140:60)?-10:10),y:y(a[2])+((last?o.dy:o.dy0)?.[q.k]||4),class:'nt','text-anchor':last&&x(a[1])>g.W-(g.W>520?140:60)?'end':'start'},(last&&g.W>520?(q.name||NAME[q.k])+' ':'')+a[0])})}
 const all=o.paths.flatMap(q=>(o.upto?q.t.filter(a=>a[0]<=o.upto):q.t).map(a=>[q,a]));
 s.addEventListener('pointermove',e=>{const r=s.getBoundingClientRect(),px=e.clientX-r.left,py=e.clientY-r.top;let b=null,d=1e9;for(const z of all){const k=(x(z[1][1])-px)**2+(y(z[1][2])-py)**2;if(k<d){d=k;b=z}}if(d>2500)return hideTip();showTip(e.clientX,e.clientY,(b[0].name||NAME[b[0].k])+', '+b[1][0],[[col(b[0].k),o.xn,(o.xfmt||F.n0)(b[1][1])],[col(b[0].k),o.yn,(o.tf||o.fmt||F.n0)(b[1][2])]])});
 s.addEventListener('pointerleave',hideTip)}
function bars(host,o){const n=o.cats.length;const g=frame(host,{...o,x:[0,n],xt:[],r:6}),{s,x,y,H,m}=g;const bw=Math.min(24,(x(1)-x(0))*.8/o.sets.length-2);
 o.cats.forEach((c,i)=>{const cx=x(i+.5);el(s,'text',{x:cx,y:H-m.b+17,class:'ax','text-anchor':'middle'},c);
  o.sets.forEach((q,j)=>{const v=q.v[i],a=y(Math.max(0,v)),b=y(Math.min(0,v)),bx=cx+(j-o.sets.length/2)*(bw+2)+1;el(s,'rect',{x:bx,y:a,width:bw,height:Math.max(1.5,b-a),rx:2,fill:q.c});el(s,'text',{x:bx+bw/2,y:v>=0?a-4:b+12,class:'vl','text-anchor':'middle'},(o.vf||F.n1)(v).replace('-0.0','0.0'));});
  const r=el(s,'rect',{x:x(i),y:m.t,width:x(1)-x(0),height:H-m.t-m.b,fill:'transparent'});r.addEventListener('pointermove',e=>showTip(e.clientX,e.clientY,(o.title?o.title+', ':'')+c,o.sets.map(q=>[q.c,q.n,(o.tf||F.m1)(q.v[i])])));r.addEventListener('pointerleave',hideTip)})}
function rows(host,o){const W=host.clientWidth,rh=o.rh||(W<520?46:30),lw=W<520?0:(o.lw||230),H=o.rows.length*rh+34,r=o.pr??58;const s=el(host,'svg',{width:W,height:H,role:'img','aria-label':o.aria||'Chart; the numbers are in the table below'});
 const x=scale(o.x[0],o.x[1],lw?lw+6:14,W-r,o.log);for(const v of ticks(o.x[0],o.x[1],W<520?4:6,o.log)){el(s,'line',{x1:x(v),x2:x(v),y1:4,y2:H-26,class:v===0?'base':'grid'});el(s,'text',{x:x(v),y:H-9,class:'ax','text-anchor':'middle'},(o.fmt||F.n0)(v))}
 o.rows.forEach((q,i)=>{const cy=i*rh+(lw?rh/2+4:rh*.72),c=q.k?col(q.k):css('ink');el(s,'text',{x:lw?lw-4:4,y:lw?cy+4:i*rh+15,class:'lb','text-anchor':lw?'end':'start'},q.n);
  if(q.v==null){el(s,'text',{x:x(o.x[0])+6,y:cy+4,class:'nt'},q.miss||'No figure found');return}
  if(q.lo!=null)el(s,'line',{x1:x(q.lo),x2:x(q.hi),y1:cy,y2:cy,stroke:c,'stroke-width':6,'stroke-linecap':'round','stroke-opacity':.35});
  if(o.bar)el(s,'line',{x1:x(o.bar===true?o.x[0]:o.bar),x2:x(q.v),y1:cy,y2:cy,stroke:c,'stroke-width':10,'stroke-opacity':q.soft?.55:1});else if(q.dot!==false)el(s,'circle',{cx:x(q.v),cy,r:6,fill:c,stroke:css('bg'),'stroke-width':1.5});
  if(q.v2!=null)el(s,'circle',{cx:x(q.v2),cy,r:6,fill:css('bg'),stroke:c,'stroke-width':2});
  el(s,'text',{x:Math.min(W-2,x(Math.max(q.v,q.hi??q.v,q.v2??q.v))+11),y:cy+4,class:'vl','text-anchor':'start'},q.t||(o.vf||o.fmt||F.n0)(q.v));
  const z=el(s,'rect',{x:0,y:i*rh,width:W,height:rh,fill:'transparent'});z.addEventListener('pointermove',e=>showTip(e.clientX,e.clientY,q.n,(q.tip||[['Value',(o.vf||o.fmt||F.n0)(q.v)]]).map(a=>[c,a[0],a[1]])));z.addEventListener('pointerleave',hideTip)})}
function stack(host,o){const yrs=o.years,g=frame(host,{...o,x:[yrs[0],yrs[yrs.length-1]],r:10}),{s,x,y,H,m}=g;let base=yrs.map(()=>0);
 for(const L of o.layers){const top=base.map((b,i)=>b+(L.v[i]||0));el(s,'path',{d:'M'+yrs.map((v,i)=>x(v).toFixed(1)+' '+y(top[i]).toFixed(1)).join('L')+'L'+yrs.map((v,i)=>[v,i]).reverse().map(([v,i])=>x(v).toFixed(1)+' '+y(base[i]).toFixed(1)).join('L')+'Z',fill:L.c,stroke:css('bg'),'stroke-width':1.5});base=top}
 const cur=el(s,'line',{y1:m.t,y2:H-m.b,class:'cur',visibility:'hidden'});
 s.addEventListener('pointermove',e=>{const px=e.clientX-s.getBoundingClientRect().left;let b=0;yrs.forEach((v,i)=>{if(Math.abs(x(v)-px)<Math.abs(x(yrs[b])-px))b=i});cur.setAttribute('x1',x(yrs[b]));cur.setAttribute('x2',x(yrs[b]));cur.setAttribute('visibility','visible');showTip(e.clientX,e.clientY,(o.title||'')+', '+yrs[b],[...o.layers].reverse().map(L=>[L.c,L.n,(o.tf||F.n0)(L.v[b]||0)]))});s.addEventListener('pointerleave',()=>{hideTip();cur.setAttribute('visibility','hidden')})}
// table helpers
const tLine=S=>{S=S.filter(s=>pts(s).length);const ys=[...new Set(S.flatMap(s=>pts(s).map(a=>a[0])))].sort((a,b)=>a-b),M=S.map(s=>new Map(pts(s)));return[['Year',...S.map(s=>nm(s)+(/proj/.test(s.kind)&&!s.name?(s.kind==='proj2'?' (optimistic projection)':' (projection)'):s.kind==='pts'&&S.some(q=>q!==s&&q.k===s.k&&!q.name)?' (surveys)':''))],...ys.map(y=>[y,...M.map(m=>m.has(y)?m.get(y).toLocaleString('en-US'):'')])]};
const K=['WB','BD','JV','CT'],CN={WB:'India (stands in for West Bengal)',BD:'Bangladesh',JV:'Indonesia (stands in for Java)',CT:'Thailand'};
const pick=(S,k)=>S.filter(s=>s.k===k);
const FIG={};
const L=(id,o)=>FIG[id]={d:c=>line(c,o),t:()=>tLine(o.s)};
//FIGS
const drawn=new Map();
function draw(f){const host=f.querySelector('.plot'),d=FIG[f.id.slice(2)];if(!d||!host.clientWidth)return;host.replaceChildren();d.d(host);drawn.set(f,host.clientWidth)}
const figs=[...document.querySelectorAll('figure[id^="f-"]')];
for(const f of figs){draw(f);const dt=f.querySelector('details');dt&&dt.addEventListener('toggle',()=>{const b=dt.querySelector('.tbl');if(!dt.open||b.firstChild)return;const T=FIG[f.id.slice(2)].t(),t=h(b,'table');T.forEach((r,i)=>{const tr=h(i?t:h(t,'thead'),'tr');r.forEach((c,j)=>{const z=h(tr,i&&j?'td':'th','',c);if(!i)z.scope='col';else if(!j)z.scope='row'})})})}
const chartResize=new ResizeObserver(es=>{for(const e of es){const f=e.target.closest('figure');if(Math.abs((drawn.get(f)||0)-e.target.clientWidth)>1)requestAnimationFrame(()=>draw(f))}});
figs.forEach(f=>chartResize.observe(f.querySelector('.plot')));
}

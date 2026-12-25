{const K=D.wk,TN=K.topics,I=K.issues,B='https://www.epw.in/journal/';
const mix=v=>v<=0?css('band'):`color-mix(in srgb,var(--acc) ${Math.round(22+78*Math.min(1,v))}%,var(--bg))`;
const fd=d=>{const[a,b,c]=d.split('-').map(Number);return c+' '+['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'][b-1]+' '+a};
const doy=d=>{const[a,b,c]=d.split('-').map(Number);return(Date.UTC(a,b-1,c)-Date.UTC(a,0,1))/864e5};
const sel=document.getElementById('wkTopic'),out=document.getElementById('wkOut');let pick=null;
const show=r=>{pick=r;out.replaceChildren();h(out,'b','',(r[5]?'About ':'')+fd(r[2]));const c=TN.map((t,i)=>[r[4][i],t]).filter(a=>a[0]).sort((a,b)=>b[0]-a[0]);
 h(out,'span','',`Issue ${r[1]}. ${r[3]} titles. `+(c.length?c.map(a=>a[1]+' '+a[0]).join(', ')+'. ':'None on our subjects. '));const a=h(out,'a','','Contents on epw.in');a.href=B+r[0]+'/'+r[1]};
FIG.wkwall={d:c=>{const t=+sel.value,W=c.clientWidth,l=W<520?40:46,ys=[...new Set(I.map(r=>r[0]))],y0=ys[0],n=ys[ys.length-1]-y0+1,rh=W<520?9:11,cw=(W-l)/53,H=n*rh+22;
 const vals=I.map(r=>r[3]?r[4][t]/r[3]:0),srt=vals.filter(v=>v>0).sort((a,b)=>a-b),top=srt[Math.floor(srt.length*.95)]||1;
 const s=el(c,'svg',{width:W,height:H,viewBox:`0 0 ${W} ${H}`,role:'img',tabindex:0,'aria-label':'Wall of issues for '+TN[t]+'. Arrow keys move between issues. The full list is below.'});
 for(let y=y0;y<y0+n;y++)if(y%10===0)el(s,'text',{x:l-6,y:(y-y0)*rh+rh+13,class:'ax','text-anchor':'end'},y);
 ['Jan','Apr','Jul','Oct'].forEach((m,i)=>el(s,'text',{x:l+i*13.2*cw,y:11,class:'ax'},m));
 const R=I.map((r,i)=>{const k=Math.min(52,Math.floor(doy(r[2])/7)),e=el(s,'rect',{x:(l+k*cw).toFixed(1),y:(r[0]-y0)*rh+16,width:Math.max(2,cw-1.2).toFixed(1),height:rh-1.5,class:'wkcell'});e.style.fill=mix(vals[i]/top);e.dataset.i=i;return e});
 const ring=el(s,'rect',{fill:'none','stroke-width':2,visibility:'hidden','pointer-events':'none'});ring.style.stroke=css('ink');
 const mark=i=>{const e=R[i];for(const a of['x','y','width','height'])ring.setAttribute(a,e.getAttribute(a));ring.setAttribute('visibility','visible');show(I[i])};
 let cur=pick?I.indexOf(pick):-1;if(cur>=0)mark(cur);
 s.addEventListener('pointermove',e=>{const i=e.target.dataset&&e.target.dataset.i;if(i==null)return hideTip();const r=I[i];showTip(e.clientX,e.clientY,fd(r[2]),[[mix(vals[i]/top),TN[t],r[4][t]+' of '+r[3]]])});s.addEventListener('pointerleave',hideTip);
 s.addEventListener('click',e=>{const i=e.target.dataset&&e.target.dataset.i;if(i!=null)mark(cur=+i)});
 s.addEventListener('keydown',e=>{const d={ArrowRight:1,ArrowLeft:-1,ArrowDown:47,ArrowUp:-47}[e.key];if(!d)return;e.preventDefault();cur=Math.max(0,Math.min(I.length-1,cur<0?0:cur+d));mark(cur)});
 const g=h(c,'div','leg');[['None',0],['Some',.25],['More',.6],['Most',1]].forEach(([a,v])=>{const q=h(g,'span');const i=h(q,'i');i.style.background=mix(v);i.style.borderRadius='2px';q.append(a)})},
 t:()=>[['Year','Issues','Titles',...TN],...[...new Set(I.map(r=>r[0]))].map(y=>{const q=I.filter(r=>r[0]===y);return[y,q.length,q.reduce((a,r)=>a+r[3],0),...TN.map((_,i)=>q.reduce((a,r)=>a+r[4][i],0))]})]};
const small=(c,list,hh)=>{const g=h(c,'div','grid');g.style.setProperty('--min','230px');const Q=list.map(()=>h(g,'div','cell'));for(const[n,o]of list.entries()){line(Q[n],{h:hh||150,lab:false,l:34,x:[1950,2025],xt:[1950,1975,2000,2025],...o})}};
const peak=v=>v.p.reduce((a,b)=>b[1]>a[1]?b:a);
FIG.wktopics={d:c=>small(c,D.wktopic.map((s,i)=>({title:TN[i],s:[{...s,k:'WB'},{k:'WB',kind:'pts',p:[peak(s)],name:'Peak'}],y:[0,Math.max(...s.p.map(a=>a[1]))*1.15],fmt:F.m1,tf:F.n1}))),
 t:()=>[['Year',...TN],...D.wktopic[0].p.map((a,i)=>[a[0],...D.wktopic.map(s=>s.p[i][1])])]};
FIG.wkplaces={d:c=>line(c,{s:D.wkplace,h:340,x:[1950,2025],y:[0,Math.ceil(Math.max(...D.wkplace.flatMap(s=>s.p.map(a=>a[1])))/10)*10],labw:110,tf:F.n1}),t:()=>tLine(D.wkplace)};
FIG.wkwords={d:c=>{const g=h(c,'div','wkw');for(const[d,w]of D.wkwords){const q=h(g,'div');h(q,'h4','',d);const m=Math.max(...w.map(a=>a[1]));for(const[x,n]of w){const e=h(q,'span','',x);e.style.fontSize=(12.5+6.5*Math.sqrt(n/m)).toFixed(1)+'px';e.title=n+' titles'}}},t:()=>[['Decade','Word','Titles'],...D.wkwords.flatMap(([d,w])=>w.map(a=>[d,...a]))]};
FIG.wkreal={d:c=>small(c,[].concat(D.wkreal.map(r=>({title:r.t+': titles',s:[{...r.a,k:'WB'}],y:[0,Math.max(...r.a.p.map(a=>a[1]))*1.15],fmt:F.m1,tf:F.n1})),D.wkreal.map(r=>({title:r.n,s:[{...r.b,k:'SL'}],y:r.y,fmt:F.n0,tf:F.n1}))),170),
 t:()=>[['Year',...D.wkreal.flatMap(r=>[r.t+', titles per 100',r.n])],...D.wkreal[0].a.p.map(a=>[a[0],...D.wkreal.flatMap(r=>{const f=s=>{const z=pts(s).find(q=>+q[0]===a[0]);return z?z[1]:''};return[f(r.a),f(r.b)]})])]};
sel.addEventListener('change',()=>{const f=document.querySelector('#f-wkwall .plot')||document.querySelector('#f-wkwall');const y=scrollY;f.replaceChildren();FIG.wkwall.d(f);scrollTo(0,y)});
const LI=document.getElementById('wkList');for(const y0 of [...new Set(I.map(r=>r[0]-r[0]%10))]){const q=I.filter(r=>r[0]-r[0]%10===y0),d=h(LI,'details'),ys=[...new Set(q.map(r=>r[0]))];h(d,'summary','',`${ys[0]} to ${ys[ys.length-1]}: ${q.length} issues`.replace('1949 to 1949','1949'));d.addEventListener('toggle',()=>{if(!d.open||d.querySelector('ol'))return;for(const y of ys){h(d,'h4','',y);const o=h(d,'ol');for(const r of q)if(r[0]===y){const li=h(o,'li'),a=h(li,'a','',fd(r[2]).replace(' '+y,''));a.href=B+y+'/'+r[1];li.append(` (${r[3]})`)}}})}
}

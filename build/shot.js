// headless Chrome over its debugging port, with its own temporary profile
const {spawn}=require('child_process'),fs=require('fs'),os=require('os'),path=require('path');
const out=process.argv[2],only=process.argv[3];const prof=fs.mkdtempSync(path.join(out,'prof-'));
const ch=spawn('/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',['--headless=new','--remote-debugging-port=0','--user-data-dir='+prof,'--no-first-run','--use-mock-keychain','--hide-scrollbars','about:blank'],{stdio:['ignore','ignore','pipe']});
const kill=setTimeout(()=>{console.log('timeout');ch.kill();process.exit(1)},55000);
ch.stderr.on('data',function f(d){const m=String(d).match(/ws:\/\/\S+/);if(m){ch.stderr.removeListener('data',f);main(m[0]).catch(e=>console.log('ERR',e)).finally(()=>{clearTimeout(kill);ch.kill();setTimeout(()=>process.exit(),200)})}});
async function main(u){const ws=new WebSocket(u);await new Promise(r=>ws.onopen=r);let id=0;const w8={},ev=[];ws.onmessage=m=>{const d=JSON.parse(m.data);if(d.id){(d.error?w8[d.id][1]:w8[d.id][0])(d.result||d.error);delete w8[d.id]}else ev.push(d)};
const send=(method,params={},sessionId)=>new Promise((a,b)=>{w8[++id]=[a,b];ws.send(JSON.stringify({id,method,params,sessionId}))});const nap=t=>new Promise(r=>setTimeout(r,t));
const CHECK=fs.readFileSync(__dirname+'/check.js','utf8');
await Promise.all([[1280,'light'],[390,'light'],[700,'dark'],[1280,'dark']].filter(a=>!only||only.split(',').includes(a[0]+a[1][0])).map(async([w,cs])=>{const {targetId}=await send('Target.createTarget',{url:'about:blank'});const {sessionId:S}=await send('Target.attachToTarget',{targetId,flatten:true});const q=(m,p)=>send(m,p,S);
await q('Page.enable');await q('Runtime.enable');await q('Emulation.setEmulatedMedia',{features:[{name:'prefers-color-scheme',value:cs}]});const size=h=>q('Emulation.setDeviceMetricsOverride',{width:w,height:h,deviceScaleFactor:1,mobile:w<500});await size(900);
await q('Page.navigate',{url:'file://'+encodeURI(process.cwd()+'/index.html')});await nap(1500);
const ev1=async e=>{const r=await q('Runtime.evaluate',{expression:e,awaitPromise:true,returnByValue:true});return r.exceptionDetails?r.exceptionDetails:r.result.value};
console.log(w,cs,JSON.stringify(await ev1(CHECK)),ev.filter(e=>e.sessionId===S&&e.method==='Runtime.exceptionThrown').map(e=>e.params.exceptionDetails.exception.description));
console.log(w,'act',JSON.stringify(await ev1(fs.readFileSync(__dirname+'/act.js','utf8'))));const H=await ev1('document.documentElement.scrollHeight');console.log(w,'height',H);const st=2300;const lim=(w===1280&&cs==='light')||w===390?99:3;
for(let y=0,i=0;y<H&&i<lim;y+=st,i++){const r=await q('Page.captureScreenshot',{format:'png',captureBeyondViewport:true,clip:{x:0,y,width:w,height:Math.min(st,H-y),scale:1}});fs.writeFileSync(`${out}/${w}-${cs}-${String(i).padStart(2,'0')}.png`,Buffer.from(r.data,'base64'))}}))}

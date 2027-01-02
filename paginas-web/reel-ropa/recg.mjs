import {spawn} from 'child_process';import fs from 'fs';
const [,,url,dir,k,n,only]=process.argv,K=+k,N=+n,F=30,TOT=Math.round(20.5*F);
const p=spawn('C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe',['--headless=new','--use-angle=d3d11','--ignore-gpu-blocklist','--no-first-run','--hide-scrollbars','--allow-file-access-from-files','--remote-debugging-port='+(9400+K),'--user-data-dir='+dir+'/p'+K,'about:blank'],{stdio:'ignore'});
const z=ms=>new Promise(r=>setTimeout(r,ms));let t;for(let i=0;i<40&&!t;i++){await z(300);try{t=(await(await fetch(`http://127.0.0.1:${9400+K}/json`)).json()).find(x=>x.type=='page')}catch{}}
const ws=new WebSocket(t.webSocketDebuggerUrl);await new Promise(r=>ws.onopen=r);let id=0;const w={};ws.onmessage=m=>{const d=JSON.parse(m.data);if(d.id)w[d.id](d.result||d)};
const c=(method,params={})=>new Promise(r=>{w[++id]=r;ws.send(JSON.stringify({id,method,params}))});
try{await c('Page.enable');await c('Emulation.setDeviceMetricsOverride',{width:1080,height:1920,deviceScaleFactor:1,mobile:false});await c('Page.navigate',{url});await z(4000);await c('Runtime.evaluate',{expression:'document.fonts.ready.then(()=>1)',awaitPromise:true});
if(K==0){const e=await c('Runtime.evaluate',{expression:'JSON.stringify(EV)'});fs.writeFileSync(dir+'/ev.json',e.result.value)}
const L=only?only.split(',').map(x=>Math.round(x*F)):[...Array(TOT).keys()].slice(Math.floor(TOT*K/N),Math.floor(TOT*(K+1)/N));
for(const i of L){await c('Runtime.evaluate',{expression:`seek(${i/F});new Promise(r=>requestAnimationFrame(()=>r(1)))`,awaitPromise:true});const r=await c('Page.captureScreenshot',{format:'jpeg',quality:92});fs.writeFileSync(`${dir}/rf/${String(i).padStart(4,'0')}.jpg`,Buffer.from(r.data,'base64'))}
}finally{ws.close();p.kill()}

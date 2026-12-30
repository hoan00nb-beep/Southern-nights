import asyncio
from playwright.async_api import async_playwright
JS=r"""async()=>{window.HOLD=1;TST=1;const O=[],log=x=>{O.push(x);console.log(x)};const adv=async s=>{for(let i=0;i<s/.05;i++){step(.05);for(let k=0;k<4;k++)await null}};
const base={money:100,cv:1,met:1,hc:1,pen:1,br:1,cu:1,slept:1,btn:1,rul:1,osq:1,rz:1,ros:1,od:1,doc:1,cutr:1,cel:1,door:4,clue:{},q:{},el:1,cat:1};
const U=()=>UT,D=()=>Math.hypot(UT.x-pl.x,UT.z-pl.z);
/* walk the lanes like a person: from node to node, never through him */
const node=()=>morNear(pl.x,pl.z);
const adj=([i,j])=>{const E=[[i,j-1],[i,j+1]];if(XR.includes(j))E.push([i-1,j],[i+1,j]);return E.filter(([u,v])=>u>=0&&v>=0&&u<3&&v<LZ.length)};
const route=(a,b,bad)=>{const k=n=>n[0]*10+n[1],P=new Map([[k(a),null]]),Q=[a];for(let h=0;h<Q.length;h++){const n=Q[h];if(k(n)===k(b)){const r=[];let c=n;while(c){r.unshift(c);c=P.get(k(c))}return r}for(const m of adj(n))if(!P.has(k(m))&&!bad(m,n)){P.set(k(m),n);Q.push(m)}}return null};
const go1=async(x,z)=>{let g=0;while(Math.hypot(x-pl.x,z-pl.z)>.12&&g++<200&&mode==='play'){const a=atan2(x-pl.x,z-pl.z);pl.yaw=a;K.KeyW=1;await adv(.05);K.KeyW=0}};
const seg=(p,a,b)=>{const dx=b[0]-a[0],dz=b[1]-a[1],t=clamp(((p[0]-a[0])*dx+(p[1]-a[1])*dz)/(dx*dx+dz*dz||1));return Math.hypot(a[0]+dx*t-p[0],a[1]+dz*t-p[1])};
const walk=async(b)=>{const bad=(m,n)=>seg([UT.x,UT.z],[LX[n[0]],LZ[n[1]]],[LX[m[0]],LZ[m[1]]])<1.3;const r=route(node(),b,bad);if(!r)return 0;for(const n of r)await go1(LX[n[0]],LZ[n[1]]);return mode==='play'};
const strike1=async()=>{if(D()<KILL)return 0;findUse();if(!near||!/Strike/.test(near.l()))return 0;near.f();await adv(.2);return 1};
const burn=async()=>{while((MO.lit>0||MO.mv)&&mode==='play')await adv(.1)};
const run1=async lure=>{run2={...base};resume();void go('mor',0,5.35,PI);await adv(2.2);let used=0;
 /* lure him */for(let i=0;i<lure&&mode==='play';i++){if(D()<KILL+.1)break;if(!await strike1())break;await burn()}
 const lured=[UT.x.toFixed(1),UT.z.toFixed(1),D().toFixed(1)].join();
 /* get to the shelves and read */const seen=new Set();let tries=0;while(!MO.got&&mode==='play'&&tries++<40){let best=null;for(let i=0;i<8;i++){if(seen.has(i))continue;const q=JSP[i],n=[q[0]<-2.2?0:q[0]>2.2?2:1,0];const e=Math.hypot(q[0]-UT.x,q[2]-UT.z);const c=Math.hypot(q[0]-pl.x,q[2]-pl.z)-(e>3.5?3:0);if(!best||c<best[0])best=[c,i,n]}if(!best)break;const i=best[1],q=JSP[i];if(!await walk(best[2])){if(mode!=='play')break;if(D()<KILL){const far=[[0,0],[2,0],[0,3],[2,3],[1,3]].sort((a,b)=>Math.hypot(LX[b[0]]-UT.x,LZ[b[1]]-UT.z)-Math.hypot(LX[a[0]]-UT.x,LZ[a[1]]-UT.z));if(!await walk(far[0]))break}else if(!await strike1())break;else await burn();continue}
  const sx=q[0]+(q[3]>0?1.0:q[3]<0?-1.0:0),sz=q[2]+(q[3]?0:1.05);await go1(sx,sz);pl.yaw=atan2(q[0]-pl.x,q[2]-pl.z);if(MO.lit<1.3){if(MO.lit>0)await burn();if(D()<KILL){seen.size;const o=node();const far=[[0,0],[2,0],[0,3],[2,3]].sort((a,b)=>Math.hypot(LX[b[0]]-UT.x,LZ[b[1]]-UT.z)-Math.hypot(LX[a[0]]-UT.x,LZ[a[1]]-UT.z));if(!await walk(far[0]))break;continue}if(!await strike1())break}
  await adv(.1);findUse();if(near&&/Read/.test(near.l())){near.f();seen.add(i);await adv(1.2);let g=0;while(dl&&g++<60){if(dl&&!dl.done)dlgFull();else dlgEnd(0);await adv(.2)}await adv(.3)}else seen.add(i)}
 const got=MO.got,l1=MO.left,d1=D().toFixed(1);
 let g=0;while(got&&mode==='play'&&g++<10){if(await walk([1,6])){await go1(0,5.6);pl.yaw=0;findUse();if(near&&/Climb/.test(near.l())){near.f();await adv(2);break}}else{if(D()<KILL)break;if(!await strike1())break;await burn()}}
 return [lure,'lured',lured,'got',got,'left',l1,'d',d1,'|',scn,mode,S.el,MO.left,$('#cap').textContent.slice(0,40)].join(' ')};
for(const L of[0,2,4,5,6])for(let k=0;k<2;k++)log(await run1(L));
/* strike on the heartbeat */run2={...base};resume();void go('mor',0,5.35,PI);await adv(2.2);UT.x=0;UT.z=3.6;MO.a=[1,5];await adv(1);log('beat '+(MO.pul>0)+' '+$('#cap').textContent);strike();await adv(9);log(mode+' '+$('#over p').textContent+' '+scn);await goBack();await adv(3);log(['back',scn,mode,pl.z.toFixed(1),UT.z,MO.left].join());
/* run out */MO.left=1;strike();for(let i=0;i<30&&mode==='play';i++)await adv(1);log(['ran out',mode,MO.hunt.toFixed?.(1),D().toFixed(1)].join());await adv(8);log(mode+' '+$('#over p').textContent);
return O.join('\n')}"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=await (await b.new_context(viewport={'width':500,'height':300})).new_page();g.on('console',lambda m:print(m.text[:300],flush=True) if 'WebGL' not in m.text else None);g.on('pageerror',lambda e:print('ERR',str(e)[:700]))
    await g.goto('file:///home/claude/game/index.html',wait_until='domcontentloaded');await g.wait_for_timeout(1500);await g.evaluate(JS);await b.close()
asyncio.run(main())

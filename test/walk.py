import asyncio,base64
from playwright.async_api import async_playwright
JS="""async()=>{window.HOLD=1;TST=1;window.adv=async s=>{for(let i=0;i<s/.05;i++){step(.05);await null;await null;await null}};
const c=document.createElement('canvas');c.width=1600;c.height=1000;const x=c.getContext('2d');let n=0;
run2={money:100,cv:1,met:1,hc:1,pen:1,br:1,cu:1,slept:1,btn:1,rul:1,osq:1,rz:1,ros:1,od:1,doc:1,cutr:1,cel:1,door:4,clue:{},q:{},tl:2,cab:1,board:1};resume();void go('bsh',0,3,PI);await adv(2.2);
const p=osc;const o=[];p.hide=0;p.aR=p.aL=null;p.pose='stand';p.J=null;p.lean=0;p.walk=1;p.yaw=PI/2;p.x=-1.2;p.z=.6;p.ph=0;p.ill=0;for(let i=0;i<20;i++){p.walk=1;animate(p,.05)}
const L=()=>{const r=[];for(const s of[-1,1]){const q=p.ph+(s>0?PI:0);if(typeof stepAt==='function'){const f=stepAt(q,p.J.w);r.push(((p.x+f[0]*p.h)).toFixed(3)+'/'+f[1].toFixed(3))}}return r.join(' ')};
for(let i=0;i<20;i++){const v=1.1,dt=.05;p.x+=v*dt;const g=gait(p,v,dt);animate(p,dt);o.push(L()+(g?' *':''));if(i<16){Object.assign(cam,{x:p.x,y:.85,z:3.0,yaw:PI,pitch:-.05,roll:0,fov:42});mode='cut';render();x.drawImage(cv,cv.width*.32,0,cv.width*.36,cv.height,(n%8)*200,(n/8|0)*290,200,285);n++}}
return c.toDataURL('image/jpeg',.92)+'|'+o.join('\\n')}"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=await (await b.new_context(viewport={'width':1000,'height':564})).new_page();g.on('pageerror',lambda e:print('ERR',str(e)[:500]))
    await g.goto('file:///home/claude/game/index.html',wait_until='domcontentloaded');await g.wait_for_timeout(1500)
    i,o=(await g.evaluate(JS)).split('|');print(o);open('M.jpg','wb').write(base64.b64decode(i.split(',')[1]));await b.close()
asyncio.run(main())

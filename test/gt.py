import asyncio,base64
from playwright.async_api import async_playwright
JS="""async()=>{window.HOLD=1;TST=1;const o=[];const ad=async s=>{for(let i=0;i<s/.05;i++){step(.05);await null;await null;await null}};
const D={...DONE,doc:1,cutr:1,cel:1,door:4};
const V=[null,{},{...D,el:2,cat:1},{...D,debt:1,rump:2}];
for(const v of V){run2=v?{money:100,cv:1,clue:{},q:{},dq:{},...v}:null;if(v)resume();else start();$('#title').hidden=true;await ad(1.2);if(o.length<1)console.log('CH1 '+JSON.stringify([pl.x,pl.z,pl.yaw]));
for(const[z,y]of[[1,0],[11,0],[13.9,0]]){mode='cut';Object.assign(cam,{x:0,y:1.62,z,yaw:y,pitch:0,roll:0,fov:62,sx:0,sy:0});const L=rider.hide;render();render();o.push(cv.toDataURL('image/jpeg',.9))}
run++;tw.length=0}
return o}"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=await (await b.new_context(viewport={'width':640,'height':400})).new_page();g.on('console',lambda m:print(m.text[:200]) if 'CH1' in m.text else None);g.on('pageerror',lambda e:print('ERR',str(e)[:500]))
    await g.goto('file:///home/claude/game/index.html',wait_until='domcontentloaded');await g.wait_for_timeout(1000);r=await g.evaluate(JS);await b.close()
    import cv2,numpy as np
    I=[cv2.imdecode(np.frombuffer(base64.b64decode(q.split(',')[1]),np.uint8),1) for q in r];cv2.imwrite('Zg.jpg',np.vstack([np.hstack(I[i:i+3]) for i in range(0,len(I),3)]))
asyncio.run(main())

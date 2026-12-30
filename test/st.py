import asyncio,base64
from playwright.async_api import async_playwright
JS="""async()=>{window.HOLD=1;const o=[];const sh=()=>{dark=1.4;render();render();dark=1;o.push(cv.toDataURL('image/jpeg',.88))};TI=0;TT=-1;S._t=1;for(let i=0;i<30;i++){step(.05);await null}sh();for(let i=0;i<140;i++){step(.05);await null}sh();
start();el('#title',0);const ad=async s=>{for(let i=0;i<s/.05;i++){step(.05);await null;await null;await null}};await ad(2);pl.z=6;pl.yaw=0;await ad(.4);for(const t of[.8,1.2,2,2.5]){await ad(t);sh()}await ad(4);sh();await ad(5);sh();o.push(o[0]);o.pop();return[o,JSON.stringify([rider.x,rider.z,mode,S.seen])]}"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=await (await b.new_context(viewport={'width':640,'height':400})).new_page();g.on('pageerror',lambda e:print('ERR',str(e)[:500]))
    await g.goto('file:///home/claude/game/index.html',wait_until='domcontentloaded');await g.wait_for_timeout(1000);r=await g.evaluate(JS);print('POS',r[1]);await b.close()
    import cv2,numpy as np
    I=[cv2.imdecode(np.frombuffer(base64.b64decode(q.split(',')[1]),np.uint8),1) for q in r[0]];cv2.imwrite('Zs.jpg',np.vstack([np.hstack(I[i:i+4]) for i in range(0,8,4)]))
asyncio.run(main())

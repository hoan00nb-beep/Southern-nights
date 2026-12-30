import asyncio,sys,base64
from playwright.async_api import async_playwright
JS="""async()=>{window.HOLD=1;TST=1;const o=[],T0=[];let t=0,nx=0;const ad=async(s,rec,dt)=>{for(let i=0;i<s/.05;i++){step(.05);render();await null;await null;await null;t+=.05;if(dl&&t>(ad.d||0)){dlgFull();if(!ad.w){ad.w=t+1.4}else if(t>ad.w){dlgEnd(ad.a||0);ad.w=0}}if(rec&&t>=nx){nx=t+dt;dark=1.5;render();dark=1;o.push(cv.toDataURL('image/jpeg',.88))}}};
run2={money:100,cv:1,met:1,hc:1,pen:1,br:1,cu:1,slept:1,btn:1,rul:1,osq:1,rz:1,ros:1,od:1,doc:1,cutr:1,cel:1,door:4,clue:{},q:{},tl:0};resume();void go('sal',0,1,PI);await ad(3);
Object.assign(pl,{x:-4.6,z:-2.9,yaw:PI});Object.assign(cam,{x:-4.6,z:-2.9});await ad(1.5);t=nx=0;void chat(MP[4]);await ad(4,1,1.3);mode==='cut'&&await ad(8);
S.cab=1;S.hz=1;S.hp=1;S.debt=0;if(mode!=='play')await ad(6);t=nx=0;Object.assign(pl,{x:-1,z:1,yaw:PI});await ad(26,1,2.2);return o}"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=await (await b.new_context(viewport={'width':640,'height':420})).new_page();g.on('pageerror',lambda e:print('ERR',str(e)[:500]))
    await g.goto('file:///home/claude/game/index.html',wait_until='domcontentloaded');await g.wait_for_timeout(1200)
    r=await g.evaluate(JS);await b.close()
    import cv2,numpy as np
    I=[cv2.imdecode(np.frombuffer(base64.b64decode(q.split(',')[1]),np.uint8),1) for q in r]
    while len(I)%4:I.append(I[0]*0)
    cv2.imwrite('Zn.jpg',np.vstack([np.hstack(I[i:i+4]) for i in range(0,len(I),4)]))
asyncio.run(main())

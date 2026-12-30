import asyncio
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=await (await b.new_context(viewport={'width':600,'height':400})).new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)[:300]))
    await g.goto('file:///home/claude/game/index.html',wait_until='domcontentloaded');await g.wait_for_timeout(1200)
    print(await g.evaluate("""async()=>{TST=1;const w=ms=>new Promise(r=>setTimeout(r,ms));run2={money:100,cv:1,met:1,hc:1,pen:1,br:1,cu:1,slept:1,btn:1,rul:1,osq:1,rz:1,ros:1,od:1,doc:1,cutr:1,cel:1,door:4,key:1,tr:3,sct:1,el:1,cat:1,clue:{},q:{}};resume();void go('cab',0,1.5,PI);await w(1900);const o=[mode,cam.y.toFixed(2)];
    const kd=(c,t)=>dispatchEvent(new KeyboardEvent(t,{code:c,key:c,bubbles:true}));kd('ShiftLeft','keydown');await w(700);o.push('down',cam.y.toFixed(2),K.ShiftLeft);const z0=pl.z;kd('KeyW','keydown');await w(1000);kd('KeyW','keyup');o.push('crouchwalk',(z0-pl.z).toFixed(2));kd('ShiftLeft','keyup');await w(700);o.push('up',cam.y.toFixed(2));const z1=pl.z;kd('KeyW','keydown');await w(1000);kd('KeyW','keyup');o.push('walk',(z1-pl.z).toFixed(2));
    kd('ShiftRight','keydown');await w(600);o.push('rshift',cam.y.toFixed(2));kd('ShiftRight','keyup');await w(600);
    kd('KeyJ','keydown');kd('KeyJ','keyup');await w(400);o.push('jour open',!document.querySelector('#jour').hidden);kd('KeyJ','keydown');kd('KeyJ','keyup');await w(400);o.push('jour shut',document.querySelector('#jour').hidden,mode);
    o.push(JSON.stringify(PM),document.querySelector('#how').textContent);return o.join(' | ')}"""));print('errors',E);await b.close()
asyncio.run(main())

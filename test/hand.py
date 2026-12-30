import asyncio
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=await (await b.new_context(viewport={'width':300,'height':200})).new_page();g.on('pageerror',lambda e:print('ERR',str(e)[:700]))
    await g.goto('file:///home/claude/game/index.html',wait_until='domcontentloaded');await g.wait_for_timeout(1000)
    print(await g.evaluate("""async()=>{window.HOLD=1;TST=1;run2={money:100,cv:1,cutr:1,cel:1,met:1,hc:1,slept:1,ros:1,od:1,doc:1,door:4,clue:{},q:{}};resume();void go('cel',0,-8.6,PI);for(let i=0;i<60;i++){step(.05);for(let k=0;k<5;k++)await null}
    const p=kell;Object.assign(p,{lean:.27,hp:0,stare:1,look:null,J:null,ges:0});const o=[];for(let a=.1;a<1.4;a+=.16)for(let e=.2;e<2.2;e+=.2)for(const s of[.1]){p.aR=[a,e,s,0,0,0,1];Object.assign(cam,{x:0,y:1.36,z:-8.95,yaw:PI,pitch:-.1});for(let q=0;q<9;q++){step(.05);await null;Object.assign(p,{lean:.27,hp:0});p.aR=[a,e,s,0,0,0,1]}render();const h=p.hand;const d=hypot(h[0]+.27,h[1]-.965,h[2]+10.12);o.push([+d.toFixed(3),+a.toFixed(2),+e.toFixed(2),s,h.map(v=>+v.toFixed(2)).join()])}o.sort((x,y)=>x[0]-y[0]);return JSON.stringify(o.slice(0,6))+' shoulder y '+p.y}"""));await b.close()
asyncio.run(main())

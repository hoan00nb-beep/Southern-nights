import asyncio
from playwright.async_api import async_playwright
JS="""async()=>{window.HOLD=1;const O=[];const adv=async s=>{for(let i=0;i<s/.05;i++){step(.05);for(let k=0;k<4;k++)await null}};
/* leave the title from every stop */
for(let i=0;i<TOUR.length;i++){TI=i;TT=-1;mode='title';scn='town';S=fresh();S._t=1;await adv(4);start();await adv(1.5);const a=[scn,mode,S.ch2,S.cat,rider.hide,rider.pose,+rider.z.toFixed(1),+cam.z.toFixed(1),dark,+$('#fade').style.opacity<.3,PE.cor.x,MP.every(m=>m.home?1:1)].join();if(i===0)O.push(a);else if(a!==O[0])O.push('DIFF '+i+' '+a);toTitle();await adv(1)}
TST=1;const base={money:100,cv:1,met:1,hc:1,pen:1,br:1,cu:1,slept:1,btn:1,rul:1,osq:1,rz:1,od:0,doc:0,cutr:1,cel:1,door:4,key:1,tr:3,board:1,clue:{},q:{}};
const at=async(n,o,x,z,yaw)=>{run2={...base,...o};resume();void go('town',x,z,yaw);await adv(2.5);pl.x=x;pl.z=z;pl.yaw=yaw;await adv(.2);O.push(n+': '+($('#act').hidden?'-':$('#act').textContent)+' '+yardOpen())};
await at('pennies only, in the gate',{},13.4,14.8,PI/2);await at('outside gate',{},12.6,14.8,PI/2);await at('inside looking back',{},14.6,14.9,-PI/2);await at('stakeout only',{ros:1,sct:1},13.4,14.8,PI/2);await at('both',{sct:1},13.4,14.8,PI/2);
near.f();await adv(3);O.push($('#dlg')?.textContent.slice(0,200)+' | '+$('#btns').textContent+' | '+dl);
await at('after stakeout, both done for nobody',{sct:1,tl:1},13.0,14.8,PI/2);await at('nobody finished',{sct:3,tl:2,cab:1,sv:2},13.4,14.8,PI/2);await at('conf',{sct:3,tl:2,cab:1,conf:1},13.4,14.8,PI/2);await at('all done',{sct:3,tl:2,ros:1},13.4,14.8,PI/2);
return O.join('\\n')}"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=await (await b.new_context(viewport={'width':900,'height':500})).new_page();g.on('pageerror',lambda e:print('ERR',str(e)[:500]))
    await g.goto('file:///home/claude/game/index.html',wait_until='domcontentloaded');await g.wait_for_timeout(1500);print(await g.evaluate(JS));await b.close()
asyncio.run(main())

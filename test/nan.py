import asyncio,sys
from playwright.async_api import async_playwright
JS="""async()=>{window.HOLD=1;TST=1;const out=[];const ad=async s=>{for(let i=0;i<s/.05;i++){step(.05);for(let k=0;k<5;k++)await null;if(dl&&(ad.h=(ad.h||0)+.05)>.8){ad.h=0;dlgFull();dlgEnd(0)}}};
run2={money:100,cv:1,met:1,hc:1,pen:1,br:1,cu:1,slept:1,btn:1,rul:1,osq:1,rz:1,ros:1,od:1,doc:1,cutr:1,cel:1,door:4,clue:{},q:{},sv:0,rump:0,ev:6,tl:2,tr:2,sct:3,badge:1};resume();await ad(1);void go('cel',0,1,PI);await ad(2);void slyEnd();let bad=0;
for(let i=0;i<1100&&!bad;i++){await ad(.05);const D=MP[3],J=D.J;const v=x=>x.map(q=>+q.toFixed(3));if(S.sg===2&&J){const s='t'+(i*.05).toFixed(2)+' lean '+D.lean+' hp '+D.hp+' hr '+D.hr+' hy '+D.hy+' R '+v(J.R)+' aR '+(D.aR&&v(D.aR))+' sh '+J.sh+' nd '+J.nd+' lean '+J.lean;out.push(s);if(/NaN|Infinity/.test(s+JSON.stringify(Object.values(J).filter(x=>typeof x==='number'))||[...J.R,...J.L].some(x=>!isFinite(x))||Math.abs(J.R[0])>50)){bad=1;out.push(JSON.stringify(J,(k,v)=>typeof v==='number'&&!isFinite(v)?'BAD':v))}}}return out.slice(-6).join('\\n')}"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=await (await b.new_context(viewport={'width':912,'height':600})).new_page();g.on('pageerror',lambda e:print('ERR',str(e)[:500]))
    await g.goto('file:///home/claude/game/index.html',wait_until='domcontentloaded');await g.wait_for_timeout(1200)
    print(await g.evaluate(JS));await b.close()
asyncio.run(main())

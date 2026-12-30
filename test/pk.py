import asyncio
from playwright.async_api import async_playwright
JS="""async()=>{window.HOLD=1;TST=1;const out=[];let T=0;const ad=async s=>{for(let i=0;i<s/.05;i++){step(.05);T+=.05;for(let k=0;k<5;k++)await null;if(dl){out.push(dl.text);dlgFull();dlgEnd(0)}const c=$('#cap').textContent;if(c&&c!==window._c){window._c=c;out.push(T.toFixed(0)+' cap: '+c)}}};
run2={money:100,cv:1,met:1,hc:1,slept:1,btn:1,rul:1,osq:1,rz:1,ros:1,od:1,doc:1,cutr:1,cel:1,door:4,el:3,clue:{},q:{}};resume();await ad(2);void go('town',-20,8.5,PI/2);await ad(3);T=0;out.push('peek');void peek();let i=0;await ad(3);while(mode!=='play'&&i++<200)await ad(1);out.push(T.toFixed(0)+' back in play');await ad(45);openJour();out.push($('#jin').innerText.match(/[^\\n]*cellar[^\\n]*/)?.[0]);return out.join('\\n')}"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=await b.new_page();g.on('pageerror',lambda e:print('ERR',str(e)[:500]))
    await g.goto('file:///home/claude/game/index.html',wait_until='domcontentloaded');await g.wait_for_timeout(700);print(await g.evaluate(JS));await b.close()
asyncio.run(main())

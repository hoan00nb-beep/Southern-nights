import asyncio
from playwright.async_api import async_playwright
JS="""async()=>{window.HOLD=1;TST=1;const out=[];let lc='';const ad=async s=>{for(let i=0;i<s/.05;i++){step(.05);await null;await null;await null;if(dl){out.push('SAY '+dl.text);dlgFull();dlgEnd(0)}const c=$('#cap').textContent;if(c&&c!==lc){lc=c;out.push(c)}}};
run2={money:100,cv:1,met:1,hc:1,pen:1,br:1,clue:{},q:{}};resume();await ad(1);void go('my',4.4,-1.3,PI/2);await ad(3);void curtain();await ad(5);void go('sal',0,1,PI);await ad(3);Object.assign(pl,{x:LM.x+.9,z:LM.z-.9});await ad(24);out.push('nameK '+S.nameK);return out.join('\\n')}"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=await b.new_page();g.on('pageerror',lambda e:print('ERR',str(e)[:900]))
    await g.goto('file:///home/claude/game/index.html',wait_until='domcontentloaded');await g.wait_for_timeout(900);print(await g.evaluate(JS));await b.close()
asyncio.run(main())

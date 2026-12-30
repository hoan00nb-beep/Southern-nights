import asyncio
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    for n,w,h in[('p',390,760),('l',844,390),('d',1280,720)]:
      g=await (await b.new_context(viewport={'width':w,'height':h},has_touch=n!='d')).new_page()
      g.on('pageerror',lambda e:print('ERR',str(e)[:500]))
      await g.goto('file:///home/claude/game/index.html',wait_until='domcontentloaded'); await g.wait_for_timeout(400)
      await g.evaluate("""async()=>{window.HOLD=1;TST=1;window.adv=async s=>{for(let i=0;i<s/.05;i++){step(.05);await null;await null;await null}};run2={money:100,cv:1,met:1,hc:1,pen:1,br:1,cu:1,slept:1,btn:1,rul:1,osq:1,rz:1,ros:1,od:1,doc:1,cutr:1,cel:1,door:4,key:1,tr:3,sct:1,clue:{},q:{},cab:1,sct:2,tl:2};resume();void go('sal',0,4.6,PI);await adv(4);S.cab=0;S.said={count:2,dig:1,tul:3};S.jt=null;await adv(1);S.cab=1;await adv(1.6);render()}""")
      await g.wait_for_timeout(400); await g.screenshot(path=f'jr{n}0.png')
      await g.keyboard.press('j') if n=='d' else await g.click('#jbtn')
      await g.wait_for_timeout(300); await g.screenshot(path=f'jr{n}1.png'); await g.evaluate("$('#jin').scrollTop=430"); await g.screenshot(path=f'jr{n}0.png'); print(n,await g.evaluate("[mode,$('#jour').hidden]"))
      await g.keyboard.press('j') if n=='d' else await g.click('#jback'); print(await g.evaluate("[mode,$('#jour').hidden]"))
    await b.close()
asyncio.run(main())

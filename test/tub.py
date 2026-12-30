import asyncio
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    for n,(w,h) in enumerate([(1000,564),(390,780)]):
      g=await (await b.new_context(viewport={'width':w,'height':h})).new_page();g.on('pageerror',lambda e:print('ERR',str(e)[:600]))
      await g.goto('file:///home/claude/game/index.html',wait_until='domcontentloaded');await g.wait_for_timeout(900)
      await g.evaluate("""async()=>{window.HOLD=1;TST=1;window.ad=async s=>{for(let i=0;i<s/.05;i++){step(.05);for(let k=0;k<5;k++)await null}};window.pic=async()=>{render();render();const u=cv.toDataURL();let im=document.getElementById('_i');if(!im){im=new Image();im.id='_i';im.style.cssText='position:absolute;inset:0;width:100%;height:100%;pointer-events:none;z-index:9';cv.after(im)}im.src=u;await im.decode()};
      run2={money:100,cv:1,met:1,hc:1,pen:1,br:1,cu:1,clue:{},q:{}};resume();await ad(1);void go('my',4.4,-1.3,PI/2);await ad(3);S.cur=1}""")
      for k,(x,z,yaw,pitch) in enumerate([(4.4,-1.3,1.57,-.75),(4.55,-1.0,2.3,-.75),(3.5,-1.4,1.57,-.45),(4.6,-2.0,2.6,-.62)]):
        await g.evaluate(f"(async()=>{{S.cu=1;S.cur=1;Object.assign(pl,{{x:{x},z:{z},yaw:{yaw},pitch:{pitch}}});cap('');await ad(.1);await pic()}})()");await g.screenshot(path=f'tub_{n}{k}.png')
      # the night
      print(await g.evaluate("""async()=>{S.nt=0;Object.assign(pl,{x:-1.2,z:-.5});void sleep();window.P=[];let i=0;while(!(S.tub&&S.tub.f>=.99)&&i++<900){if(dl){dlgFull();dlgEnd(0)}await ad(.05)}$('#fade').style.opacity=0;await ad(.3);await pic();return i}"""));await g.screenshot(path=f'tub_{n}4.png');await g.close()
    await b.close()
asyncio.run(main())

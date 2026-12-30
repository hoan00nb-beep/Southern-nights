import asyncio
from playwright.async_api import async_playwright
AD="const ad=async s=>{for(let i=0;i<s/.05;i++){step(.05);for(let k=0;k<4;k++)await null}};"
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    for nm,w,h in(('p',390,800),('l',844,390),('d',1280,760)):
      g=await (await b.new_context(viewport={'width':w,'height':h},has_touch=nm!='d',is_mobile=nm!='d')).new_page();g.on('pageerror',lambda e:print('ERR',str(e)[:500]))
      await g.goto('file:///home/claude/game/index.html',wait_until='domcontentloaded');await g.wait_for_timeout(1500)
      await g.evaluate("()=>{window.HOLD=1}");await g.screenshot(path=f'A{nm}0.png')
      await g.evaluate("async()=>{window.HOLD=1;"+AD+"start();el('#title',0);await ad(2);render()}");await g.wait_for_timeout(500);await g.screenshot(path=f'A{nm}1.png')
      await g.evaluate("async()=>{"+AD+"await ad(5.6);render()}");await g.wait_for_timeout(500);await g.screenshot(path=f'A{nm}2.png')
      print(await g.evaluate("async()=>{"+AD+"S.money=120;S.rich=1;await ad(.6);render();return JSON.stringify([got,mode,achQ.length,$('#ach').className])}"));await g.wait_for_timeout(700);await g.screenshot(path=f'A{nm}3.png')
      print(await g.evaluate("async()=>{"+AD+"await ad(6);const c=$('#ach').className;S.cat=1;S.hc=1;S.met=1;S.pk=1;S.jn=1;S.cutr=1;await ad(1);for(const k of['ros','sv','quit'])got[k]=1;openMenu();$('#mach').click();return JSON.stringify([c,got,achQ.length])}"));await g.wait_for_timeout(300);await g.screenshot(path=f'A{nm}4.png')
      print(await g.evaluate("async()=>{$('#aback').click();const a=[$('#pause').hidden,$('#achs').hidden];$('#mback').click();"+AD+"run2={money:100,cv:1,met:1,hc:1};TST=1;resume();await ad(2);const n=Object.keys(gotT).length;S.badge=1;await ad(1);return JSON.stringify([a,mode,n,gotT,localStorage.snAch])}"))
      await g.close()
    await b.close()
asyncio.run(main())

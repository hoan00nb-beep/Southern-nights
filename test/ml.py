import asyncio
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    for head in (0,1):
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',headless=True,args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']+(['--headless=new'] if head else []))
        g=await (await b.new_context(viewport={'width':1000,'height':640})).new_page();g.on('pageerror',lambda e:print('ERR',str(e)[:500]))
        await g.goto('file:///home/claude/game/index.html',wait_until='domcontentloaded');await g.wait_for_timeout(1500)
        await g.evaluate("""async()=>{TST=1;run2={money:100,cv:1,met:1,hc:1,clue:{},q:{},door:4};resume()}""");await g.wait_for_timeout(1500)
        st=lambda:g.evaluate("({mode,yaw:+pl.yaw.toFixed(3),pitch:+pl.pitch.toFixed(3),lock:document.pointerLockElement===cv,on:ML.on,no:ML.no,scn,dl:!!dl,pause:!$('#pause').hidden})")
        print('start',await st())
        # hover look, no click
        await g.mouse.move(500,320);await g.mouse.move(560,320,steps=6);await g.wait_for_timeout(200);print('hover +60px',await st())
        # drag still works
        await g.mouse.down();await g.wait_for_timeout(300);print('after click',await st())
        await g.mouse.move(620,330,steps=6);await g.wait_for_timeout(200);print('move while held',await st())
        await g.mouse.up();await g.mouse.move(680,330,steps=6);await g.wait_for_timeout(200);print('move after release',await st())
        # journal releases, closing takes it back
        await g.keyboard.press('j');await g.wait_for_timeout(900);print('journal open',await st())
        await g.keyboard.press('j');await g.wait_for_timeout(1200);print('journal shut',await st())
        await g.keyboard.press('Escape');await g.wait_for_timeout(600);print('Esc',await st())
        await g.keyboard.press('Escape');await g.wait_for_timeout(900);print('Esc again',await st())
        await b.close()
asyncio.run(main())

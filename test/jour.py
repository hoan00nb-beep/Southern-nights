import asyncio
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=await (await b.new_context(viewport={'width':700,'height':820})).new_page();g.on('pageerror',lambda e:print('ERR',str(e)[:500]))
    await g.goto('file:///home/claude/game/index.html',wait_until='domcontentloaded');await g.wait_for_timeout(1500)
    print(await g.evaluate("""async()=>{const w=ms=>new Promise(r=>setTimeout(r,ms));TST=1;run2={money:100,cv:1,met:1,hc:1,clue:{},q:{},door:4};resume();await w(700);for(const k of['slept','btn','rul','osq','rz','ros','od','doc']){S[k]=1;await w(520)}S.cutr=1;S.cel=1;await w(500);S.el=1;await w(500);save();const n=S.jo.length,sv=JSON.stringify(run2.jo).length;openJour();return n+' '+sv+' '+$('#jin').textContent.slice(0,900)}"""));await g.screenshot(path='jr.png');await b.close()
asyncio.run(main())

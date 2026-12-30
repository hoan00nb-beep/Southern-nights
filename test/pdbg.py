import asyncio,sys,json
from playwright.async_api import async_playwright
SN=json.loads(sys.argv[1]);BODY=sys.argv[2]
CORE=open('/home/claude/test/core.js').read()
JS="async([SEED,SN])=>{"+CORE+"\nconst OU=[];POL=(o,t)=>{OU.push('Q: '+t.slice(0,70)+' | '+o.join(' / '));return 0};await load(SN,1);"+BODY+";return OU.join('\\n')}"
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=await (await b.new_context(viewport={'width':300,'height':200})).new_page();g.on('pageerror',lambda e:print('ERR',str(e)[:300]))
    await g.goto('file:///home/claude/game/index.html',wait_until='domcontentloaded');await g.wait_for_timeout(1200)
    print((await g.evaluate(JS,[1,SN]))[:3500]);await b.close()
asyncio.run(main())

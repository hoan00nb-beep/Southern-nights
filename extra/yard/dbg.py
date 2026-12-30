import asyncio,sys,json
from playwright.async_api import async_playwright
HTML=sys.argv[2] if len(sys.argv)>2 else '/home/claude/game/index.html'
T=json.load(open('/home/claude/tests/traces.json'))
CORE=open('/home/claude/test/core.js').read()
BODY=open(sys.argv[1]).read()
JS="async([SEED,T])=>{"+CORE+"\nif(typeof LAMPW!=='undefined'){LAMPW=0;SLYB=0;if(typeof CABN!=='undefined')CABN=0;if(typeof SIRQ!=='undefined')SIRQ=0}\n"+BODY+"}"
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=await (await b.new_context(viewport={'width':300,'height':200})).new_page();g.set_default_timeout(0);E=[];g.on('pageerror',lambda e:E.append(str(e)[:300]))
    await g.goto('file://'+HTML,wait_until='domcontentloaded');await g.wait_for_timeout(1200)
    print(await g.evaluate(JS,[1,T]));print('ERR',E[:3]);await b.close()
asyncio.run(main())

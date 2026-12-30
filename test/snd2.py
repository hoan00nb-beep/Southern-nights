import asyncio
from playwright.async_api import async_playwright
JS="""async()=>{A.init();await new Promise(r=>setTimeout(r,2500));const out=[!!A.sb,A.sb&&A.sb.duration,A.so];for(const k of['pop1','chomp','maul','out'])out.push(k+':'+!!A.s(k,1));return out}"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--autoplay-policy=no-user-gesture-required'])
    g=await b.new_page();g.on('pageerror',lambda e:print('ERR',str(e)[:300]));await g.goto('http://localhost:8123/index.html',wait_until='domcontentloaded');await g.wait_for_timeout(800);print(await g.evaluate(JS));await b.close()
asyncio.run(main())

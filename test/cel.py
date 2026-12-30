import asyncio,sys,base64
from playwright.async_api import async_playwright
exec(open('/home/claude/test/wolf.py').read().split("async def main")[0])
SH=sys.argv[1]
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=await (await b.new_context(viewport={'width':1000,'height':564})).new_page()
    g.on('pageerror',lambda e:print('ERR',str(e)[:500]))
    await g.goto('file:///home/claude/game/index.html',wait_until='domcontentloaded'); await g.wait_for_timeout(400)
    await g.evaluate(JS.replace('SC',sys.argv[2]))
    u=await g.evaluate("""async()=>{const c=document.createElement('canvas');c.width=1600;c.height=1360;const x=c.getContext('2d');let n=0;const shot=(cx,cy,cz,a,f)=>{Object.assign(cam,{x:cx,y:cy,z:cz,roll:0,sx:0,sy:0,fov:f});Object.assign(cam,aim(cam,a));mode='cut';render();x.drawImage(cv,(n%2)*800,(n/2|0)*451,800,451);n++};"""+SH+""";return c.toDataURL('image/jpeg',.9)}""")
    open('cel.jpg','wb').write(base64.b64decode(u.split(',')[1])); await b.close()
asyncio.run(main())

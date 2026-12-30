# film one skip: python3 skf.py <index> <start> <n> <dt> out.jpg
import asyncio,base64,sys,re
s=open('/home/claude/test/gal.py').read()
i,ST,N,DT,OUT=int(sys.argv[1]),float(sys.argv[2]),int(sys.argv[3]),float(sys.argv[4]),sys.argv[5]
JS=re.search(r'JS="""(.*?)"""',s,re.S).group(1).replace('W=318,H=210','W=478,H=314').replace('c.width=6*W;c.height=M.length*H','c.width=4*W;c.height=Math.ceil(%d/4)*H'%N)
a=JS.index('let t=0;for(let i=0');b=JS.index("return c.toDataURL")
JS=JS[:a]+"let t=0;await ad(%f);t=%f;for(let i=0;i<%d;i++){dark*=1.5;render();render();dark/=1.5;x.drawImage(cv,(i%%4)*W,(i/4|0)*H,W-2,H-2);x.fillStyle='#fff';x.font='11px sans-serif';x.fillText(t.toFixed(1)+' '+mode,(i%%4)*W+4,(i/4|0)*H+12);await ad(%f);t+=%f}}\n"%(ST,ST,N,DT,DT)+JS[b:]
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=await (await b.new_context(viewport={'width':956,'height':628})).new_page();g.on('pageerror',lambda e:print('ERR',str(e)[:500]))
    await g.goto('file:///home/claude/game/index.html',wait_until='domcontentloaded');await g.wait_for_timeout(1200)
    open(OUT,'wb').write(base64.b64decode((await g.evaluate(JS,[i,i+1])).split(',')[1]));await b.close()
asyncio.run(main())

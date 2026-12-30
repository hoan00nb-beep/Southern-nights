import asyncio,sys,json
from playwright.async_api import async_playwright
IDX=json.loads(sys.argv[1])
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=await (await b.new_context(viewport={'width':640,'height':1100})).new_page();g.on('pageerror',lambda e:print('ERR',str(e)[:500]))
    await g.goto('file:///home/claude/game/index.html',wait_until='domcontentloaded');await g.wait_for_timeout(1500)
    for i in IDX:
        t=await g.evaluate("""async(i)=>{window.HOLD=1;TST=1;const L=[];for(let g=0;g<JG.length;g++)for(const[k,n]of JG[g][1])if(k!=='cash')L.push([g,k,n]);const ad=async s=>{for(let j=0;j<s/.05;j++){step(.05);for(let k=0;k<5;k++)await null;if(dl&&(ad.h=(ad.h||0)+.05)>1){ad.h=0;dlgFull();dlgEnd(0)}}};
        if(mode==='menu')shutMenu();const[g,k,n]=L[i];openMenu(1);document.querySelector(`[data-g="${g}"]`).click();document.querySelector(`[data-j="${k}"]`).click();await ad(3);openJour();return n+' :: '+[...$('#jin').children].map(e=>(e.tagName==='H3'?'\\n## ':e.tagName==='H2'?'\\n# ':'   - ')+e.textContent).join('\\n')}""",i)
        print('=====',i,t)
        await g.screenshot(path='/tmp/jr_%d.png'%i)
        await g.evaluate("shutMenu()")
    await b.close()
asyncio.run(main())

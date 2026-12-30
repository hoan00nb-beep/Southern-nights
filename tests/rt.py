import asyncio,sys,json
from playwright.async_api import async_playwright
IDX,SECS=int(sys.argv[1]),int(sys.argv[2])
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--autoplay-policy=no-user-gesture-required'])
    g=await (await b.new_context(viewport={'width':320,'height':200})).new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)[:300]))
    await g.goto('file:///home/claude/game/index.html',wait_until='domcontentloaded');await g.wait_for_timeout(1500);await g.click('#skip')
    await g.evaluate("""(I)=>{TST=1;const L=[];for(let g=0;g<JG.length;g++)for(const[k,n]of JG[g][1])if(k!=='cash')L.push([g,k,n]);const[gq,k,n]=L[I];window.NM=n;openMenu(1);document.querySelector(`[data-g="${gq}"]`).click();document.querySelector(`[data-j="${k}"]`).click();window.LOG=[];let h=0;setInterval(()=>{if(dl&&++h>2){h=0;dlgFull();dlgEnd(0)}},300);setInterval(()=>LOG.push(tm.toFixed(0)+' '+scn+' '+mode+' pile'+(S.pile||0).toFixed(2)+' tw'+tw.length),10000)}""",IDX)
    for i in range(SECS//5):
        await g.wait_for_timeout(5000)
        if await g.evaluate("mode==='over'"):break
    print(await g.evaluate("NM+' -> '+(mode==='over'?$('#over h1').textContent+' / '+$('#over p').textContent:'NOT OVER '+scn+' '+mode)+' || '+LOG.join(' ; ')"),E);await b.close()
asyncio.run(main())

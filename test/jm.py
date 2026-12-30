import asyncio
from playwright.async_api import async_playwright
JS="""async()=>{window.HOLD=1;TST=1;const out=[];const w=async s=>{for(let i=0;i<s/.05;i++){step(.05);for(let k=0;k<5;k++)await null;if(dl&&(w.h=(w.h||0)+.05)>.5){w.h=0;dlgFull();dlgEnd(0)}}};
for(let g=0;g<JG.length;g++)for(const[k,n]of JG[g][1]){if(k==='cash')continue;openMenu(1);document.querySelector(`[data-g="${g}"]`).click();const b=document.querySelector(`[data-j="${k}"]`);if(!b){out.push('MISSING '+n);continue}b.click();await w(g===7?40:4);render();const o=$('#over').hidden?'':' OVER '+$('#over h1').textContent;out.push(JG[g][0]+' / '+n+' -> '+scn+' '+mode+' te'+(S.te||0)+o);run++;tw.length=0;dl=null;el('#dlg',0);el('#over',0);toTitle();await w(1)}return out.join('\\n')}"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=await (await b.new_context(viewport={'width':390,'height':780},has_touch=True)).new_page();g.on('pageerror',lambda e:print('ERR',str(e)[:500]))
    await g.goto('file:///home/claude/game/index.html',wait_until='domcontentloaded');await g.wait_for_timeout(1500)
    await g.click('#skip');await g.wait_for_timeout(300);await g.locator('#mjump').scroll_into_view_if_needed();await g.evaluate("$('#mjump').scrollIntoView()");await g.screenshot(path='m1.png');await g.click('[data-g="7"]');await g.wait_for_timeout(300);await g.screenshot(path='m2.png')
    print(await g.evaluate(JS));await b.close()
asyncio.run(main())

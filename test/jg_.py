import asyncio
from playwright.async_api import async_playwright
JS="""async(k)=>{window.HOLD=1;TST=1;const out=[];let lc='';let h=0,t=0;openMenu(1);document.querySelector('[data-g="7"]').click();document.querySelector(`[data-j="${k}"]`).click();
while(t<230&&$('#over').hidden){step(.05);t+=.05;for(let q=0;q<4;q++)await null;if(t%2<.05)render();const c=$('#cap').textContent;if(c&&c!==lc){lc=c;out.push(t.toFixed(0)+' cap '+c)}if(dl){h+=.05;if(h>.4){h=0;out.push(dl.who+': '+dl.text);dlgFull();const i=(dl.opts||[]).findIndex(o=>/Stroud|Say/.test(o));dlgEnd(max(0,i))}}}
return out.join('\\n')+'\\nEND '+t.toFixed(0)+' '+scn+' '+mode+' '+$('#over h1').textContent}"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    for k in ('30',):
      g=await (await b.new_context(viewport={'width':300,'height':200})).new_page();g.on('pageerror',lambda e:print('ERR',str(e)[:500]))
      await g.goto('file:///home/claude/game/index.html',wait_until='domcontentloaded');await g.wait_for_timeout(1000);print(await g.evaluate(JS,k))
    await b.close()
asyncio.run(main())

import asyncio,base64,json,sys
from playwright.async_api import async_playwright
F=sys.argv[1];OUT=sys.argv[2];W=int(sys.argv[3]) if len(sys.argv)>3 else 956;H=int(sys.argv[4]) if len(sys.argv)>4 else 600
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=await (await b.new_context(viewport={'width':W,'height':H})).new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)[:400]))
    await g.goto('file://'+F,wait_until='domcontentloaded');await g.wait_for_timeout(1500);await g.click('#skip')
    await g.evaluate("""async()=>{window.HOLD=1;TST=1;window.ad=async s=>{for(let i=0;i<s/.05;i++){step(.05);for(let k=0;k<5;k++)await null}};start();for(let i=0;i<60;i++){await ad(.5);if(dl){dlgFull();dlgEnd(0)}if(mode==='play')break}go('sal',2.6,3.9,PI);await ad(2.5);table();await ad(6);render()}""")
    await g.screenshot(path=OUT.replace('.png','_a.png'))
    print(await g.evaluate("""async()=>{const b=document.querySelector('#bg');if(b)b.click();await ad(2.5);render();return document.querySelector('#btns').innerText.replace(/\\n/g,' | ')}"""))
    await g.screenshot(path=OUT.replace('.png','_b.png'))
    print(await g.evaluate("""async()=>{for(let i=0;i<8;i++){const b=[...document.querySelectorAll('#btns button')].find(e=>/^Hit them/.test(e.innerText));if(!b)break;b.click();await ad(1.5)}render();return document.querySelector('#btns').innerText.replace(/\\n/g,' | ')+' // '+document.querySelector('#talk').textContent}"""))
    await g.evaluate("document.querySelectorAll('.scr').forEach(e=>e.style.display='none')");await g.screenshot(path=OUT.replace('.png','_c.png'));print('ERR',E[:3]);await b.close()
asyncio.run(main())

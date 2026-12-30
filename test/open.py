import asyncio,sys,json
from playwright.async_api import async_playwright
JS="""async()=>{window.HOLD=1;TST=1;const LOG=[];const ad=async s=>{for(let i=0;i<s/.05;i++){step(.05);for(let k=0;k<5;k++)await null}};const st=()=>mode+' open:'+getComputedStyle(document.querySelector('#open')).display+' "'+document.querySelector('#open p').textContent.slice(0,30)+'" op:'+document.querySelector('#open p').style.opacity+' cap:"'+document.querySelector('#cap').textContent+'"';
start();await ad(.3);LOG.push('0.3 '+st());await ad(2);window.__s1=1;LOG.push('2.3 '+st());return JSON.stringify(LOG)}"""
JS2="""async()=>{const LOG=[];const ad=async s=>{for(let i=0;i<s/.05;i++){step(.05);for(let k=0;k<5;k++)await null}};const st=()=>mode+' open:'+getComputedStyle(document.querySelector('#open')).display+' "'+document.querySelector('#open p').textContent.slice(0,30)+'" cap:"'+document.querySelector('#cap').textContent+'"';
let t=2.3;for(let i=0;i<9;i++){await ad(3.5);t+=3.5;LOG.push(t.toFixed(1)+' '+st())}
/* and a tap skips it */start();await ad(1.5);document.querySelector('#open').click();await ad(.5);LOG.push('after a tap: '+st());await ad(3);LOG.push('3s later: '+st());return JSON.stringify(LOG)}"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    for vp,nm in [({'width':956,'height':600},'wide'),({'width':390,'height':760},'phone')]:
      g=await (await b.new_context(viewport=vp)).new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)[:300]))
      await g.goto('file:///home/claude/game/index.html',wait_until='domcontentloaded');await g.wait_for_timeout(1200)
      print(nm,'\n'.join(json.loads(await g.evaluate(JS))));await g.wait_for_timeout(1100);await g.screenshot(path='/tmp/open_'+nm+'.png')
      if nm=='wide':print('\n'.join(json.loads(await g.evaluate(JS2))))
      print('ERR',E)
    await b.close()
asyncio.run(main())

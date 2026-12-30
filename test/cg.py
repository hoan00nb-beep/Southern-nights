import asyncio,base64,sys
from playwright.async_api import async_playwright
JS="""async(V)=>{window.HOLD=1;TST=1;openMenu(1);document.querySelector('[data-g="7"]').click();document.querySelector('[data-j="31"]').click();let t=0,h=0;const w=async s=>{for(let i=0;i<s/.05;i++){step(.05);t+=.05;for(let q=0;q<4;q++)await null;if(dl){h+=.05;if(h>.3){h=0;dlgFull();const i=(dl.opts||[]).findIndex(o=>/Stroud/.test(o));dlgEnd(max(0,i))}}}};
while(!(CAT.hold===1&&CAT.k===1&&cam.x===20.35)&&t<200)await w(.05);await w(3);const o=[];const sv={...cam};for(const v of V){if(v){const[x,y,z,tx,ty,tz,f]=v;Object.assign(cam,{x,y,z,fov:f,sx:0,sy:0,roll:0},aim({x,y,z},[tx,ty,tz]));dark=2}else Object.assign(cam,sv);render();render();o.push(cv.toDataURL('image/jpeg',.9));dark=1}Object.assign(cam,sv);while($('#over').hidden&&t<300)await w(.1);return[o,$('#over h1').textContent,JSON.stringify([CAT.x,CAT.y,CAT.z])]}"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=await (await b.new_context(viewport={'width':760,'height':500})).new_page();g.on('pageerror',lambda e:print('ERR',str(e)[:500]))
    await g.goto('file:///home/claude/game/index.html',wait_until='domcontentloaded');await g.wait_for_timeout(1000)
    r=await g.evaluate(JS,[0,[22.0,.25,17,22.5,.25,15.4,40],[20.6,.25,15.45,22.5,.2,15.45,30],[21.6,1.6,16.8,22.5,.1,15.3,40]]);print(r[1:]);
    await g.set_viewport_size({'width':390,'height':780});await g.wait_for_timeout(300);await g.screenshot(path='o1.png');await g.click('#ocred');await g.wait_for_timeout(200);await g.screenshot(path='o2.png');await g.click('#crb');await g.wait_for_timeout(200);print('over back',await g.evaluate("[!$('#over').hidden,$('#title').hidden]"));await g.click('#home');await g.wait_for_timeout(200);print('title',await g.evaluate("[!$('#title').hidden,mode]"));await g.evaluate("over('siren')");await g.screenshot(path='o3.png');await b.close()
    import cv2,numpy as np
    I=[cv2.imdecode(np.frombuffer(base64.b64decode(q.split(',')[1]),np.uint8),1) for q in r[0]];cv2.imwrite('Zc.jpg',np.vstack([np.hstack(I[:2]),np.hstack(I[2:4])]))
    if len(sys.argv)>1:
      g=0
asyncio.run(main())

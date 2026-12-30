import asyncio,base64,io
from playwright.async_api import async_playwright
from PIL import Image
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=await (await b.new_context(viewport={'width':956,'height':600})).new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)[:300]))
    await g.goto('file:///home/claude/game/index.html',wait_until='domcontentloaded');await g.wait_for_timeout(2500)
    ims=[]
    for js in ("()=>{render();render();return cv.toDataURL('image/jpeg',.9)+'|'+mode+' '+scn+' '+(you._bm?you._bm.k:you._bm)}",
               "()=>{const P={x:you.x+1.6*Math.sin(you.yaw+.5),y:(you.y||0)+1.3,z:you.z+1.6*Math.cos(you.yaw+.5)};Object.assign(cam,P,aim(P,[you.x,(you.y||0)+1.0,you.z]));const d=dark;dark*=2;render();render();dark=d;return cv.toDataURL('image/jpeg',.9)+'|'+JSON.stringify([you.x,you.z,you.pose,you.hide,you.h])}"):
        r=await g.evaluate(js);d,info=r.split('|');print(info);ims.append(Image.open(io.BytesIO(base64.b64decode(d.split(',')[1]))).convert('RGB').resize((956,600)))
    W=Image.new('RGB',(1912,600));W.paste(ims[0],(0,0));W.paste(ims[1],(956,0));W.save('/tmp/title10.jpg',quality=85);print(E[:2]);await b.close()
asyncio.run(main())

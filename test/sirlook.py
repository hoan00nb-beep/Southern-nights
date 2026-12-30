import asyncio,json,sys,base64
from playwright.async_api import async_playwright
INIT=open('/home/claude/test/look10.py').read().split('INIT="""')[1].split('"""')[0]
JS="""async()=>{scn='out';await adv1(.3);const z0=swT(-13);S.si={m:3,x:-16,z:z0,b:1.9,yaw:PI/2,h:1,smile:.3,mo:0,gape:0,hp:0,hr:0,arm:0,k:1,s:1};window.Z0=z0;const out=[];
for(const[dx,dy,dz,ay,fov]of[[3.2,1.3,0,1.2,50],[2.2,1.5,2.4,1.2,50],[0,1.3,3.4,1.1,50],[-2.4,1.6,2.4,1.1,50],[1.3,1.75,.5,1.55,45],[.3,3.6,1.2,1.0,50]]){const P={x:-16+dx,y:dy,z:z0+dz};Object.assign(cam,P,aim(P,[-16,ay,z0-.3]),{fov});const d0=dark;dark*=2.2;S.si.z=z0;render();render();dark=d0;out.push(cv.toDataURL('image/jpeg',.9))}return out}"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=await (await b.new_context(viewport={'width':640,'height':480})).new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)[:300]))
    await g.goto('file://'+(sys.argv[2] if len(sys.argv)>2 else '/home/claude/game/index.html'),wait_until='domcontentloaded');await g.wait_for_timeout(1500);await g.click('#skip')
    print(await g.evaluate(INIT));await g.wait_for_timeout(800)
    r=await g.evaluate(JS)
    from PIL import Image;import io
    ims=[Image.open(io.BytesIO(base64.b64decode(d.split(',')[1]))).convert('RGB').resize((640,480)) for d in r]
    W=Image.new('RGB',(640*3,480*2))
    for i,im in enumerate(ims):W.paste(im,(640*(i%3),480*(i//3)))
    W.save(sys.argv[1],quality=85);print('ERR',E[:3]);await b.close()
asyncio.run(main())

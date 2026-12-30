# free camera shots: look11.py '<json [[scn,[x,y,z],[ax,ay,az],fov?], ...]>' "<pre js>" out.jpg
import asyncio,json,sys,base64
from playwright.async_api import async_playwright
INIT=open('/home/claude/test/look10.py').read().split('INIT="""')[1].split('"""')[0]
SEE="""async(a)=>{const[s,p,q,fov,pre]=a;scn=s;if(pre)eval(pre);const P={x:p[0],y:p[1],z:p[2]};Object.assign(cam,P,aim(P,q),{fov:fov||55});await adv1(.15);Object.assign(cam,P,aim(P,q),{fov:fov||55});const d0=dark;dark*=1.6;render();render();dark=d0;window.LAST=cv.toDataURL('image/jpeg',.9);return scn}"""
async def main():
  shots=json.loads(sys.argv[1]);pre=sys.argv[2] if len(sys.argv)>2 and sys.argv[2] else None;out=sys.argv[3] if len(sys.argv)>3 else '/tmp/look11.jpg'
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=await (await b.new_context(viewport={'width':640,'height':480})).new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)[:300]))
    await g.goto('file://'+(sys.argv[4] if len(sys.argv)>4 else '/home/claude/game/index.html'),wait_until='domcontentloaded');await g.wait_for_timeout(1500);await g.click('#skip')
    print(await g.evaluate(INIT))
    if pre:print(await g.evaluate(pre))
    await g.wait_for_timeout(1200)
    from PIL import Image;import io;ims=[]
    for a in shots:
      print(await g.evaluate(SEE,a));d=await g.evaluate('()=>LAST');ims.append(Image.open(io.BytesIO(base64.b64decode(d.split(',')[1]))).convert('RGB').resize((640,480)))
    n=len(ims);cols=min(3,n);rows=(n+cols-1)//cols;W=Image.new('RGB',(640*cols,480*rows))
    for i,im in enumerate(ims):W.paste(im,(640*(i%cols),480*(i//cols)))
    if W.width>1920:W=W.resize((1920,int(W.height*1920/W.width)))
    if len(sys.argv)>5:print('POST',await g.evaluate(sys.argv[5]))
    print('AFTER',await g.evaluate('()=>JSON.stringify([dTL.err,dTL.err2])'));W.save(out,quality=85);print('ERR',E[:3]);await b.close()
asyncio.run(main())

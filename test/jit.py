import asyncio,sys,base64,numpy as np,cv2
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
        for f in('v38','index'):
            g=await (await b.new_context(viewport={'width':1280,'height':720})).new_page()
            await g.goto(f'file:///home/claude/game/{f}.html',wait_until='domcontentloaded'); await g.wait_for_timeout(500)
            await g.add_script_tag(path='/home/claude/film/film.js')
            U=await g.evaluate('''()=>{const o=[];frame_('feet1',0,true);rider.hide=1;tm=5;for(let i=0;i<40;i++){Object.assign(cam,{x:17+i*.003,y:.2,z:15.97,fov:44,roll:0,yaw:PI,pitch:-.35});render();o.push(cv.toDataURL('image/png'))}return o}''')
            I=[cv2.GaussianBlur(cv2.imdecode(np.frombuffer(base64.b64decode(u.split(',')[1]),np.uint8),0),(5,5),0)[180:340,40:600].astype(np.float32) for u in U]
            pts=cv2.goodFeaturesToTrack(I[0].astype(np.uint8),60,.02,8);tr=[]
            for a,c in zip(I,I[1:]):
                q,st,_=cv2.calcOpticalFlowPyrLK(a.astype(np.uint8),c.astype(np.uint8),pts,None,winSize=(25,25));d=(q-pts)[st==1];tr.append(np.median(d,0))
            tr=np.array(tr);print(f,'per-frame ground motion px: mean',tr.mean(0).round(2),'wobble std',tr.std(0).round(3),'max off',abs(tr-tr.mean(0)).max(0).round(2))
        await b.close()
asyncio.run(main())

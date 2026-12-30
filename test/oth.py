import asyncio,sys,base64
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
        g=await (await b.new_context(viewport={'width':1280,'height':720})).new_page()
        g.on('pageerror',lambda e:print('ERR',str(e)[:500]))
        await g.goto('file:///home/claude/game/index.html',wait_until='domcontentloaded'); await g.wait_for_timeout(600)
        await g.add_script_tag(path='/home/claude/film/film.js')
        u=await g.evaluate('''()=>{const c=document.createElement('canvas');c.width=1920;c.height=1080;const x=c.getContext('2d');x.imageSmoothingEnabled=false;let n=0;const put=()=>{x.drawImage(cv,(n%3)*640,(n/3|0)*360,640,360);n++};
frame_('sleep',0,true);const q=PE.drk;for(const[s,mo,ga]of[[.1,0,0],[1.35,1,.05],[.3,1,.4]]){Object.assign(q,{smile:s,mo,gape:ga,hp:0,lean:0,hr:0});step(0);const h=headPos(q);dark=1.7;Object.assign(cam,{x:h[0]+.35,y:h[1],z:h[2]+1,fov:28,roll:0});Object.assign(cam,aim(cam,h));render();put()}
frame_('title',0,true);scn='town';mode='cut';const v=MP[4];S.chase=1;Object.assign(v,{J:null,hide:0,f:FC.raw,x:5,z:15,y:0,yaw:0,pose:'stand',es:.0175,eem:.7,hp:0,lean:0});for(const[s,mo,ga]of[[.5,0,0],[1.35,1,.1],[1.45,1,.9]]){Object.assign(v,{smile:s,mo,gape:ga});step(0);const h=headPos(v);dark=1.3;Object.assign(cam,{x:h[0]+.2,y:h[1]-.05,z:h[2]+1.2,fov:26,roll:0});Object.assign(cam,aim(cam,h));render();put()}
start();goHome(MP[4]);const P=MP[4];S.quiet=0;scn='sal';mode='cut';dark=1.3;rider.hide=1;for(let i=0;i<30;i++)step(1/30);window.INF=[P.x,P.y,P.z,P.yaw,P.pose,P.hide];
for(const[a,b,y,f]of[[-2.2,0,1.5,50],[1.8,1.4,1.5,60],[0,2.4,1.5,60]]){Object.assign(cam,{x:P.x+a,y,z:P.z+b,fov:f,roll:0});Object.assign(cam,aim(cam,[P.x,1.2,P.z]));dark=1.4;render();put()}
return c.toDataURL('image/png')}''')
        print(await g.evaluate('INF'))
        open('/home/claude/test/oth.png','wb').write(base64.b64decode(u.split(',')[1]))
        await b.close()
asyncio.run(main())

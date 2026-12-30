import asyncio,sys,base64
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
        g=await (await b.new_context(viewport={'width':1280,'height':720})).new_page()
        g.on('pageerror',lambda e:print('ERR',str(e)[:500])); g.on('console',lambda m:print('C',m.text[:300]) if m.type in('error','warning') else 0)
        await g.goto('file:///home/claude/game/index.html',wait_until='domcontentloaded'); await g.wait_for_timeout(600)
        await g.add_script_tag(path='/home/claude/film/film.js')
        u=await g.evaluate('''()=>{size=function(){W=640;H=480;if(cv.width!==W||cv.height!==H){cv.width=W;cv.height=H}gl.viewport(0,0,W,H)};frame_('title',0,true);
const c=document.createElement('canvas');c.width=1920;c.height=1440;const x=c.getContext('2d');x.imageSmoothingEnabled=false;let n=0;
const shot=(f)=>{mode='cut';f();for(const k of['still'])rider[k]=1;step(0);render();x.drawImage(cv,(n%3)*640,(n/3|0)*480,640,480);n++};
const L=(dx,dy,dz,fov)=>{const h=headPos(rider);const y=rider.yaw;Object.assign(cam,{x:h[0]+sin(y)*dz+cos(y)*dx,y:h[1]+dy,z:h[2]+cos(y)*dz-sin(y)*dx,fov,roll:0,sx:0,sy:0});Object.assign(cam,aim(cam,h))};
Object.assign(rider,{J:null,hide:0,x:5,z:15,yaw:0,pose:'stand',lean:0,hp:0,hr:0,walk:0,tip:0});dark=1.3;S.quiet=1;
for(const[s,mo]of[[.3,0],[1,0],[1,1],[1.6,1],[2.25,1]])shot(()=>{rider.smile=s;rider.mo=mo;L(0,0,1.5,20)});
shot(()=>{rider.smile=2.25;rider.mo=1;L(1,0,1.1,20)});
shot(()=>{rider.smile=2.25;rider.mo=1;L(0,-.9,1.2,22)});
shot(()=>{rider.smile=1.05;rider.mo=1;rider.gape=1;L(0,-.1,1.5,26)});rider.gape=0;
shot(()=>{rider.smile=1.2;rider.mo=.5;L(.4,0,1.4,20)});
return c.toDataURL('image/png')}''')
        open('/home/claude/test/face.png','wb').write(base64.b64decode(u.split(',')[1]))
        await b.close()
asyncio.run(main())

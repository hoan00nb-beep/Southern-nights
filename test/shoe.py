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
for(let i=0;i<100;i++){frame_('feet1',i,i===0);if(i===30||i===42||i===54||i===70)put()}
for(let i=0;i<70;i++){frame_('feet2',i,i===0);if(i===60)put()}
rider.walk=0;for(let i=0;i<40;i++)step(1/30);mode='cut';dark=2.2;Object.assign(cam,{x:rider.x+1,y:.7,z:rider.z+.9,fov:40,roll:0});Object.assign(cam,aim(cam,[rider.x+.1,.08,rider.z]));render();put();
rider.x+=0;Object.assign(cam,{x:rider.x+.1,y:.12,z:rider.z+.9});Object.assign(cam,aim(cam,[rider.x+.1,.12,rider.z]));render();put();
Object.assign(PE.dol,{});frame_('oscar',0,true);for(let i=0;i<10;i++)step(1/30);dark=1.3;Object.assign(cam,{x:osc.x+.7,y:.5,z:osc.z+1,fov:50});Object.assign(cam,aim(cam,[osc.x,.15,osc.z]));render();put();
return c.toDataURL('image/png')}''')
        open('/home/claude/test/shoe.png','wb').write(base64.b64decode(u.split(',')[1]))
        await b.close()
asyncio.run(main())

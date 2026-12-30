import asyncio,base64,json
from playwright.async_api import async_playwright
JS="""async()=>{window.HOLD=1;TST=1;const ad=async s=>{for(let i=0;i<s/.05;i++){step(.05);for(let k=0;k<5;k++)await null}};
run2={money:100,sleight:3,social:3,owed:0,clue:{},q:{},dq:{},door:0,cv:1,met:1,hc:1,pen:1};resume();const g=go('my',1.5,2.1,PI);await ad(2);
const c=document.createElement('canvas');c.width=956;c.height=300;const x=c.getContext('2d');
for(const k of[0,1]){S.ck=k;const p={x:3.72,y:1.6,z:-1.5};Object.assign(cam,{...p,...aim(p,[3.72,1.42,-2.95]),fov:50});const d0=dark;dark*=2;render();render();dark=d0;x.drawImage(cv,k*478,0,476,300)}
return c.toDataURL('image/jpeg',.9)}"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=await (await b.new_context(viewport={'width':956,'height':600})).new_page();g.on('pageerror',lambda e:print('ERR',str(e)[:300]))
    await g.goto('file:///home/claude/game/index.html',wait_until='domcontentloaded');await g.wait_for_timeout(1200);await g.click('#skip')
    open('/tmp/mir.jpg','wb').write(base64.b64decode((await g.evaluate(JS)).split(',')[1]));await b.close()
asyncio.run(main())

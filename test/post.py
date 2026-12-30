import asyncio,base64
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
        g=await (await b.new_context(viewport={'width':1280,'height':720})).new_page()
        g.on('pageerror',lambda e:print('ERR',str(e)[:500])); g.on('console',lambda m:print('C',m.text[:200]) if 'ERR_' not in m.text and 'ReadPix' not in m.text else 0)
        await g.goto('file:///home/claude/game/index.html',wait_until='domcontentloaded'); await g.wait_for_timeout(600)
        u=await g.evaluate('''async()=>{window.HOLD=1;TST=1;const adv=async(s,dt=.05)=>{for(let i=0;i<s/dt;i++){step(dt);await null;await null;await null;await null}};
const c=document.createElement('canvas');c.width=1280;c.height=1080;const x=c.getContext('2d');let n=0;const put=()=>{render();x.drawImage(cv,(n%2)*640,(n/2|0)*360,640,360);n++};
const use=async()=>{console.log(near&&near.l());void near.f();await adv(1.8);put();for(let i=0;i<40&&mode==='cut';i++){if(dl){await adv(.3);dl.done||dlgFull();console.log('  '+dl.text);dlgEnd(0)}await adv(.1)}console.log(mode,'ps',S.ps,run2.ps)};
run2={money:50,cv:1,met:1,clue:{},q:{}};resume();void go('lob',0,4.2,PI);await adv(2);put();pl.x=1.3;pl.z=-1.6;pl.yaw=PI-.2;await adv(.2);put();pl.x=1.25;pl.z=-3.4;pl.yaw=PI-.1;await adv(.2);await use();
pl.x=-1.6;pl.z=-1.2;await adv(.2);console.log('desk still:',near&&near.l());
S.rip=2;pl.x=1.25;pl.z=-3.4;pl.yaw=PI;await adv(.2);await use();
const MPt=MP[1];S.rip=0;void go('sal',0,4.6,PI);await adv(2);void chat(MPt);for(let i=0;i<80;i++){if(dl){await adv(.3);dl.done||dlgFull();console.log('  '+dl.who+': '+dl.text);dlgEnd(0)}await adv(.1);if(mode==='play'&&i>20)break}console.log($('#cap').textContent);
return c.toDataURL('image/png')}''')
        open('post.png','wb').write(base64.b64decode(u.split(',')[1])); await b.close()
asyncio.run(main())

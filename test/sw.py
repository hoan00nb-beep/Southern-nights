import asyncio,sys,base64
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
        g=await (await b.new_context(viewport={'width':1280,'height':720})).new_page()
        g.on('pageerror',lambda e:print('ERR',str(e)[:700])); g.on('console',lambda m:print('C',m.text[:200]) if 'ERR_' not in m.text and 'ReadPixels' not in m.text else 0)
        await g.goto('file:///home/claude/game/index.html',wait_until='domcontentloaded'); await g.wait_for_timeout(600)
        await g.evaluate('''()=>{window.HOLD=1;TST=1;run2={...run2||{},money:50,cv:1,...DONE,key:1,tr:3,sct:1,clue:{},q:{}};resume();
window.__c=document.createElement('canvas');__c.width=1920;__c.height=1440;window.__x=__c.getContext('2d');__x.imageSmoothingEnabled=false;window.__n=0;window.__p=()=>{render();__x.drawImage(cv,(__n%3)*640,(__n/3|0)*360,640,360);__n++};
window.adv=async(s,dt=.05)=>{for(let i=0;i<s/dt;i++){step(dt);await null;await null;await null;await null}};}''')
        await g.evaluate('''async()=>{void go('out',path(26.5),26.5,-.7);await adv(2);__p();
const go2=async(x,z,s=8)=>{for(let i=0;i<s/.05;i++){const a=atan2(x-pl.x,z-pl.z);pl.yaw+=angd(pl.yaw,a)*.3;if(hypot(x-pl.x,z-pl.z)<.4)break;K.KeyW=1;await adv(.05)}K.KeyW=0};window.go2=go2;
await go2(-6,swT(-6));__p();await go2(-12,swT(-12));await go2(-16.5,31);__p();console.log('pos',pl.x,pl.z,S.sw,JSON.stringify(S.si));await adv(1);__p();}''')
        await g.evaluate('''async()=>{await adv(7);console.log('sing',S.si.s,S.si.x,S.si.z);await go2(-20,31);pl.pitch=-.1;await adv(.1);__p();
const a=S.si;console.log('dist',hypot(a.x-pl.x,a.z-pl.z));const th=atan2(a.z-SWZ,a.x-SWX);window.th=th;
// walk around the shore to her side
let c=atan2(pl.z-SWZ,pl.x-SWX);const dd=angd(c,th);for(let i=1;i<=24;i++){const t=c+dd*i/24;await go2(SWX+cos(t)*(swR(t)+1.6),SWZ+sin(t)*(swR(t)+1.6),3)}console.log('at',pl.x,pl.z,'d',hypot(a.x-pl.x,a.z-pl.z),a.up,a.k);
pl.yaw=atan2(a.x-pl.x,a.z-pl.z);pl.pitch=-.12;await adv(2.5);__p();await adv(4);__p();console.log('k',a.k,a.up);}''')
        await g.evaluate('''async()=>{const a=S.si;for(let i=0;i<60&&mode==='play';i++){pl.yaw=atan2(a.x-pl.x,a.z-pl.z);pl.pitch=-.18;K.KeyW=1;await adv(.1);if(i===14)__p()}K.KeyW=0;console.log('mode',mode,hypot(a.x-pl.x,a.z-pl.z),pl.x,pl.z,FL(pl.x,pl.z))}''')
        u=await g.evaluate("__c.toDataURL('image/png')"); open('sw1.png','wb').write(base64.b64decode(u.split(',')[1]))
        await g.evaluate("()=>{__n=0;__x.fillRect(0,0,1920,1440)}")
        await g.evaluate('''async()=>{for(const t of [1.0,1.6,1.2,1.9,1.0,.55,.2,.35,.45]){await adv(t,.02);__p();console.log(tm.toFixed(2),scn,mode,S.si.m,(S.si.b||0).toFixed?.(2))}}''')
        u=await g.evaluate("__c.toDataURL('image/png')"); open('sw2.png','wb').write(base64.b64decode(u.split(',')[1]))
        await g.evaluate("()=>{__n=0;__x.fillRect(0,0,1920,1440)}")
        await g.evaluate('''async()=>{for(const t of [.5,1.0,1.0,.8,.5,.4,.5,.2,.3]){await adv(t,.02);__p();console.log(tm.toFixed(2),scn,mode)}await adv(4);console.log(mode,document.querySelector('#over p').textContent,document.querySelector('#again').textContent);document.querySelector('#again').click();await adv(2.5);console.log(mode,scn,pl.x,pl.z,S.sct);__p()}''')
        u=await g.evaluate("__c.toDataURL('image/png')"); open('sw3.png','wb').write(base64.b64decode(u.split(',')[1]))
        await b.close()
asyncio.run(main())

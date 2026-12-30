import asyncio,sys,base64
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
        g=await (await b.new_context(viewport={'width':1280,'height':720})).new_page()
        g.on('pageerror',lambda e:print('ERR',str(e)[:700])); g.on('console',lambda m:print('C',m.text[:260]) if 'ERR_' not in m.text and 'ReadPixels' not in m.text else 0)
        await g.goto('file:///home/claude/game/index.html',wait_until='domcontentloaded'); await g.wait_for_timeout(600)
        async def save(n):
            u=await g.evaluate("__c.toDataURL('image/jpeg',.9)"); open(n,'wb').write(base64.b64decode(u.split(',')[1])); await g.evaluate("()=>{__n=0;__x.fillRect(0,0,1920,1800)}")
        await g.evaluate('''()=>{window.HOLD=1;TST=1;run2={money:50,cv:1,...DONE,doc:1,cutr:1,cel:1,door:4,key:1,tr:6,sct:3,board:1,cab:1,badge:1,pot:1,clue:{},q:{}};resume();
window.__c=document.createElement('canvas');__c.width=1920;__c.height=1800;window.__x=__c.getContext('2d');__x.imageSmoothingEnabled=false;window.__n=0;window.__p=()=>{render();const o=1-(+$('#fade').style.opacity||0);__x.fillStyle='#000';__x.fillRect((__n%3)*640,(__n/3|0)*360,640,360);__x.globalAlpha=o;__x.drawImage(cv,(__n%3)*640,(__n/3|0)*360,640,360);__x.globalAlpha=1;__n++};
window.adv=async(s,dt=.05)=>{for(let i=0;i<s/dt;i++){step(dt);await null;await null;await null;await null}};
window.__d=async()=>{for(let i=0;i<80;i++){if(dl){await adv(.2);dl.done||dlgFull();console.log('  "'+dl.who+'" '+dl.text+(dl.opts?' ['+dl.opts.join('|')+']':''));dlgEnd(0);await adv(.05);return}await adv(.25)}console.log('NODLG',mode,scn)};}''')
        await g.evaluate('''async()=>{void go('cab',0,2.1,PI);await adv(1.5);__p();pl.x=.6;pl.z=-.9;pl.yaw=PI/2;await adv(.2);console.log(near.l());void near.f();await __d();await __d();await adv(1.6);await adv(1.8);__p();await adv(1.2);__p();await adv(2.6);__p();await adv(3.4);__p();await adv(2.2);__p();await adv(2.6);__p();await adv(1.6);__p();await adv(2.2);__p();await adv(1.5);__p();await adv(1.6);__p();await adv(1);__p();await adv(1.2);__p();await adv(2);__p();await adv(1.8);__p()}''')
        await save('rc1.jpg')
        await g.evaluate('''async()=>{for(let i=0;i<14;i++){await adv(.6);if(i%3===0)__p();if(dl)break}await adv(.5);__p();await __d();await adv(1.5);__p();await adv(.5);__p();await adv(.5);__p();for(let i=0;i<7;i++){await adv(.05);if(i>3)__p()}console.log(mode,S.rip,S.pot,$('#fade').style.opacity)}''')
        await g.evaluate('''async()=>{for(let i=0;i<60&&scn!=='out';i++)await adv(.2);await adv(1.2);__p();await adv(3.6);__p();}''')
        await save('rc2.jpg')
        await g.evaluate('''async()=>{await adv(2.2);__p();await adv(2);__p();await adv(1.6);__p();for(let i=0;i<40&&mode!=='play';i++)await adv(.2);__p();console.log(mode,scn,pl.x.toFixed(1),pl.z.toFixed(1),S.ff.on,S.ff.n);
let k=0;for(let i=0;i<2600;i++){const q=S.ff,a=atan2(q.x-pl.x,q.z-pl.z);pl.yaw+=angd(pl.yaw,a)*.25;K.KeyW=hypot(q.x-pl.x,q.z-pl.z)>1.2?1:0;await adv(.05);if(i%180===90&&__n<9)__p();k=i;if(q.v>=BKM&&hypot(q.x-pl.x,q.z-pl.z)<1.5)break}K.KeyW=0;await adv(2.5);console.log('steps',k,pl.x.toFixed(1),pl.z.toFixed(1),S.ff.w);pl.x=0;pl.z=48;pl.yaw=0;await adv(.2);__p();console.log(near&&near.l());void near.f();await adv(2);console.log(scn,S.rip,real.hide,document.querySelector('#cap').textContent);__p();pl.x=.9;pl.z=.4;pl.yaw=PI/2+.4;pl.pitch=-.2;await adv(.2);__p();
for(const[x,z,tx,tz]of[[1.1,1,2.3,1.25],[.8,-.2,1.9,-.28],[.6,-1.2,1.7,-1.2]]){pl.x=x;pl.z=z;pl.yaw=atan2(tx-x,tz-z);await adv(.2);console.log(near&&near.l());void near.f();await __d()}
void go('cel',0,-8.6,PI);await adv(2);for(let i=0;i<40&&mode!=='play';i++){if(dl)await __d();else await adv(.2)}pl.x=0;pl.z=-9.35;pl.yaw=PI;pl.pitch=0;await adv(.3);console.log(near&&near.l(),pl.z,S.wall);__p();void near.f();for(let i=0;i<9;i++)await __d();}''')
        await save('rc3.jpg')
        await b.close()
asyncio.run(main())

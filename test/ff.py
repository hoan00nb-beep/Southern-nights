import asyncio,sys,base64
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
        g=await (await b.new_context(viewport={'width':1280,'height':720})).new_page()
        g.on('pageerror',lambda e:print('ERR',str(e)[:700])); g.on('console',lambda m:print('C',m.text[:260]) if 'ERR_' not in m.text and 'ReadPixels' not in m.text else 0)
        await g.goto('file:///home/claude/game/index.html',wait_until='domcontentloaded'); await g.wait_for_timeout(600)
        async def save(n):
            u=await g.evaluate("__c.toDataURL('image/jpeg',.9)"); open(n,'wb').write(base64.b64decode(u.split(',')[1])); await g.evaluate("()=>{__n=0;__x.fillRect(0,0,1920,1440)}")
        await g.evaluate('''()=>{window.HOLD=1;TST=1;run2={money:50,cv:1,...DONE,key:1,tr:3,sct:1,clue:{},q:{}};resume();
window.__c=document.createElement('canvas');__c.width=1920;__c.height=1440;window.__x=__c.getContext('2d');__x.imageSmoothingEnabled=false;window.__n=0;window.__p=()=>{render();__x.drawImage(cv,(__n%3)*640,(__n/3|0)*360,640,360);__n++};
window.adv=async(s,dt=.05)=>{for(let i=0;i<s/dt;i++){step(dt);await null;await null;await null;await null}};
window.dlgs=async(end,cap=60,shots=0)=>{for(let i=0;i<cap*4;i++){if(eval(end))return;if(dl){dl.done||dlgFull();console.log('  "'+dl.who+'" '+dl.text+(dl.opts?' ['+dl.opts.join('|')+']':''));if(shots)__p();dlgEnd(0);await adv(.05)}else await adv(.25)}console.log('STUCK',end,mode,scn)};}''')
        await g.evaluate('''async()=>{void go('out',path(17),17,PI/2-.25);await adv(1.2);console.log('on?',S.ff&&S.ff.on);await adv(1.5);__p();await adv(3.6);console.log('on',S.ff.on,S.ff.x,S.ff.z,S.fam);__p();await adv(1.5);__p();
let n=0;for(let i=0;i<900&&S.ff.n<1;i++){const q=S.ff;const a=atan2(q.x-pl.x,q.z-pl.z);pl.yaw+=angd(pl.yaw,a)*.2;K.KeyW=1;await adv(.05);if(i%110===60&&__n<8)__p();n=i}K.KeyW=0;console.log('steps',n,'pos',pl.x.toFixed(1),pl.z.toFixed(1),'n',S.ff.n,S.fw);await adv(1);__p();}''')
        await save('ff1.jpg')
        await g.evaluate('''async()=>{pl.x=41.6;pl.z=23.4;pl.yaw=atan2(44-pl.x,25-pl.z);pl.pitch=-.22;await adv(6);console.log('n',S.ff.n,S.ff.l.join());__p();
for(const[x,z,tx,tz]of[[42.3,22.7,43.1,23.5],[44.6,22.9,45.2,21.9],[44.0,24.0,42.85,24.75],[44.2,25.2,44.75,26.7]]){pl.x=x;pl.z=z;pl.yaw=atan2(tx-x,tz-z);pl.pitch=-.4;await adv(.2);console.log(near&&near.l());void near.f();await adv(1.2);__p();await dlgs("mode==='play'",20)}console.log('fam',S.fam,run2.fam)}''')
        await g.evaluate('''async()=>{pl.x=44;pl.z=21;pl.yaw=0;pl.pitch=-.3;await adv(.1);__p();void go('cab',0,2.1,PI);await adv(1.5);S.board=1;S.cab=1;pl.x=.6;pl.z=.4;pl.yaw=atan2(1.95-.6,-.32-.4);pl.pitch=-.35;await adv(.2);console.log(near&&near.l());__p();void near.f();await adv(1.2);__p();await adv(.8);__p()}''')
        await save('ff2.jpg')
        await g.evaluate('''async()=>{await dlgs("mode==='play'",30,1);console.log('tb',S.tb);S.pot=1;S.sct=3;save();pl.x=.6;pl.z=-.9;pl.yaw=PI/2;pl.pitch=-.05;await adv(.2);console.log(near&&near.l());void near.f();await dlgs("S.quiet&&dl&&/writes/.test(dl.text)",20);await dlgs("real.f===FC.rip&&real.lean<.1",40);await adv(1);__p();await dlgs("S.kn",60,1);await adv(1);__p();await adv(1.4);__p()}''')
        await save('ff3.jpg')
        await g.evaluate('''async()=>{for(let i=0;i<80&&mode!=='over';i++){await adv(.1);if([20,24,28,31,33,34,35,36].includes(i))__p()}console.log(mode,document.querySelector('#over p').textContent,document.querySelector('#again').textContent);document.querySelector('#again').click();await adv(2.5);console.log(mode,scn,pl.x,pl.z,S.pot,real.f===FC.blank);__p()}''')
        await save('ff4.jpg')
        await b.close()
asyncio.run(main())

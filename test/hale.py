import asyncio,base64
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
        g=await (await b.new_context(viewport={'width':1280,'height':720})).new_page()
        g.on('pageerror',lambda e:print('ERR',str(e)[:500])); g.on('console',lambda m:print('C',m.text[:330]) if 'ERR_' not in m.text and 'ReadPix' not in m.text else 0)
        await g.goto('file:///home/claude/game/index.html',wait_until='domcontentloaded'); await g.wait_for_timeout(600)
        u=await g.evaluate('''async()=>{window.HOLD=1;TST=1;const adv=async(s,dt=.05)=>{for(let i=0;i<s/dt;i++){step(dt);await null;await null;await null;await null}};
const c=document.createElement('canvas');c.width=1920;c.height=1080;const x=c.getContext('2d');let n=0;const put=()=>{render();x.drawImage(cv,(n%3)*640,(n/3|0)*360,640,360);n++};
const run_=async(want,cap=400,hook)=>{const w=[...want];for(let i=0;i<cap;i++){if(dl){await adv(.15);dl.done||dlgFull();if(hook)hook(dl.text);let k=0;if(dl.opts&&dl.opts.length>1){k=dl.opts.findIndex(o=>o.startsWith(w[0]));if(k<0){console.log('!!no',w[0],dl.opts.join('|'));k=0}else w.shift()}console.log('  '+(dl.who||'(me)')+': '+dl.text+(dl.opts?'  -> '+dl.opts[k]:''));dlgEnd(k);await adv(.05)}else{await adv(.15);if(mode==='play'&&i>6)return}}console.log('STUCK',mode,scn)};
const B={money:100,cv:1,met:1,hc:1,pen:1,br:1,cu:1,slept:1,btn:1,rul:1,osq:1,rz:1,ros:1,od:1,doc:1,cutr:1,cel:1,door:4,key:1,clue:{},q:{}};
run2={...B};resume();void go('dep',.2,1.6,PI);await adv(2);console.log('--- first visit');void depTalk();await run_(['The judge sold','I took his','I cheat','I\\'ll go']);console.log('sct',S.sct,'goal:',goal());
void go('cab',0,2.1,PI);await adv(2);put();pl.x=-.2;pl.z=-.4;pl.yaw=PI/2+.25;pl.pitch=-.3;await adv(.2);put();console.log('--- cabin');void board();await run_([]);void theReal();await run_([],400,t=>{if(/writes it down/.test(t)){put()}});console.log('cap',$('#cap').textContent);
void go('dep',.2,1.6,PI);await adv(2);console.log('--- back');void depTalk();await run_(['A man with no','I know, and','You were scared']);console.log('badge',S.badge,'sct',S.sct);
void go('sal',0,4.6,PI);await adv(2);const q=MP[4];Object.assign(cam,{x:q.x+1.6,y:.7,z:q.z+1.4,fov:52});Object.assign(cam,aim(cam,[q.x,.45,q.z]));put();ownFace(1);console.log('mud after potion',q.mud,q.shoes);ownFace(0);
console.log('--- sly');void go('cel',0,1.6,PI);await adv(2);S.wall=1;pl.x=0;pl.z=-9.3;pl.yaw=PI;await adv(.4);void cutTalk();await run_(['Show him','What\\'s a visage','That']);
return c.toDataURL('image/png')}''')
        open('hale.png','wb').write(base64.b64decode(u.split(',')[1])); await b.close()
asyncio.run(main())

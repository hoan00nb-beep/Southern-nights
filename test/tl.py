import asyncio,base64,sys
from playwright.async_api import async_playwright
JS='''async()=>{window.HOLD=1;TST=1;const adv=async(s,dt=.05)=>{for(let i=0;i<s/dt;i++){step(dt);await null;await null;await null;await null}};
const sheets=[];let c,x,n=9;const put=()=>{if(n>=9){c=document.createElement('canvas');c.width=1500;c.height=846;x=c.getContext('2d');sheets.push(c);n=0}render();x.drawImage(cv,(n%3)*500,(n/3|0)*282,500,282);x.fillStyle='#ff0';x.font='13px sans-serif';x.fillText((dl?dl.text:$('#cap').textContent).slice(0,70),(n%3)*500+6,(n/3|0)*282+14);n++};
const watch_=async(want,o={})=>{const w=[...want],ev=o.every||0;let t=0;for(let i=0;i<900;i++){if(dl){await adv(.3);dl.done||dlgFull();put();let k=0;if(dl.opts&&dl.opts.length>1){k=dl.opts.findIndex(o=>o.startsWith(w[0]));if(k<0){console.log('!!no',w[0],dl.opts.join('|'));k=0}else w.shift()}console.log('  '+(dl.who||'(me)')+': '+dl.text+(dl.opts?'  -> '+dl.opts[k]:''));dlgEnd(k);await adv(.05)}else{await adv(.15);t+=.15;if(ev&&t>=ev){t=0;put()}if((mode==='play'||mode==='over')&&i>6)return}}console.log('STUCK',mode,scn)};
const B={money:100,cv:1,met:1,hc:1,pen:1,br:1,cu:1,slept:1,btn:1,rul:1,osq:1,rz:1,ros:1,od:1,doc:1,cutr:1,cel:1,door:4,key:1,tr:3,sct:1,clue:{},q:{}};
PART
return sheets.map(c=>c.toDataURL('image/jpeg',.85))}'''
A='''run2={...B};resume();void go('town',0,12,0);await adv(3);console.log('goal',goal());pl.z=14.9;await adv(.2);console.log('gate',scn,$('#cap').textContent);await watch_([]);await adv(.3);
pl.x=11.8;pl.z=14.8;pl.yaw=PI/2;await adv(.3);pl.x=13.2;await adv(.3);console.log('near',near&&near.l());put();void stakeout();await watch_([],{every:1.3});put();console.log('cap',$('#cap').textContent,'tl',S.tl,mode,'goal',goal());
pl.x=0;pl.z=14.9;await adv(2.5);console.log(scn,mode,!!S.tail,MP[4].z);await adv(.3);put();
/* tail safely */let mn=99;for(let i=0;i<900&&!S.tail.done;i++){const q=S.tail;pl.z=Math.min(OZ-3,Math.max(pl.z,q.z-10));pl.x=path(pl.z);const a=atan2(MP[4].x-pl.x,MP[4].z-pl.z);pl.yaw=a;await adv(.1);if(i%50===20)put();if(mode!=='play'){console.log('CAUGHT',i);break}}
console.log('done',S.tail.done,$('#cap').textContent);pl.x=0;pl.z=OZ-1.6;pl.yaw=0;await adv(.3);console.log('near',near&&near.l());void nobCab();await adv(1.2);await watch_(['What are you doing?'],{every:1.6});console.log('cap',$('#cap').textContent,'tl',S.tl,'cab',S.cab);await adv(.5);put();console.log('near',near&&near.l(),goal());
void go('sal',0,4.6,PI);await adv(2);console.log('nobody back',!MP[4].hide,MP[4].x,MP[4].z,MP[4].pose);S.cab=1;pl.x=-6;pl.z=-1.4;void faceoff(MP[4]);await watch_(['No']);'''
Bp='''run2={...B};resume();S.tl=1;void go('out',0,.6,0);await adv(2.5);for(let i=0;i<200&&mode==='play';i++){pl.z+=.3;pl.x=path(pl.z);pl.yaw=atan2(MP[4].x-pl.x,MP[4].z-pl.z);await adv(.1);if(i%6===5)put()}console.log(mode);await watch_([],{every:.45});put();console.log(mode,$('#over p').textContent,$('#again').textContent);$('#again').onclick();await adv(3);console.log(scn,mode,!!S.tail,MP[4].z,MP[4].hr);put()'''
C='''run2={...B,sct:3,cab:1,badge:1,pot:1,tl:2,board:1};resume();void go('sal',0,4.6,PI);await adv(2);console.log('hid',MP[4].hide,goal());pl.x=-6;pl.z=-1.6;pl.yaw=-PI/2;await adv(.3);console.log(near&&near.l());
void go('out',0,OZ-2.2,0);await adv(2);console.log(near&&near.l(),goal());void nobCab();await adv(1.2);await watch_(['PICK','No.','It'],{every:1.4});await adv(.5);put();console.log(mode,scn,'sv',S.sv,'pot',S.pot,'rip',S.rip,'nc',S.nc);console.log(near&&near.l());void go('out',0,OZ-2.2,PI);await adv(2);void go('sal',0,4.6,PI);await adv(2);console.log('nob',MP[4].hide,MP[4].x,MP[4].z);pl.x=-6;pl.z=-1.6;await adv(.2);put();'''
T1='''run2={...B,sct:0,tr:0,key:0};resume();void go('sal',-3.8,4.6,PI);await adv(2);void wakeUp();await watch_(['I\\'ll guess'],{every:.9});put();console.log(mode,scn,'nm',S.nm,'hide',LM.hide,$('#cap').textContent,'|',goal());
void tully();await watch_([]);void chat(MP[4]);await watch_([]);put();void docTalk();await watch_([]);
void go('town',0,-11.2,0);await adv(2);put();pl.z=5;pl.pitch=-.25;await adv(.2);put();console.log(goal());pl.z=14.7;await adv(3);console.log(scn,goal());pl.pitch=-.2;put();
pl.z=26;pl.x=path(26);pl.yaw=-.7;await adv(.3);put();pl.x=-13;pl.z=swT(-13);pl.yaw=-PI/2+.1;await adv(2.5);put();console.log(goal());
const A0=0,A1=2.7;for(let a=.05;a<2.45;a+=.05){pl.x=SWX+cos(a)*(swR(a)+1.3);pl.z=SWZ+sin(a)*(swR(a)+1.3);pl.yaw=atan2(HEZ[0]-pl.x,HEZ[1]-pl.z);await adv(.5);if($('#cap').textContent)console.log(hypot(HEZ[0]-pl.x,HEZ[1]-pl.z).toFixed(1),$('#cap').textContent);if(Math.round(a*20)%6===0)put();if(mode!=='play'){console.log('INTERRUPT',mode);break}}
await adv(8);put();console.log('hn',S.hn,near&&near.l(),hypot(HEZ[0]-pl.x,HEZ[1]-pl.z));void hezBack();await watch_([],{every:.8});put();console.log(mode,'nm',S.nm,'rump',S.rump,$('#cap').textContent);
void go('sal',0,5.6,PI);await adv(1.5);for(let i=0;i<40&&mode!=='cut';i++)await adv(.1);await watch_([],{every:1.5});put();console.log(mode,'debt',S.debt,'hz',S.hz,'hole',S.hole,$('#cap').textContent)'''
T3='''run2={...B,nm:2,hz:2,rump:2,jn:2};resume();void go('room',.6,.4,PI-.5);await adv(2);void report();await watch_(['Ask who'],{every:.6});console.log(mode,$('#over p').textContent)'''
T4='''for(const x of[{},{badge:1},{badge:1,bs:1}]){run2={...B,nm:2,hz:2,rump:2,jn:2,...x};resume();void go('cel',0,1.6,PI);await adv(2);S.wall=1;pl.x=0;pl.z=-9.3;pl.yaw=PI;await adv(.4);void cutTalk();await watch_(['Who\\'s Mal'],{every:.6});console.log(mode,scn,S.quiet,$('#cap').textContent)}void go('cel',0,1.6,PI);await adv(2);S.wall=1;pl.x=0;pl.z=-9.3;await adv(.4);void cutTalk();await watch_(['Just']);console.log(mode)'''
T2='''run2={...B,nm:1};resume();void go('hall',0,-5.9,PI);await adv(2);console.log(near&&near.l(),goal());void near.f();await adv(2);await watch_([],{every:.8});put();console.log(mode,$('#over h1').textContent,$('#over p').textContent,$('#over .f').textContent);$('#again').onclick();await adv(2);console.log(scn,mode,S.nm,LM.hide)'''
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
        for nm,part in [('1',T1),('3',T3),('4',T4),('2',T2),('A',A),('B',Bp),('N',C.replace('PICK','Give it to Nobody')),('J',C.replace('PICK','Give it to the band'))]:
            if len(sys.argv)>1 and nm not in sys.argv[1]: continue
            print('=====',nm)
            g=await (await b.new_context(viewport={'width':1000,'height':564})).new_page()
            g.on('pageerror',lambda e:print('ERR',str(e)[:700])); g.on('console',lambda m:print('C',m.text[:330]) if 'ERR_' not in m.text and 'ReadPix' not in m.text else 0)
            await g.goto('file:///home/claude/game/index.html',wait_until='domcontentloaded'); await g.wait_for_timeout(500)
            u=await g.evaluate(JS.replace('PART',part))
            for i,q in enumerate(u): open(f'tl{nm}{i}.jpg','wb').write(base64.b64decode(q.split(',')[1]))
            print('sheets',len(u)); await g.close()
        await b.close()
asyncio.run(main())

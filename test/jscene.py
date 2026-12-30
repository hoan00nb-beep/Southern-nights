import asyncio,base64,json,sys
from playwright.async_api import async_playwright
F=sys.argv[1];WHICH=sys.argv[2]
PRE="""window.HOLD=1;TST=1;let hh=0;window.LG=[];window.ad=async s=>{for(let i=0;i<s/.05;i++){step(.05);for(let k=0;k<5;k++)await null;if(dl&&(hh+=.05)>.2){hh=0;LG.push(dl.text.slice(0,40));dlgFull();dlgEnd(0)}}};
window.GRID=(cols,rows)=>{const c=document.createElement('canvas');c.width=cols*640;c.height=rows*400;const x=c.getContext('2d');let n=0;return{shot(t,dk){const d0=dark;dark=d0*(dk||1.5);render();render();dark=d0;x.drawImage(cv,(n%cols)*640,(n/cols|0)*400,638,398);x.fillStyle='#ff0';x.fillText(t||'',(n%cols)*640+4,(n/cols|0)*400+12);n++},url:()=>c.toDataURL('image/jpeg',.88)}};
window.VIEW=(p,a,d,y,cy,fov)=>{const q={x:p.x+Math.sin(p.yaw+a)*d,y:cy,z:p.z+Math.cos(p.yaw+a)*d};Object.assign(cam,{...q,...aim(q,[p.x,y,p.z]),fov:fov||60,roll:0,sx:0,sy:0})};"""
SC={
'sal':"""async()=>{%s start();await ad(.5);if(typeof OPN!=='undefined'){}for(let i=0;i<40;i++)await ad(.5);const G=GRID(3,2);LG.push('scn '+scn+' mode '+mode+' rider '+[rider.x,rider.z,rider.pose,rider.hide].join());
 go('sal',0,1.6,PI);await ad(2.5);cut(1);const p=rider;p.hide=0;VIEW(p,0,2.4,1.25,1.5,60);G.shot('sitting, front');VIEW(p,.9,2.2,1.2,1.5,60);G.shot('3/4');VIEW(p,1.57,2.2,1.2,1.4,60);G.shot('side');VIEW(p,0,1.3,1.75,1.6,50);G.shot('face');VIEW(p,.5,1.4,.95,1.5,60);G.shot('hands on table');VIEW(p,2.6,2.2,1.2,1.6,60);G.shot('back');
 return JSON.stringify({LG,img:G.url()})}""",
'room':"""async()=>{%s run2={money:100,sleight:3,social:3,owed:0,q:{},dq:{},door:0,cv:1,hc:0,clue:{}};resume();await ad(1);go('room',-2,2.2,PI-.5);await ad(2.5);const G=GRID(3,2);const p=rider;LG.push('rider '+[p.x,p.z,p.pose,p.hide].join());render();G.shot('as you walk in',1.3);let d=0;meet().then(()=>d=1);for(let i=0;i<5;i++){await ad(i?4:2.5);G.shot('meet +'+i,1.3)}
 return JSON.stringify({LG,img:G.url()})}""",
'sit':"""async()=>{%s run2={money:100,sleight:3,social:3,owed:0,q:{},dq:{},door:0,cv:1,hc:0,clue:{}};resume();await ad(1);go('room',-2,2.2,PI-.5);await ad(2.5);cut(1);const G=GRID(3,2);const p=rider;await ad(1);VIEW(p,1.57,2.3,1.1,1.3,62);G.shot('sit side');VIEW(p,.7,2.3,1.1,1.3,62);G.shot('sit 3/4');VIEW(p,0,2.2,1.1,1.3,62);G.shot('sit front');
 p.aL=null;p.aR=null;p.hold=null;await ad(1);VIEW(p,.6,1.8,1.0,1.4,60);G.shot('no lantern, arms at rest');p.pose='stand';await ad(1.5);VIEW(p,1.2,2.6,1.3,1.5,66);G.shot('stood up');const a=reach(p,[p.x+.5,1.5,p.z+.6]);p.aR=[a[0],a[1],a[2],0,0,0,.3,0];await ad(1);VIEW(p,.3,2.4,1.4,1.5,66);G.shot('reach to a point '+JSON.stringify(p.hand.map(v=>+v.toFixed(2)))+' want '+[p.x+.5,1.5,p.z+.6].map(v=>+v.toFixed(2)));
 return JSON.stringify({LG,img:G.url()})}""",
'tbl':"""async()=>{%s start();for(let i=0;i<30;i++)await ad(.5);run++;tw.length=0;Object.assign(rider,{J:null,x:0,y:-.02,z:-3.42,yaw:PI,pose:'sit',walk:0,hold:null,aR:[.85,1,.1],aL:[.85,1,.1],hp:0,lean:0,smile:.1,hide:0});go('sal',0,1.6,PI);await ad(3);cut(1);const G=GRID(3,2),p=rider;LG.push(scn+' '+mode);
 const V=(x,y,z,tx,ty,tz,f)=>{const q={x,y,z};Object.assign(cam,{...q,...aim(q,[tx,ty,tz]),fov:f||60,roll:0,sx:0,sy:0})};
 V(0,1.5,-1.2,0,1.25,-3.4,60);G.shot('across the table');V(1.6,1.5,-2.2,0,1.2,-3.4,60);G.shot('3/4');V(2.2,1.3,-3.42,0,1.1,-3.42,60);G.shot('side');V(0,1.75,-2.3,0,1.85,-3.4,50);G.shot('face');p.smile=1;p.mo=1;await ad(.5);V(.5,1.45,-2.5,0,1.0,-3.3,60);G.shot('hands');p.aR=null;p.aL=null;await ad(1);V(1.2,1.5,-2.2,0,1.2,-3.4,60);G.shot('arms at rest (lap)');
 return JSON.stringify({LG,img:G.url()})}""",
'chk':"""async()=>{%s run2={money:100,sleight:3,social:3,owed:0,q:{},dq:{},door:0,cv:1,met:1,hc:1,pen:1,br:1,cu:1,slept:1,clue:{},btn:1,rul:1,osq:1,rz:1,od:1};resume();await ad(1);go('room',-2,2.2,PI-.5);await ad(2.5);cut(1);const G=GRID(4,2),p=rider;Object.assign(p,{x:.3,z:-.2,yaw:0,pose:'stand',J:null,smile:.9,mo:0,still:1});await ad(1);chuckle(p);
 for(let i=0;i<8;i++){await ad(i?.2:.15);VIEW(p,.25,1.0,2.28,2.1,45);G.shot('chuckle '+(0.15+i*.2).toFixed(2)+'s jo '+(p.jo||0).toFixed(2)+' hp '+p.hp.toFixed(2))}
 return JSON.stringify({LG,img:G.url()})}""",
'proud':"""async()=>{%s return '{}'}""",
}
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=await (await b.new_context(viewport={'width':956,'height':600})).new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)[:400]))
    await g.goto('file://'+F,wait_until='domcontentloaded');await g.wait_for_timeout(1500);await g.click('#skip')
    try:
        o=json.loads(await g.evaluate(SC[WHICH]%PRE));print(o.get('LG'));open('/tmp/jscene.jpg','wb').write(base64.b64decode(o['img'].split(',')[1]))
    except Exception as e:print('EXC',str(e)[:500])
    print('ERR',E[:5]);await b.close()
asyncio.run(main())

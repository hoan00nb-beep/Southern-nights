import asyncio,base64,json
from playwright.async_api import async_playwright
PRE="""async()=>{window.HOLD=1;TST=1;window.LGX=[];let hh=0;window.ad=async(s,stop)=>{for(let i=0;i<s/.05;i++){step(.05);for(let k=0;k<5;k++)await null;if(dl&&(hh+=.05)>.2){if(stop&&stop.test(dl.text)&&dl.done)return 1;hh=0;if(!(stop&&stop.test(dl.text))){LGX.push(dl.text);let c=0;if(dl.opts){c=dl.opts.indexOf('I quit');if(c<0)c=0}dlgFull();dlgEnd(c)}}}};
run2={money:100,sleight:3,social:3,owed:0,q:{},dq:{},door:0,cv:1,met:1,hc:1,pen:1,br:1,cu:1,slept:1,clue:{},btn:1,rul:1,osq:1,rz:1,od:1,doc:1,cutr:1,cel:1,door:4,key:1,tr:6,badge:1,bs:1,board:1,cab:1,pk:1,el:3,ev:7,jn:1,fin:1,fc:1,ros:1,sv:2};resume();go('room',-2,2.2,PI-.5).then(()=>report());
for(let i=0;i<200;i++){if(await ad(.5,/MERCY/))break}await ad(.6,/MERCY/);render();document.querySelectorAll('.scr').forEach(e=>e.style.display='none');return LGX.slice(-3).join(' | ')}"""
POST="""async()=>{const c=document.createElement('canvas');c.width=4*478;c.height=600;const x=c.getContext('2d');let n=0;dlgFull();dlgEnd(0);await ad(9.5);for(let i=0;i<8;i++){await ad(i<5?.33:.07);render();render();x.drawImage(cv,(n%4)*478,(n/4|0)*300,476,298);x.fillStyle='#fff';x.fillText('y'+cam.y.toFixed(2)+' fade'+document.querySelector('#fade').style.opacity,(n%4)*478+4,(n/4|0)*300+12);n++}await ad(6);return JSON.stringify({scn,mode,img:c.toDataURL('image/jpeg',.85)})}"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=await (await b.new_context(viewport={'width':956,'height':600})).new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)[:300]))
    await g.goto('file:///home/claude/game/index.html',wait_until='domcontentloaded');await g.wait_for_timeout(1200);await g.click('#skip')
    print(await g.evaluate(PRE));await g.screenshot(path='/tmp/mercy1.png')
    o=json.loads(await g.evaluate(POST));print(o['scn'],o['mode'],E);open('/tmp/mercy2.jpg','wb').write(base64.b64decode(o['img'].split(',')[1]));await b.close()
asyncio.run(main())

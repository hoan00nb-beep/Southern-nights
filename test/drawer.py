import asyncio,base64,json
from playwright.async_api import async_playwright
JS="""async()=>{window.HOLD=1;TST=1;let hh=0,LL=[],hold=0;const ad=async s=>{for(let i=0;i<s/.05;i++){step(.05);for(let k=0;k<5;k++)await null;if(dl&&(hh+=.05)>.2&&!hold){hh=0;LL.push(dl.text);dlgFull();dlgEnd(0)}}};
run2={money:100,sleight:3,social:3,owed:0,clue:{},q:{},dq:{},door:0,cv:1,met:1,hc:1,pen:1,br:1,cu:1};resume();await ad(1.5);
const c=document.createElement('canvas');c.width=4*478;c.height=600;const x=c.getContext('2d');let n=0;const shot=(t)=>{const d0=dark;dark*=1.6;render();render();dark=d0;x.drawImage(cv,(n%4)*478,(n/4|0)*300,476,298);x.fillStyle='#fff';x.fillText(t+' DRW '+DRW.toFixed(2)+' DJT '+DJT,(n%4)*478+4,(n/4|0)*300+12);n++};
{const p={x:-.3,y:1.25,z:-1.5};Object.assign(cam,{...p,...aim(p,[-1.1,.4,-2.7]),fov:50});shot('room view')}
let done=0;const p=diary();p.then(()=>done=1);await ad(1.6);shot('writing');for(let i=0;i<60&&!done&&n<5;i++){await ad(.1);if(DRW>.5&&DJT)shot('open, book on top')}
for(let i=0;i<60&&!done&&n<6;i++){await ad(.05);if(DRW>.9&&!DJT)shot('book in drawer')}
for(let i=0;i<200&&!done;i++)await ad(.1);await ad(.5);shot('after');
S.slept=1;S.btn=1;done=0;const q=diary();q.then(()=>done=1);for(let i=0;i<80&&!done&&n<7;i++){await ad(.05);if(DRW>.95&&DJT){await ad(.2);shot('reading')}}
for(let i=0;i<300&&!done;i++)await ad(.1);await ad(.5);shot('after read');
return JSON.stringify({LL,img:c.toDataURL('image/jpeg',.88)})}"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=await (await b.new_context(viewport={'width':956,'height':600})).new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)[:300]))
    await g.goto('file:///home/claude/game/index.html',wait_until='domcontentloaded');await g.wait_for_timeout(1200);await g.click('#skip')
    o=json.loads(await g.evaluate(JS));print(o['LL']);print('ERR',E);open('/tmp/drawer.jpg','wb').write(base64.b64decode(o['img'].split(',')[1]));await b.close()
asyncio.run(main())

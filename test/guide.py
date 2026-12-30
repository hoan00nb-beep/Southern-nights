import asyncio,base64
from playwright.async_api import async_playwright
JS="""async()=>{window.HOLD=1;TST=1;const O=[];const adv=async s=>{for(let i=0;i<s/.05;i++){step(.05);for(let k=0;k<4;k++)await null}};const C=3,c=document.createElement('canvas');c.width=C*560;c.height=3*315;const x=c.getContext('2d');let n=0;const put=()=>{cam.y=1.62;render();render();x.drawImage(cv,(n%C)*560,(n/C|0)*315,556,312);n++};
run2={money:100,cv:1,met:1,hc:1,pen:1,br:1,cu:1,slept:1,btn:1,rul:1,osq:1,rz:1,ros:1,od:1,doc:1,cutr:1,cel:1,door:4,clue:{},q:{},el:3,cat:1};resume();void go('town',-7.5,10.8,-1.1);await adv(2.2);put();O.push('start '+CAT.i+' '+CAT.x.toFixed(1)+','+CAT.z.toFixed(1)+' '+S.pk);
const path=[[-10.2,12.9],[-13.6,13.1],[-17.5,13.1],[-21.6,13.0],[-22,10.6]];for(const[X,Z]of path){let g=0;while(hypot(X-pl.x,Z-pl.z)>.2&&g++<200){pl.yaw=atan2(X-pl.x,Z-pl.z);K.KeyW=1;await adv(.05);K.KeyW=0}pl.yaw=atan2(CAT.x-pl.x,CAT.z-pl.z);await adv(.1);put();O.push('at '+pl.x.toFixed(1)+','+pl.z.toFixed(1)+' cat '+CAT.i+' '+CAT.x.toFixed(1)+','+CAT.z.toFixed(1)+' v'+CAT.v.toFixed(1))}
await adv(5);pl.yaw=atan2(CAT.x-pl.x,CAT.z-pl.z);await adv(.2);put();O.push('end '+CAT.x.toFixed(1)+','+CAT.z.toFixed(1)+' y'+CAT.y.toFixed(2)+' k'+CAT.k);pl.x=0;pl.z=8;await adv(14);O.push('back '+CAT.i+' '+CAT.x.toFixed(1)+','+CAT.z.toFixed(1));S.pk=1;await adv(60);O.push('after '+CAT.i+' '+CAT.x.toFixed(1)+','+CAT.z.toFixed(1));
S.cat=0;S.el=1;S.ud=0;S.pk=0;void undOpen();for(let i=0;i<500&&!(scn==='und');i++){await adv(.05);if(dl){dlgFull();dlgEnd(0)}}O.push('und '+scn+' cat '+CAT.i);return[O.join('\\n'),c.toDataURL('image/jpeg',.9)]}"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=await (await b.new_context(viewport={'width':1000,'height':562})).new_page();g.on('pageerror',lambda e:print('ERR',str(e)[:500]))
    await g.goto('file:///home/claude/game/index.html',wait_until='domcontentloaded');await g.wait_for_timeout(1500);r=await g.evaluate(JS);print(r[0]);open('G.jpg','wb').write(base64.b64decode(r[1].split(',')[1]));await b.close()
asyncio.run(main())

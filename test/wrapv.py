import asyncio,base64,json,sys
from playwright.async_api import async_playwright
F=sys.argv[1];OUT=sys.argv[2]
JS="""async()=>{window.HOLD=1;TST=1;let hh=0;const ad=async s=>{for(let i=0;i<s/.05;i++){step(.05);for(let k=0;k<5;k++)await null;if(dl&&(hh+=.05)>.2){hh=0;dlgFull();dlgEnd(0)}}};
run2={money:100,sleight:3,social:3,owed:0,q:{},dq:{},door:0,cv:1,met:1,hc:1,clue:{}};resume();await ad(1);go('bsh',.2,3.2,PI);await ad(2.5);cut(1);const p=osc;p.still=1;await ad(.5);render();
const c=document.createElement('canvas');c.width=3*640;c.height=400;const x=c.getContext('2d');let n=0;
for(const[a,d,fov]of[[.2,.55,40],[1.7,.5,40],[-1.2,.55,40]]){const h=p.handL,q={x:h[0]+Math.sin(p.yaw+a)*d,y:h[1]+.12,z:h[2]+Math.cos(p.yaw+a)*d};Object.assign(cam,{...q,...aim(q,h),fov,roll:0,sx:0,sy:0});const d0=dark;dark=d0*1.5;render();render();dark=d0;x.drawImage(cv,n*640,0,638,398);n++}
return c.toDataURL('image/jpeg',.9)}"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=await (await b.new_context(viewport={'width':956,'height':600})).new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)[:400]))
    await g.goto('file://'+F,wait_until='domcontentloaded');await g.wait_for_timeout(1500);await g.click('#skip')
    open(OUT,'wb').write(base64.b64decode((await g.evaluate(JS)).split(',')[1]));print('ERR',E[:3]);await b.close()
asyncio.run(main())

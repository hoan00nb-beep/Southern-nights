import asyncio,base64,json,sys
from playwright.async_api import async_playwright
F=sys.argv[1];OUT=sys.argv[2]
JS="""async()=>{window.HOLD=1;TST=1;const ad=async s=>{for(let i=0;i<s/.05;i++){step(.05);for(let k=0;k<5;k++)await null}};await ad(1);TI=2;TT=-1;await ad(1.5);const L=['mode '+mode+' scn '+scn+' h '+LM.h+' w '+LM.w];
const c=document.createElement('canvas');c.width=3*640;c.height=800;const x=c.getContext('2d');let n=0;const p=LM;
for(const[a,d,y,cy,fov]of[[1.57,1.7,.6,.8,50],[-1.57,1.7,.6,.8,50],[3.14,1.6,.6,1.0,50],[0,1.6,.6,1.0,50],[.8,1.2,.6,2.2,50],[2.4,1.6,.6,1.1,50]]){const q={x:p.x+Math.sin(p.yaw+a)*d,y:cy,z:p.z+Math.cos(p.yaw+a)*d};step(.05);Object.assign(cam,{...q,...aim(q,[p.x,y,p.z]),fov,roll:0,sx:0,sy:0});const d0=dark;dark=d0*1.6;render();render();dark=d0;x.drawImage(cv,(n%3)*640,(n/3|0)*400,638,398);n++}
return JSON.stringify({L,img:c.toDataURL('image/jpeg',.9)})}"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=await (await b.new_context(viewport={'width':956,'height':600})).new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)[:400]))
    await g.goto('file://'+F,wait_until='domcontentloaded');await g.wait_for_timeout(1500)
    o=json.loads(await g.evaluate(JS));print(o['L']);open(OUT,'wb').write(base64.b64decode(o['img'].split(',')[1]));print('ERR',E[:3]);await b.close()
asyncio.run(main())

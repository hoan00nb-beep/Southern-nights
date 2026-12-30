import asyncio,base64,json,sys
from playwright.async_api import async_playwright
F=sys.argv[1];OUT=sys.argv[2];POSES=json.loads(sys.argv[3]) if len(sys.argv)>3 else [None]
JS="""async(POSES)=>{window.HOLD=1;TST=1;let hh=0;const ad=async s=>{for(let i=0;i<s/.05;i++){step(.05);for(let k=0;k<5;k++)await null}};
run2={money:100,sleight:3,social:3,owed:0,q:{},dq:{},door:0,cv:1,met:1,hc:1,pen:1,br:1,cu:1,slept:1,clue:{},btn:1,rul:1,osq:1,rz:1,ros:1,od:1,key:1};resume();await ad(1);go('dep',-1.1,2.5,PI);await ad(2.5);cut(1);const p=MP[3];
const c=document.createElement('canvas');c.width=POSES.length*2*480;c.height=360;const x=c.getContext('2d');let n=0;
for(const P of POSES){if(P){p.aR=P[0];p.aL=P[1]}await ad(1.2);for(const[a,d]of[[.15,2.0],[1.2,1.9]]){const q={x:p.x+Math.sin(p.yaw+a)*d,y:1.3,z:p.z+Math.cos(p.yaw+a)*d};Object.assign(cam,{...q,...aim(q,[p.x,1.0,p.z]),fov:50,roll:0,sx:0,sy:0});const d0=dark;dark=d0*1.5;render();render();dark=d0;x.drawImage(cv,n*480,0,478,358);n++}}
return c.toDataURL('image/jpeg',.9)}"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=await (await b.new_context(viewport={'width':956,'height':600})).new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)[:400]))
    await g.goto('file://'+F,wait_until='domcontentloaded');await g.wait_for_timeout(1500);await g.click('#skip')
    open(OUT,'wb').write(base64.b64decode((await g.evaluate(JS,POSES)).split(',')[1]));print('ERR',E[:3]);await b.close()
asyncio.run(main())

import asyncio,base64,sys
from playwright.async_api import async_playwright
N,DT,OUT,ZM=int(sys.argv[1]),float(sys.argv[2]),sys.argv[3],int(sys.argv[4]);VW,VH=map(int,(sys.argv[5] if len(sys.argv)>5 else '1000x564').split('x'));FROM=sys.argv[6] if len(sys.argv)>6 else 'j1'
JS="""async([N,DT,ZM,FROM])=>{window.HOLD=1;TST=1;const tall=innerHeight>innerWidth,C=tall?6:4,W=tall?300:500,H=tall?600:282;const c=document.createElement('canvas');c.width=C*W;c.height=Math.ceil(N/C)*H;const x=c.getContext('2d');x.imageSmoothingEnabled=false;
const ad=async s=>{for(let i=0;i<s/.05;i++){step(.05);for(let k=0;k<6;k++)await null}};
run2={money:100,cv:1,met:1,hc:1,pen:1,br:1,cu:1,slept:1,btn:1,rul:1,osq:1,rz:1,ros:1,od:1,doc:1,cutr:1,cel:1,door:4,el:3,clue:{},q:{}};resume();await ad(1);void go('town',-21.5,8.5,PI/2);await ad(3);void peek();let i=0;while(!(S.lb&&(FROM==='j1'?S.lb.j===1:S.lb.p>0))&&i++<900){await ad(.05);if(i%3===0)render()}
for(let n=0;n<N;n++){render();render();if(ZM&&kell.grip&&S.lb){const f0=cam.fov,y=cam.yaw,p=cam.pitch;Object.assign(cam,aim(cam,kell.grip));cam.fov=ZM;render();x.drawImage(cv,(n%C)*W,(n/C|0)*H,W-2,H-2);cam.fov=f0;cam.yaw=y;cam.pitch=p}else x.drawImage(cv,(n%C)*W,(n/C|0)*H,W-2,H-2);for(let q=0;q<DT/.05-1e-6;q++){await ad(.05);render()}}
return c.toDataURL('image/jpeg',.9)}"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=await (await b.new_context(viewport={'width':VW,'height':VH})).new_page();g.on('pageerror',lambda e:print('ERR',str(e)[:900]))
    await g.goto('file:///home/claude/game/index.html',wait_until='domcontentloaded');await g.wait_for_timeout(1200)
    open(OUT,'wb').write(base64.b64decode((await g.evaluate(JS,[N,DT,ZM,FROM])).split(',')[1]));await b.close()
asyncio.run(main())

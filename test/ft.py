import asyncio,base64,sys
from playwright.async_api import async_playwright
JS="""async()=>{window.HOLD=1;TST=1;const C=8,W=240,H=170,c=document.createElement('canvas');c.width=C*W;c.height=6*H;const x=c.getContext('2d');let n=0;
run2={money:100,cv:1,met:1,hc:1,pen:1,br:1,cu:1,slept:1,btn:1,rul:1,osq:1,rz:1,ros:1,od:1,doc:1,cutr:1,cel:1,door:4,clue:{},q:{},tl:2};resume();for(let i=0;i<30;i++){step(.05);await null}mode='cut';hud();
for(const kind of['back','face','wolf']){const m=MP[3];Object.assign(m,{J:null,hide:0,x:0,z:5,y:0,yaw:PI/2,pose:'stand',aR:null,aL:null,look:null,lean:0,hp:0,hr:0,hy:0,fl:null,stare:0});S.tw=0;S.te=1;osc.hide=1;MP[4].hide=1;S.yo=0;ROU=null;const old=MP[4];let P=m;if(kind==='wolf'){ROU={x:0,y:0,z:5,yaw:PI/2,lean:.1,R:[.5,.6,.2],L:[.5,.6,.2],jaw:.3,hp:0,hy:0,hr:0};P=ROU}
DRW=()=>kind==='wolf'?0:person(m);let done=0;void fall(P,kind==='wolf'?'face':kind,{H:kind==='wolf'?1.16:undefined}).then(()=>done=1);let k=0;while(k<16){for(let q=0;q<3;q++){step(1/60*2.2);for(let j=0;j<4;j++)await null}
Object.assign(cam,{x:0,y:.9,z:8.4,fov:42,roll:0,sx:0,sy:0},aim({x:0,y:.9,z:8.4},[0,.75,5]));dark=1.6;render();dark=1;x.drawImage(cv,(n%C)*W,(n/C|0)*H,W-2,H-2);n++;k++}ROU=null}
return c.toDataURL('image/jpeg',.92)}"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=await (await b.new_context(viewport={'width':720,'height':510})).new_page();g.on('pageerror',lambda e:print('ERR',str(e)[:700]))
    t=open('/home/claude/game/index.html').read().replace("function yardDraw(){","let DRW=null;function yardDraw(){if(DRW)DRW();",1);open('/home/claude/game/_t.html','w').write(t)
    await g.goto('file:///home/claude/game/_t.html',wait_until='domcontentloaded');await g.wait_for_timeout(1000)
    open('Ff.jpg','wb').write(base64.b64decode((await g.evaluate(JS)).split(',')[1]));await b.close()
asyncio.run(main())

import asyncio,sys
from playwright.async_api import async_playwright
JS="""async()=>{window.HOLD=1;TST=1;window.adv=async s=>{for(let i=0;i<s/.05;i++){step(.05);await null;await null;await null}};run2={money:100,cv:1,met:1,hc:1,pen:1,br:1,cu:1,slept:1,btn:1,rul:1,osq:1,rz:1,ros:1,od:1,doc:1,cutr:1,cel:1,door:4,clue:{},q:{},tl:2};resume();void go('SC',0,0,0);await adv(3);}"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=await (await b.new_context(viewport={'width':1000,'height':564})).new_page()
    g.on('pageerror',lambda e:print('ERR',str(e)[:500])); g.on('console',lambda m:print('C',m.text[:200]) if m.type=='error' and 'ERR_' not in m.text else 0)
    await g.goto('file:///home/claude/game/index.html',wait_until='domcontentloaded'); await g.wait_for_timeout(400)
    await g.evaluate(JS.replace('SC','town'))
    u=await g.evaluate("""async()=>{const c=document.createElement('canvas');c.width=1600;c.height=1360;const x=c.getContext('2d');let n=0;const shot=(cx,cy,cz,a,f)=>{Object.assign(cam,{x:cx,y:cy,z:cz,roll:0,sx:0,sy:0,fov:f});Object.assign(cam,aim(cam,a));mode='cut';dark=1.5;render();dark=1;x.drawImage(cv,(n%2)*800,(n/2|0)*451,800,451);n++};
    const nr=[.5,.6,.2];ROU={x:15.1,z:17.5,y:0,yaw:PI/2,lean:.2,R:[.5,.6,.2],L:[.5,.6,.2],jaw:0,hp:.1,hy:0,hr:0};S.yo=0;
    shot(18.6,1.5,17.9,[15.1,1.15,17.5],50);
    ROU.jaw=.9;shot(16.7,1.75,17.0,[15.3,1.78,17.5],36);ROU.jaw=0;shot(16.9,1.85,18.2,[15.35,1.8,17.5],32);shot(15.5,1.8,19.2,[15.35,1.75,17.5],38);
    ROU.jaw=1.2;ROU.lean=.35;ROU.R=[1.6,.25,-.1];ROU.L=[1.5,.3,.15];shot(17.6,1.6,17.6,[15.4,1.55,17.5],52);
    crouch(1);ROU.jaw=0;shot(18.4,1.3,16.4,[15.4,.8,17.5],48);return c.toDataURL('image/jpeg',.9)}""")
    import base64; open('wolf.jpg','wb').write(base64.b64decode(u.split(',')[1]))
    await b.close()
asyncio.run(main())

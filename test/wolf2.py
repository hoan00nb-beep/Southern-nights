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
    const o=[0,6];ROU.x=0;ROU.z=6;shot(.3,1.5,9.6,[0,1.1,6],46);for(let i=0;i<14;i++){ROU.x+=.07;render()}shot(ROU.x+.3,1.5,9.6,[ROU.x,1.1,6],46);ROU.x=0;ROU.lean=.35;for(let i=0;i<12;i++)render();shot(-2.6,1.7,8.2,[0,1.1,6],46);shot(2.9,1.6,6.6,[0,1.2,6],46);shot(1.6,2.05,6.7,[.2,1.95,6],38);crouch(1);ROU.jaw=.5;shot(1.6,1.4,9.0,[.2,.8,6],46);return c.toDataURL('image/jpeg',.9)}""")
    import base64; open('wolf.jpg','wb').write(base64.b64decode(u.split(',')[1]))
    await b.close()
asyncio.run(main())

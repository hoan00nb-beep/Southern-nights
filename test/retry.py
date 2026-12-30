import asyncio
from playwright.async_api import async_playwright
JS="""async()=>{window.HOLD=1;const ad=async s=>{for(let i=0;i<s/.05;i++){step(.05);for(let k=0;k<5;k++)await null;if(dl&&(ad.h=(ad.h||0)+.05)>.4){ad.h=0;dlgFull();dlgEnd(0)}}};const o=[];
run2={money:100,cv:1,met:1,hc:1,pen:1,br:1,cu:1,slept:1,btn:1,rul:1,osq:1,rz:1,ros:1,od:1,doc:1,cutr:1,cel:1,door:4,clue:{},q:{},sv:0,rump:2,jn:1,debt:1,board:1,cab:1,ev:0,tl:2,pot:2,rip:1,fam:15,hp:1};TST=1;resume();await ad(1);void clrNob();await ad(25);o.push(mode,S.chase,S.clr,scn);await ad(12);o.push(mode,$('#again').textContent);$('#again').click();await ad(4);o.push(mode,scn,S.clr,'nob hidden',MP[4].hide,MP[4].x.toFixed(1));for(let i=0;i<60&&!(S.chase&&mode==='play');i++)await ad(.5);o.push(mode,S.chase);
pl.x=0;pl.z=-1.2;await ad(45);o.push(mode,scn,S.conf,S.rip,S.clr,S.chase);void go('out',0,.6,0);await ad(2);o.push(scn,mode,JSON.stringify(S.ff&&S.ff.on));void go('cab',0,2.1,PI);await ad(2);o.push(scn,mode,S.nc);return o.join(' | ')}"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=await (await b.new_context(viewport={'width':300,'height':200})).new_page();g.on('pageerror',lambda e:print('ERR',str(e)[:500]))
    await g.goto('file:///home/claude/game/index.html',wait_until='domcontentloaded');await g.wait_for_timeout(1200)
    print(await g.evaluate(JS));await b.close()
asyncio.run(main())

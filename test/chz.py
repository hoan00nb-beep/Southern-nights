import asyncio,sys
from playwright.async_api import async_playwright
JS="""async([how])=>{window.HOLD=1;TST=1;const ad=async s=>{for(let i=0;i<s/.05;i++){step(.05);for(let k=0;k<5;k++)await null;if(dl&&(ad.h=(ad.h||0)+.05)>.8){ad.h=0;dlgFull();dlgEnd(0)}}};
run2={money:100,cv:1,met:1,hc:1,pen:1,br:1,cu:1,slept:1,btn:1,rul:1,osq:1,rz:1,ros:1,od:1,doc:1,cutr:1,cel:1,door:4,clue:{},q:{},sv:0,rump:2,jn:1,debt:1,board:1,cab:1,ev:0,tl:2};resume();await ad(1);void go('cab',0,2.1,PI);await ad(1.6);cut(1);void startChase(how[0]==='c'?1:0);let t=0,mn=99,log=[];
for(;t<60;t+=.05){await ad(.05);if(mode==='play'&&S.chase){const z=pl.z;K.KeyW=1;pl.yaw=how[0]==='c'&&pl.x>5?atan2(-2.5,fz(pl.x-2.5)-z):atan2(path(z-2)-pl.x,-2);if(how==='cwrong'&&pl.x<4)pl.yaw=0;if(how==='coff'&&pl.x<30)pl.yaw=0;if(how==='cstop'&&pl.x<25)K.KeyW=0;if(how==='cwob')pl.yaw+=Math.sin(t*2)*.7;
if(how==='off'&&z<36)pl.yaw=-PI/2;if(how==='stop'&&z<30)K.KeyW=0;if(how==='back'&&(z<30||S.bk9)){S.bk9=1;pl.yaw=0}if(how==='straight')pl.yaw=PI;if(how==='wobble')pl.yaw+=Math.sin(t*2)*.7;if(how==='sprint')RUN.tg=2.5;const d=hypot(MP[4].x-pl.x,MP[4].z-pl.z);if(S.go2)mn=min(mn,d)}
if(mode==='over'||scn==='town')break}
return [how,t.toFixed(1),scn,mode,'z',pl.z.toFixed(1),'x',pl.x.toFixed(1),'closest',mn.toFixed(2),$('#over h1')?.textContent].join(' ')}"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    for h in sys.argv[1:]:
      g=await (await b.new_context(viewport={'width':300,'height':200})).new_page();g.on('pageerror',lambda e:print('ERR',str(e)[:500]))
      await g.goto('file:///home/claude/game/index.html',wait_until='domcontentloaded');await g.wait_for_timeout(1200)
      print(await g.evaluate(JS,[h]),flush=True);await g.close()
    await b.close()
asyncio.run(main())

import asyncio
from playwright.async_api import async_playwright
JS="""async(at)=>{window.HOLD=1;TST=1;const out=[];const ad=async s=>{for(let i=0;i<s/.05;i++){step(.05);for(let k=0;k<5;k++)await null;if(dl){dlgFull();dlgEnd(0)}}};
run2={money:100,cv:1,met:1,hc:1,slept:1,btn:1,rul:1,osq:1,rz:1,ros:1,od:1,doc:1,cutr:1,cel:1,door:4,el:1,clue:{},q:{}};resume();await ad(2);void go('mor',0,5.35,PI);await ad(2.5);
const P=()=>MO.a.join('/')+' ('+UT.x.toFixed(1)+','+UT.z.toFixed(1)+') d='+hypot(UT.x-pl.x,UT.z-pl.z).toFixed(1);out.push('start '+P());pl.x=at[0];pl.z=at[1];
for(let i=1;i<=6;i++){if(mode!=='play'||scn!=='mor')break;strike();let t=0;await ad(.2);while((MO.lit>0||MO.mv)&&mode==='play'&&t++<200)await ad(.1);out.push('match '+i+' -> '+P()+' took '+(t/10).toFixed(1)+' mode '+mode)}return out.join('\\n')}"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    for at in [[0,5.0],[0,1],[-2.2,3]]:
      g=await b.new_page();g.on('pageerror',lambda e:print('ERR',str(e)[:500]))
      await g.goto('file:///home/claude/game/index.html',wait_until='domcontentloaded');await g.wait_for_timeout(700);print(at);print(await g.evaluate(JS,at));await g.close()
    await b.close()
asyncio.run(main())

import asyncio
from playwright.async_api import async_playwright
JS="""async()=>{window.HOLD=1;TST=1;const o=[];let last='';const ad=async s=>{for(let i=0;i<s/.05;i++){step(.05);for(let k=0;k<5;k++)await null;const c=$('#cap');if(c.style.opacity==1&&c.textContent&&c.textContent!==last){last=c.textContent;o.push('   ['+scn+' '+T.toFixed(0)+'s] '+last)}T+=.05;if(dl){dlgFull();dlgEnd(0)}}};let T=0;
for(const jl of ['doc','dep','vis','']){run2={money:100,cv:1,met:1,hc:1,pen:1,br:1,cu:1,slept:1,btn:1,rul:1,osq:1,rz:1,ros:1,od:1,doc:1,cutr:1,cel:1,door:4,clue:{},q:{},el:3,cat:1,pk:1,ev:1,key:1};T=0;last='';resume();await ad(1);S.ev=1;S.jl=jl;o.push('watching '+(jl||'nothing'));void go('sal',0,3,PI);await ad(6);void go('town',0,-9,0);await ad(75);void go('lob',0,3,PI);await ad(40);void go('my',.9,1.6,PI);await ad(8);o.push('   journal: '+JR[1][2]()[0]+' | jl '+S.jl+' ev '+S.ev)}return o.join('\\n')}"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=await (await b.new_context(viewport={'width':300,'height':200})).new_page();g.on('pageerror',lambda e:print('ERR',str(e)[:500]))
    await g.goto('file:///home/claude/game/index.html',wait_until='domcontentloaded');await g.wait_for_timeout(1200)
    print(await g.evaluate(JS));await b.close()
asyncio.run(main())

import asyncio
from playwright.async_api import async_playwright
JS="""async()=>{window.HOLD=1;TST=1;const out=[];const ad=async s=>{for(let i=0;i<s/.05;i++){step(.05);render();for(let k=0;k<4;k++)await null;if(dl){dlgFull();dlgEnd(0)}}};
const D={...DONE};const V={job:{},met:{met:1},night:{...NIGHT},razor:{...NIGHT,btn:1,rul:1,osq:1,rz:1},elixir:{...D,doc:1,cutr:1,cel:1,door:4,el:2,cat:1},stake:{...D,key:1,tr:3,sct:1},burned:{...D,conf:1,cab:1,board:1,rip:2},last:{...D,fin:1}};
for(const k in V){run2={money:100,cv:1,clue:{},q:{},dq:{},...V[k]};resume();await ad(1.5);pl.x=0;pl.z=14.2;pl.yaw=0;for(let i=0;i<30&&scn==='town';i++){pl.z+=.1;await ad(.1)}await ad(3);const a=scn,c1=$('#cap').textContent,g=goal();pl.x=path(47);pl.z=47;await ad(1);const u=USE.out.filter(q=>hypot((q.x)-pl.x,(q.z)-pl.z)<4&&(!q.on||q.on())).map(q=>q.l());if(a==='out'){pl.x=0;pl.z=-1.2;await ad(3)}out.push(k+': '+a+' | '+c1+' | '+g+' | cabin: '+u+' | back: '+scn+' z'+pl.z.toFixed(1));run++;tw.length=0}
return out.join('\\n')}"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=await (await b.new_context(viewport={'width':300,'height':200})).new_page();g.on('pageerror',lambda e:print('ERR',str(e)[:500]))
    await g.goto('file:///home/claude/game/index.html',wait_until='domcontentloaded');await g.wait_for_timeout(1000);print(await g.evaluate(JS));await b.close()
asyncio.run(main())

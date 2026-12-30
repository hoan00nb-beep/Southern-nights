import asyncio
from playwright.async_api import async_playwright
JS="""async(o)=>{window.HOLD=1;TST=1;const out=[];let T=0;const ad=async s=>{for(let i=0;i<s/.05;i++){step(.05);T+=.05;for(let k=0;k<5;k++)await null;if(dl){dlgFull();dlgEnd(0)}const c=$('#cap').textContent;if(c&&c!==window._c){window._c=c;out.push(T.toFixed(1)+' cap: '+c)}}};
run2={money:100,cv:1,met:1,hc:1,slept:1,btn:1,rul:1,osq:1,rz:1,ros:1,od:1,doc:1,cutr:1,cel:1,door:4,el:1,clue:{},q:{}};resume();await ad(2);void go('und',0,2.3,PI);await ad(2);void go('mor',0,5.35,PI);await ad(2.5);
if(o.got)MO.got=1;MO.left=o.left;MO.lit=MO.L0=o.lit;out.push('start '+scn+' left '+MO.left);T=0;
const at=o.at;let run=0;for(let i=0;i<260;i++){pl.x=at[0];pl.z=at[1]+(o.move?((i%40)/40)*2-1:0);pl.yaw=o.yaw??PI;if(mode==='play'){morUse();const n=near&&near.l();if(n!==window._n){window._n=n;out.push(T.toFixed(1)+' prompt '+n)}if(n&&/Strike/.test(n)){near.f()}}await ad(.1);if(mode==='over'){out.push(T.toFixed(1)+' OVER '+$('#over p').textContent+' | '+$('#again').textContent);break}}
out.push('end mode '+mode+' '+scn);if(mode==='over'){$('#again').click();await ad(3);out.push('again: '+scn+' '+mode+' el'+S.el+' at '+pl.x.toFixed(1)+','+pl.z.toFixed(1)+' matches '+MO.left);}return out.join('\\n')}"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    for o in [{'left':0,'lit':.6,'at':[0,5.6],'yaw':0},{'left':0,'lit':.6,'at':[0,5.6],'yaw':0,'got':1}]:
      g=await (await b.new_context(viewport={'width':390,'height':780},has_touch=True)).new_page();g.on('pageerror',lambda e:print('ERR',str(e)[:500]))
      await g.goto('file:///home/claude/game/index.html',wait_until='domcontentloaded');await g.wait_for_timeout(700)
      print(o);print(await g.evaluate(JS,o));await g.close()
    await b.close()
asyncio.run(main())

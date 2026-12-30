import asyncio
from playwright.async_api import async_playwright
JS="""()=>{window.HOLD=1;const o=[];const B=()=>Array.from({length:17},()=>({pressed:false,value:0}));const G={connected:true,mapping:'standard',axes:[0,0,0,0],buttons:B(),index:0};navigator.getGamepads=()=>[G];const t=(n,f)=>{for(let i=0;i<n;i++){f&&f(i);padTick(1/60)}};
const go=(id,btn,open)=>{open();G.axes[1]=0;t(3);const e=$(id),a=e.scrollTop;G.axes[1]=1;t(40);const b=e.scrollTop;t(600);const m=e.scrollTop;G.axes[1]=-1;t(700);const c=e.scrollTop;G.axes[1]=0;t(2);o.push([id,a|0,b|0,m|0,e.scrollHeight-e.clientHeight,c|0,PAD.f&&(PAD.f.id||PAD.f.textContent.slice(0,20))]);if(btn)$(btn).click()};
padOn(1);go('#achs','#aback',()=>openAch('#title'));go('#credits','#crb',()=>$('#cred').click());openMenu(1);go('#pause',null,()=>{});G.buttons[13].pressed=true;t(2);G.buttons[13].pressed=false;t(2);o.push(PAD.f&&(PAD.f.id||PAD.f.textContent.slice(0,20)));go('#keys','#kback',()=>keyOpen());shutMenu();return JSON.stringify(o)}"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=await (await b.new_context(viewport={'width':1000,'height':500})).new_page();g.on('pageerror',lambda e:print('ERR',str(e)[:500]))
    await g.goto('file:///home/claude/game/index.html',wait_until='domcontentloaded');await g.wait_for_timeout(1000);print(await g.evaluate(JS));await b.close()
asyncio.run(main())

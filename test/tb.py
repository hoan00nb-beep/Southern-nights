import asyncio
from playwright.async_api import async_playwright
JS="""async()=>{window.HOLD=1;TST=1;const ad=async s=>{for(let i=0;i<s/.05;i++){step(.05);for(let k=0;k<5;k++)await null;if(dl){dlgFull();dlgEnd(0)}}};const o=[];
for(const ch of [0,1]){if(ch){run2={money:100,cv:1,met:1,clue:{},q:{},door:4,cutr:1};resume();await ad(1);void go('sal',2.6,3.6,PI);await ad(2)}else{start();S.seen=1;void enter();await ad(14)}
for(let r=0;r<11;r++){S.mi=r;S.mark=null;tw.length=0;for(const m of MP)if(!m.hide||!ch)goHome(m);if(ch)MP[3].hide=1;run++;S.money=100;void table();await ad(3.5);o.push((ch?'later ':'first ')+r+' '+(S.mark&&S.mark.name));}
o.push('Nobody at '+MP[4].x.toFixed(1)+' hidden '+MP[4].hide);run++;tw.length=0}return o.join('\\n')}"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=await (await b.new_context(viewport={'width':300,'height':200})).new_page();g.on('pageerror',lambda e:print('ERR',str(e)[:500]))
    await g.goto('file:///home/claude/game/index.html',wait_until='domcontentloaded');await g.wait_for_timeout(1200)
    print(await g.evaluate(JS));await b.close()
asyncio.run(main())

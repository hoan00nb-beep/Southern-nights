import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
        g=await (await b.new_context(viewport={'width':1280,'height':720})).new_page()
        g.on('pageerror',lambda e:print('ERR',str(e)[:500])); g.on('console',lambda m:print('C',m.text[:260]) if 'ERR_' not in m.text and 'ReadPix' not in m.text else 0)
        await g.goto('file:///home/claude/game/index.html',wait_until='domcontentloaded'); await g.wait_for_timeout(600)
        await g.evaluate('''async()=>{window.HOLD=1;TST=1;const adv=async(s,dt=.05)=>{for(let i=0;i<s/dt;i++){step(dt);await null;await null;await null;await null}};
for(const o of[{},{rip:2,cab:1,board:1,pot:2}]){console.log('---',JSON.stringify(o));run2={money:100,cv:1,...DONE,doc:1,cutr:1,cel:1,door:4,clue:{},q:{},...o};resume();void go('sal',0,4.6,PI);await adv(2);S.rump=2;S.jn=1;cut(1);void ripped(MP[4]);let k=0;for(let i=0;i<500&&k<16;i++){if(dl){await adv(.15);dl.done||dlgFull();console.log('  '+(dl.who||'(me)')+': '+dl.text);dlgEnd(0);k=0;await adv(.05)}else{await adv(.2);if(mode==='play')k++}}console.log(mode,'debt',S.debt,'goal',goal())}}''')
        await b.close()
asyncio.run(main())

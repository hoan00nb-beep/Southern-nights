import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
        g=await (await b.new_context(viewport={'width':1280,'height':720})).new_page()
        g.on('pageerror',lambda e:print('ERR',str(e)[:500])); g.on('console',lambda m:print('C',m.text[:200]) if 'ERR_' not in m.text else 0)
        await g.goto('file:///home/claude/game/index.html',wait_until='domcontentloaded'); await g.wait_for_timeout(600)
        await g.evaluate('''()=>{window.HOLD=1;TST=1;window.adv=async(s,dt=.05)=>{for(let i=0;i<s/dt;i++){step(dt);await null;await null;await null;await null}};
window.__d=async()=>{for(let i=0;i<60;i++){if(dl){await adv(.2);dl.done||dlgFull();console.log('  "'+dl.who+'" '+dl.text);dlgEnd(0);await adv(.05);return}await adv(.25)}console.log('NODLG')};
window.talkP=async n=>{for(let k=0;k<n;k++){const m=MP[1];void chat(m);await adv(.5);while(mode==='cut'){if(dl)await __d();else await adv(.1)}console.log('cap:',$('#cap').textContent,'jk',S.jk)}}}''')
        await g.evaluate('''async()=>{console.log('chapter 1');start();S.seen=1;void enter();for(let i=0;i<60&&mode!=='play';i++){if(dl)await __d();else await adv(.2)}await talkP(3);
console.log('chapter 2');run2={money:50,cv:1,...DONE,clue:{},q:{}};resume();void go('sal',0,4.6,PI);await adv(2);await talkP(2);console.log('saved',run2.jk);console.log('social 5, clue still there');S.social=5;await talkP(1)}''')
        await b.close()
asyncio.run(main())

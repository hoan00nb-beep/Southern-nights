import asyncio
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=await (await b.new_context(viewport={'width':390,'height':780},has_touch=True)).new_page();g.on('pageerror',lambda e:print('ERR',str(e)[:700]))
    await g.goto('file:///home/claude/game/index.html',wait_until='domcontentloaded');await g.wait_for_timeout(1000)
    print(await g.evaluate("""async()=>{window.HOLD=1;TST=1;const o=[];const ad=async(s,c)=>{for(let i=0;i<s/.05;i++){step(.05);for(let k=0;k<6;k++)await null;if(dl){dlgFull();o.push($('#dlg h2').textContent+': '+dl.text);dlgEnd(0)}if(c&&c())return}};start();S.seen=1;S.go=1;await ad(1);void enter();await ad(40,()=>mode==='play');for(let k=0;k<3;k++){void talkRider();await ad(4)}S.money=100;hud();o.push($('#hud').textContent);void talkRider();await ad(40,()=>S.ch2);await ad(3);o.push(mode,S.ch2,$('#hud').textContent,$('#cap').textContent);void go('room',-2,2.2,PI-.5).then(()=>meet());await ad(40,()=>S.met);await ad(2);openJour();o.push($('#jin').textContent);return o.join('\\n')}"""));await b.close()
asyncio.run(main())

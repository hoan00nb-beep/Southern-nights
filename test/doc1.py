import asyncio,json
from playwright.async_api import async_playwright
JS="""async()=>{window.HOLD=1;TST=1;let hh=0,LL=[];const ad=async s=>{for(let i=0;i<s/.05;i++){step(.05);for(let k=0;k<5;k++)await null;if(dl&&(hh+=.05)>.2){hh=0;LL.push((dl.who||'me')+': '+dl.text+(dl.opts?' ['+dl.opts.join(' / ')+']':''));let c=0;if(dl.opts){c=dl.opts.indexOf('Thanks, Doc');if(c<0)c=0}dlgFull();dlgEnd(c)}}};
run2={money:100,sleight:3,social:3,owed:0,clue:{},q:{},dq:{},door:0,cv:1,met:1,hc:1,pen:1,br:1,cu:1,slept:1,btn:1,rul:1,osq:1,rz:1,ros:1,od:1};resume();await ad(1);const g=go('doc',0,2.6,PI);await ad(2);let d=0;docTalk().then(()=>d=1);for(let i=0;i<400&&!d;i++)await ad(.1);LL.push('--- doc flag '+S.doc+' ; second talk');d=0;docTalk().then(()=>d=1);for(let i=0;i<400&&!d;i++)await ad(.1);
// the door
run2={money:100,sleight:3,social:3,owed:0,clue:{},q:{},dq:{},door:0,cv:1,met:1,hc:1,pen:1};resume();await ad(1);go('hall',-.2,-2,PI/2);await ad(2);USE.hall.find(u=>u.l()==='Go in your room').f();await ad(3);LL.push('--- in '+scn);USE.my.find(u=>u.l()==='Go out').f();await ad(1.5);LL.push('after go out: '+scn+' note: '+(document.querySelector('#note')||{}).textContent);S.slept=1;await ad(4);USE.my.find(u=>u.l()==='Go out').f();await ad(3);LL.push('after sleeping, go out: '+scn);
return JSON.stringify(LL)}"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=await (await b.new_context(viewport={'width':956,'height':600})).new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)[:300]))
    await g.goto('file:///home/claude/game/index.html',wait_until='domcontentloaded');await g.wait_for_timeout(1200);await g.click('#skip')
    print('\n'.join(json.loads(await g.evaluate(JS))));print('ERR',E);await b.close()
asyncio.run(main())

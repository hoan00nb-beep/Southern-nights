import asyncio,sys
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=await (await b.new_context(viewport={'width':760,'height':460})).new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)[:300]))
    await g.goto('file:///home/claude/game/index.html',wait_until='domcontentloaded');await g.wait_for_timeout(1200)
    print(await g.evaluate("""async()=>{TST=1;const w=ms=>new Promise(r=>setTimeout(r,ms));run2={money:100,cv:1,met:1,hc:1,pen:1,br:1,cu:1,slept:1,btn:1,rul:1,osq:1,rz:1,ch2:1,clue:{},q:{}};resume();void go('town',22,17.5,-PI/2);await w(2200);yardAgain();await w(1500);
    const o=[mode,S.yg,scn];let map='';for(let z=13.1;z<=19.05;z+=.3){let r='';for(let x=14.7;x<=22.6;x+=.2){const st=SC.town.col.some(([a,b,c,d])=>x>a&&x<b&&z>c&&z<d);r+=st?'#':hypot(x-17.05,z-17.5)<1.3?'R':yHid(x,z)?'.':' '}map+=r+'|\\n'}o.push('\\n'+map);
    // walk to the far west along the north row, see the clamps hold
    pl.x=15;pl.z=13.2;await w(300);o.push('at '+pl.x.toFixed(2)+','+pl.z.toFixed(2)+' cam.y '+cam.y.toFixed(2));
    pl.x=18.6;pl.z=17.5;pl.yaw=-PI/2;pl.pitch=-.5;await w(400);o.push('lock near hand '+yLock()+' act '+document.querySelector('#act').textContent);
    return o.join(' | ')}"""))
    await g.evaluate("(()=>{pl.x=22;pl.z=17.5;pl.yaw=-PI/2;pl.pitch=-.05})()");await g.wait_for_timeout(500);await g.screenshot(path='/tmp/yg1.png')
    await g.evaluate("(()=>{pl.x=19.3;pl.z=18.0;pl.yaw=-PI/2-.15;pl.pitch=-.2})()");await g.wait_for_timeout(500);await g.screenshot(path='/tmp/yg2.png')
    await g.evaluate("(()=>{S.yl=1;S.ya=1;S.yt=9;S.yw=-9;pl.x=18.9;pl.z=17.5;pl.yaw=-PI/2;pl.pitch=-.12})()");await g.wait_for_timeout(700);print(await g.evaluate("[yLock(),document.querySelector('#act').textContent,mode].join(' ')"));await g.screenshot(path='/tmp/yg3.png')
    print('errors',E);await b.close()
asyncio.run(main())

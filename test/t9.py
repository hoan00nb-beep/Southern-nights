import asyncio, sys
from math import pi as PI
from playwright.async_api import async_playwright
OUT='/home/claude/test/'
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
        c=await b.new_context(viewport={'width':390,'height':760},has_touch=True,is_mobile=True)
        g=await c.new_page()
        g.on('console',lambda m:print('LOG',m.text[:300])); g.on('pageerror',lambda e:print('ERR',str(e)[:600]))
        await g.goto('file:///home/claude/game/index.html',wait_until='domcontentloaded')
        await g.wait_for_timeout(600)
        await g.evaluate("window.HOLD=1")
        async def adv(s,dt=.05):
            await g.evaluate("async([s,dt])=>{for(let i=0;i<s/dt;i++){step(dt);await null;await null;await null;await null}}",[s,dt])
        async def shot(n):
            await g.evaluate("render()"); await g.evaluate("new Promise(r=>setTimeout(r,30))")
            u=await g.evaluate("(render(),cv.toDataURL('image/png'))")
            await g.evaluate("u=>{let i=document.getElementById('_i')||Object.assign(new Image,{id:'_i'});i.style.cssText='position:absolute;inset:0;width:100%;height:100%;image-rendering:pixelated';cv.after(i);i.src=u;return i.decode()}",u)
            await g.screenshot(path=OUT+n+'.png')
        ev=g.evaluate
        async def dlg(i=0,n=None):
            for _ in range(200):
                if await ev("!!dl"): break
                await adv(.1)
            else: print('NO DLG',n)
            await adv(.6)
            if n: await adv(1.5); await shot(n)
            await ev("i=>{if(dl&&!dl.done)dlgTap();dlgEnd(i)}",i)
        async def until(c,m=30):
            for _ in range(m*5):
                if await ev(c): return
                await adv(.2)
            print('TIMEOUT',c, await ev("JSON.stringify([mode,scn,tw.length])"))
        async def saloon():
            await ev("void start()"); await adv(.1); await ev("S.seen=1;void enter()"); await dlg(0); await until("mode==='play'")

        async def pos(x,z,y): await ev(f"pl.x={x};pl.z={z};pl.yaw={y};pl.pitch=-.05"); await adv(.12)
        async def use(lbl):
            l=await ev("near&&near.l()"); 
            if l!=lbl: print('EXPECTED',lbl,'GOT',l)
            await ev("void near.f()")
        play="mode==='play'"
        async def opt(t,n=None):
            await until("!!(dl&&dl.opts)"); await ev("dl.done||dlgFull()"); 
            if n: await shot(n)
            i=await ev("t=>dl.opts.findIndex(o=>o.startsWith(t))",t); print('opt',t,i,await ev("JSON.stringify(dl.opts)")); await ev("i=>dlgEnd(i)",i)
        async def talkto(cond):
            for _ in range(60):
                if await ev(cond): return
                if await ev("!!dl&&!dl.opts"): await ev("dl.done||dlgFull();dlgEnd(0)")
                await adv(.3)
            print('STUCK',cond,await ev("JSON.stringify([mode,dl&&dl.text])"))
        O="!!(dl&&dl.opts)"
        await saloon(); await ev("S.money=100;S.rich=1;S.social=5"); await pos(0,-2.2,PI); await use('Talk business'); await talkto(O); await opt('Yes'); await talkto(play); await adv(.5); await shot('01gone'); print(await ev("JSON.stringify([S.ch2,localStorage.dlsRun])"))
        await pos(0,5.6,0); await use('Leave'); await adv(1.5); await until(play); await shot('02town'); await pos(-10.5,-3,-PI/2); await ev("void near.f()"); await dlg(0); await until(play)
        await pos(0,14.4,0); await ev("K.KeyW=1"); await adv(.3); await ev("K.KeyW=0"); await dlg(0,'03gate'); await until(play)
        await pos(10.6,-3,PI/2); await shot('04hotel'); await use('Go in'); await adv(1.5); await until(play); await shot('05lobby'); await pos(4.9,3.4,PI); await shot('06stairs')
        await ev("K.KeyW=1"); await adv(1.4); await shot('07climb'); await until("mode==='cut'",15); await ev("K.KeyW=0"); await until("scn==='hall'"); await until(play); await pos(0,-5.6,PI); await use('Go in'); await until("scn==='room'"); await adv(1.3); await shot('08room'); await adv(2.2); await shot('09lit'); await talkto(O); await opt("What's a rou",'10ask'); await adv(2); await shot('11rug'); await talkto(O); await opt('What did'); await talkto(O); await opt('What do you want'); await talkto(play); await adv(.3); await shot('12after')
        await pos(-1.2,-.3,-2.2); await shot('13bed'); await pos(1.2,-.4,2.6); await ev("void report()"); await talkto(play)
        await pos(-1.9,2.1,0); await use('Leave'); await adv(1.5); await until(play); await pos(0,2,0); await use('Go downstairs'); await adv(1.5); await until(play); await shot('14down'); await pos(0,3.9,0); await use('Leave'); await adv(1.5); await until(play); await pos(-10.5,-3,-PI/2); await shot('15barb'); await use('Go in'); await adv(1.5); await until(play); await shot('16shop'); await pos(1.8,1.6,PI*.95); await shot('17mirror')
        await ev("S.slept=1;S.clue={dig:1,count:1,hand:1,letter:1,name:1}"); await pos(-.9,-1.2,2.4); await shot('18chair'); await pos(0,-.7,PI); await use('Get a haircut'); await talkto(O); await opt('Abel','19cut'); await adv(.8); await shot('20dog'); await talkto(O); await opt('Somebody'); 
        for _ in range(60):
            if await ev("S.mr===1"): break
            if await ev("!!dl&&!dl.opts"): await ev("dl.done||dlgFull();dlgEnd(0)")
            await adv(.1)
        await adv(.8); await shot('21behind'); await talkto(O); await opt("That'll"); await talkto(play); await adv(.4); await shot('22done')
        await ev("void go('room',1.2,-.2,2.6)"); await adv(1.5); await until(play); await ev("void report()"); await talkto(O); await opt("He's just",'23well'); await talkto("mode==='over'"); await shot('24end')
        await ev("$('#again').click()"); await adv(2); await shot('25resume'); print(await ev("JSON.stringify([S.ch2,S.hc,S.met,mode,scn])"))
        await ev("void go('room',1.2,-.2,2.6)"); await adv(1.5); await until(play); await ev("void report()"); await talkto(O); await opt("He's the"); await talkto("mode==='over'"); print(await ev("$('#over p').textContent")); await g.tap('#home'); await adv(.3); await shot('26title')
        await b.close()
asyncio.run(main())

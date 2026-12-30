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

        play="mode==='play'"
        async def pos(x,z,y,p=-.05): await ev(f"pl.x={x};pl.z={z};pl.yaw={y};pl.pitch={p}"); await adv(.12)
        async def talk(n=1):
            for _ in range(n): await dlg(0)
        R="run2={money:90,sleight:2,social:5,met:1,hc:1,pen:1,br:1,cu:1,slept:1,clue:{},q:{}};resume()"
        await ev(R); await adv(1); await ev("void go('sal',0,5.6,PI)"); await adv(1.6); await until(play); await shot('01in'); await pos(-4.3,5.0,-2.3,-.35); await shot('02near'); await adv(1.4); await shot('03murm')
        for i in range(5): 
            await adv(4.2); print(await ev("$('#cap').textContent"), await ev("S.nameK"))
            if i==3: await shot('04name')
        await ev("void near.f()"); await adv(1.2); await dlg(0,'05wake'); await dlg(0); await dlg(0); await until("!!(dl&&dl.opts)"); await ev("dl.done||dlgFull()"); await shot('06guess'); print(await ev("JSON.stringify(dl.opts)")); await ev("dlgEnd(dl.opts.findIndex(o=>o.startsWith(LNAME)))")
        await adv(2.0); await shot('100')
        async def go(): 
            await until("!!dl",20)
            await adv(.9); await ev("dl.done||dlgFull();dlgEnd(0)")
        await until("S.hole"); await adv(.3); await shot('101'); await until("!!dl",20); await adv(.6); await shot('102'); await go(); await adv(.8); await shot('103'); await go(); await adv(1.5); await shot('104'); await until("!!dl",20); await adv(.5); await shot('105'); await go()
        await until("S.sp>.05",20); await shot('106'); await adv(.2,.03); await shot('107'); await adv(.25,.03); await shot('108'); await adv(.2,.03); await shot('109')
        await until("S.rump===2"); await until("+$('#fade').style.opacity<.05",12); await shot('110'); await until("!!dl",15); await shot('111'); await go(); await adv(2.5); await shot('112'); await until('!!dl',15); await adv(1.6); await shot('113'); await go(); await until('!!dl',9); await adv(1.5); await shot('114'); await go(); await until('!!dl',9); await adv(1.5); await shot('115'); await go(); await until(play); print('debt',await ev('S.debt'))
        await adv(.5); await shot('2end'); print(await ev("JSON.stringify([mode,S.rump,S.jn,S.sp])")); await pos(-2.6,5.2,-2.3,-.6); await shot('2hole')
        # wrong three times
        await ev(R); await adv(1); await ev("S.rump=0;resetLM();void go('sal',-4.3,5.0,-2.3)"); await adv(1.6); await until(play); await adv(.2); await ev("void near.f()"); await talk(3)
        for i in range(3): await until("!!(dl&&dl.opts)"); await ev("dl.done||dlgFull();dlgEnd(0)"); await talk(1)
        await dlg(0,'3have'); await adv(1.4); await shot('3take'); await until("mode==='over'"); print(await ev("$('#over p').textContent"))
        await ev(R); await adv(1); await ev("S.jn=1;void go('room',1.1,-.3,2.6)"); await adv(1.6); await until(play); await ev("void report()"); await talk(1); await until("!!(dl&&dl.opts)"); await ev("dl.done||dlgFull()"); await shot('4opts'); await ev("dlgEnd(3)"); await talk(1); await dlg(0,'4who'); await until("rider.gape>.6"); await shot('4eat'); await until("mode==='over'"); print(await ev("$('#over p').textContent"))
        await b.close()
asyncio.run(main())

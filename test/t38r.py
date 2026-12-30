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
        async def pos(x,z,y,p=-.03): await ev(f"pl.x={x};pl.z={z};pl.yaw={y};pl.pitch={p}"); await adv(.12)
        R="S.debt=0;run2={money:90,sleight:2,social:5,met:1,hc:1,pen:1,br:1,cu:1,slept:1,cv:1,od:0,clue:{},q:{}};resume()"
        async def use(l):
            await adv(.1); q=await ev("near&&near.l()"); print('  use',q,'' if q==l else '!!! wanted '+l); await ev("void near.f()")
        async def talk(end=play,pick=0,shots=None,m=200):
            """tap through until it's over; stop at options and pick"""
            k=0
            for _ in range(m):
                if await ev(end): return
                if await ev("!!dl"):
                    await ev("dl.done||dlgFull()"); t=await ev("[dl.who,dl.text,dl.opts||null]"); print('   ',t)
                    if shots and k in shots: await shot(shots[k])
                    k+=1; o=t[2]; await ev("i=>dlgEnd(i)",(pick if o and len(o)>pick else 0)); await adv(.1)
                else: await adv(.25)
            print('STUCK',await ev("JSON.stringify([mode,scn,dl&&dl.text])"))
        async def toyard(): 
            await ev(R.replace('od:0','btn:1,rul:1,osq:1,rz:1,od:0')); await adv(1); await until(play); await pos(14.4,17.5,PI/2); await use('Lay out the pennies and wait'); 

        # caught moving
        await toyard(); await talk("S.yg===1"); await ev("K.KeyW=1"); await until("mode==='cut'",20); await adv(.7); await shot('u0'); await until("mode==='over'"); print(await ev("$('#over p').textContent")); await ev("K.KeyW=0;$('#again').click()"); await adv(1); print('retry',await ev("[scn,mode,S.rz,S.ros,!!ROU]"))
        # standing still is safe
        await toyard(); await talk("S.yg===1"); await adv(14); print('still',await ev("[mode,S.yg]"))
        await ev("pl.x=18.8"); await adv(.2); await ev("void near.f()"); await until("!!(dl&&dl.opts)"); await ev("dlgEnd(1)"); await until("!!dl"); await adv(.3); await shot('u1'); await talk("dl&&/Oscar Laboux/.test(dl.text)"); await shot('u2'); await talk(); print('ros',await ev("[S.ros]"),await ev("goal()")); await pos(20.9,14.95,PI/2,-.2); await shot('u3'); print(await ev("near&&near.l()"))
        await ev("void go('town',-10,-3,-PI/2)"); await adv(1.4); await until(play); await pos(-10.6,-3,-PI/2); await use('Go in'); await talk()
        await ev("void go('room',-1.2,.6,PI-.5)"); await adv(1.4); await until(play); await ev("void report()"); await until("!!dl"); await ev("dlgEnd(0)"); await until("dl&&dl.opts"); print(await ev("dl.opts")); await ev("dlgEnd(1)")
        for k in range(60):
            await adv(.3)
            if await ev("S.cl>.95"): break
            if await ev("!!dl"): await dlg(0)
        await shot('u4'); await talk("mode==='over'"); print(await ev("$('#over p').textContent"))
        # guessing
        await ev(R); await adv(1); await until(play); await ev("void go('room',-1.2,.6,PI-.5)"); await adv(1.4); await until(play); await ev("void report()"); await talk(pick=1)
        # the board
        await ev("run2={money:90,met:1,hc:1,slept:1,rump:2,debt:1,cv:1,clue:{},q:{}};resume()"); await adv(1); await ev("void go('cab',0,0,PI)"); await adv(1.4); await until(play); await pos(-.6,-.3,PI,.02); await shot('u5'); await ev("Object.assign(cam,{x:-1.2,y:1.6,z:-1.95,yaw:PI,pitch:0,fov:60});mode='x'"); await shot('u6'); await ev("Object.assign(cam,{x:.2,y:1.6,z:-1.95,yaw:PI,pitch:0,fov:60})"); await shot('u7')
        await b.close()
asyncio.run(main())

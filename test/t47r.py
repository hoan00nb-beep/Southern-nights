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


        N="run2={money:90,cv:1,met:1,hc:1,pen:1,br:1,cu:1,slept:1,btn:1,rul:1,osq:1,rz:1,ros:1,od:1,rump:2,jn:1,debt:1,board:1,cab:1,clue:{},q:{}};resume()"
        await ev(N); await adv(1); await ev("S.chase=1;MP[4].f=FC.raw;MP[4].hide=0;pl.x=.4;pl.z=12.9;MP[4].x=0;MP[4].z=7;void hunted()"); await until("!!dl",40); await adv(.3); await shot('f0'); await ev("dlgEnd(0)")
        await until("rider.smile>.6",40); await shot('f1'); await until("rider.smile>2.1",40); await adv(.4); await shot('f2')
        await until("!!S.lan",30); await adv(.18); await shot('f3'); await until("!!S.fire",30); await adv(.5); await shot('f4'); await adv(1.1); await shot('f5'); await adv(1.2); await shot('f6'); await adv(1.0); await shot('f7'); await until("!!dl",40); await adv(.6); await shot('f8'); await ev("dlgEnd(0)"); await until(play,30); await ev("pl.z=7;pl.yaw=0;pl.pitch=-.25"); await adv(.6); await shot('f9'); print(await ev("[S.conf,S.chase,rider.hold,MP[4].coat,MP[4].tn]"))
        # the room, no lantern, and saying his name
        await ev("void go('room',.4,-.2,PI-.8)"); await adv(1.5); await until(play); await shot('fa'); await ev("void report()"); await until("!!(dl&&dl.opts)"); await ev("dlgEnd(1)"); 
        for _ in range(60):
            await adv(.2)
            if await ev("!!dl"): await dlg(0)
            if await ev("rider.smile>1.2"): break
        await shot('fb'); await until("rider.smile>2.2",30); await adv(.3); await shot('fc'); await until("mode==='over'",30); print(await ev("$('#over p').textContent"))
        # the gate, first night
        await ev("toTitle();run2=null;start()"); await adv(.5); await ev("S.seen=1;void gate()"); await until("rider.smile>1.5",60); await shot('fd'); await until("rider.smile>2.2",40); await shot('fe'); await until("mode==='over'",30); print(await ev("$('#over p').textContent"))
        await b.close()
asyncio.run(main())

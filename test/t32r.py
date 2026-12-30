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
        await ev("run2={money:90,met:1,hc:1,pen:1,br:1,cu:1,slept:1,debt:1,clue:{},q:{}};resume()"); await adv(1); await until(play)
        await pos(9,14.6,PI/2); await shot('g1'); await pos(12.2,14.8,PI/2); await shot('g2'); await ev("K.KeyW=1"); await adv(1.2); await ev("K.KeyW=0"); print('in yard',await ev("[pl.x,pl.z,scn,mode]")); await shot('g3')
        await pos(17,15.0,PI/2-.5,-.15); await shot('g4')
        n=await ev("GR.length")
        for i in range(n):
            await ev(f"pl.x=GR[{i}][0]-1.2;pl.z=GR[{i}][1];pl.yaw=PI/2;pl.pitch=-.3"); await adv(.12); l=await ev("near&&near.l()"); await ev("void near.f()"); await adv(1.0); print(i,l,await ev("dl&&dl.text")); await dlg(0,f'gr{i}'); await until(play)
        print('stone',await ev("S.stone"))
        await pos(20.9,15.0,PI/2,-.3); print(await ev("near&&near.l()")); await ev("pl.z=17.6;pl.x=14.5;pl.yaw=PI"); await adv(.1); await ev("K.KeyW=1"); await adv(3); await ev("K.KeyW=0"); print('north edge',await ev("[pl.x,pl.z,scn]"))
        await pos(14.6,14.8,-PI/2); await ev("K.KeyW=1"); await adv(3); await ev("K.KeyW=0"); await shot('g6'); print('out again',await ev("[pl.x,pl.z,scn,mode]")); await pos(0,14.2,0); await ev("K.KeyW=1"); await until("scn==='out'",8); await ev("K.KeyW=0"); print('gate still works',await ev("scn"))
        # chained while he's chasing you and in chapter one
        await until(play); await ev("toTitle();resume()"); await adv(.5); await ev("S.cab=1;Object.assign(MP[4],{f:FC.raw});void startChase()"); await until(play); await pos(12,14,PI/2) ; print('chase',await ev("[mode,yardOpen()]"))
        await ev("toTitle();run2=null;void start()"); await adv(.3); await ev("S.seen=1;pl.x=11.8;pl.z=14.8;pl.yaw=PI/2"); await adv(.2); print('ch1',await ev("[near&&near.l(),yardOpen()]")); await shot('g5'); await adv(3); await shot('g5'); await ev("K.KeyW=1"); await adv(1); await ev("K.KeyW=0"); print(await ev("pl.x"))
        await b.close()
asyncio.run(main())

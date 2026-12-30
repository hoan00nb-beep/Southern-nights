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
        # an old save where everything had been found out
        await ev("run2={money:40,sleight:2,social:5,met:1,hc:1,pen:1,br:1,cu:1,slept:1,rump:0,clue:{letter:1},q:{},door:4,doc:1,cutr:1,stone:1,tip:1,hyde:1,paid:1,cel:1,c1:1,dq:{}};resume()"); await adv(1); await until(play); print('old save',await ev("[S.money,S.cutr,S.hyde,S.stone,S.arrow]"))
        # clean run
        await ev("toTitle();run2={money:90,sleight:2,social:5,met:1,hc:1,pen:1,br:1,cu:1,slept:1,rump:0,clue:{letter:1},q:{}};resume()"); await adv(1); await until(play)
        await ev("void go('doc',0,2.6,PI)"); await adv(1.5); await until(play); await pos(.6,.9,PI); await ev("void docTalk()"); await dlg(0); await dlg(0,'q1'); await dlg(0); await adv(1); await until("dl&&dl.opts"); print('doc asks',await ev("dl.opts")); await dlg(2); await dlg(0); await dlg(0); await until(play); print('arrow',await ev("S.arrow"))
        await ev("void go('town',11,14,1.45)"); await adv(1.5); await until(play); await ev("void readGrave(GR[8])"); await adv(1); print(await ev("dl.text")); await dlg(0); await until(play); print('town arrow',await ev("S.arrow"))
        await ev("void go('sal',0,5.6,PI)"); await adv(1.5); await until(play); await ev("S.corner=2;void corner()"); await dlg(0); await dlg(0); await until(play); await pos(-7.0,-5.1,-PI/2); await ev("K.KeyW=1"); await until("scn==='cel'"); await ev("K.KeyW=0"); await dlg(0); await dlg(0); await dlg(0); await until(play); print(await ev("$('#cap').textContent"))
        await pos(.2,-3,PI); await ev("void near.f()"); await dlg(0); await until(play); await ev("K.KeyW=1"); await until("mode==='cut'"); await ev("K.KeyW=0"); await adv(1.6); await shot('n1'); await dlg(0,'n2'); await dlg(0,'n3'); await dlg(0,'n4'); await until(play); print('met',await ev("[S.cutr,S.arrow]")); await shot('n5')
        await pos(0,-9,PI); print(await ev("near&&near.l()")); await ev("void near.f()"); await dlg(0); await until(play)
        await pos(-1.0,1.4,-2.4); await ev("void celTalk()"); await adv(.6); print(await ev("dl.text")); await dlg(0); await until(play)
        await ev("void go('town',0,-9,0)"); await adv(1.5); await until(play); print('town arrow',await ev("S.arrow")); await ev("void go('doc',0,2.6,PI)"); await adv(1.5); await until(play); await pos(.6,.9,PI); await ev("void docTalk()"); await dlg(0); await until("dl&&dl.opts"); print('doc again',await ev("dl.opts"))
        await ev("toTitle();resume()"); await adv(.6); print('resumed',await ev("[S.cutr,S.doc,S.door,S.cel,S.arrow]"))
        await b.close()
asyncio.run(main())

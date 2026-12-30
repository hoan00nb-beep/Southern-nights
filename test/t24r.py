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
        R="run2={money:90,sleight:2,social:5,met:1,hc:1,pen:1,br:1,cu:1,slept:1,rump:0,clue:{letter:1},q:{}};resume()"
        await ev(R); await adv(1); await until(play); print('cap',await ev("$('#cap').textContent"), await ev("S.arrow"))
        await pos(-6.5,8.5,-PI/2); await shot('e0front'); await pos(-11,8.5,-PI/2); print(await ev("near&&near.l()")); await ev("useIt()"); await until("scn==='doc'&&"+play); await adv(.3); await shot('e1office')
        await pos(-1,1.6,-PI*.8); await shot('e1b'); await pos(0,-.2,PI-.6); 
        await pos(.6,.9,PI); print(await ev("near&&near.l()")); await ev("void near.f()"); await dlg(0,'e2doc'); await dlg(0,'e3doc'); await dlg(0,'e3b'); 
        await dlg(2); await adv(1); await shot('e4lens'); await dlg(0); await dlg(0,'e4b'); await dlg(2); await dlg(0,'e5thanks'); await dlg(0,'e6'); await until(play); print('doc',await ev("[S.doc,S.cutr]"))
        for x,z,y in ((2.3,-.8,PI),(2.5,-1.0,PI-.05),(-2.4,1.9,-.9)):
            await pos(x,z,y); print(await ev("near&&near.l()"))
        await ev("void go('sal',0,5.6,PI)"); await adv(1.5); await until(play); print('sal arrow',await ev("S.arrow"))
        for i in range(3):
            await pos(-5.2,-4.0,-2.3); await pos(-5.4,-3.9,atan2(-1.6,-1.2) if False else -2.2); print(await ev("near&&near.l()")); await ev("void corner()"); await dlg(0)
            if i==2: await dlg(0)
            await until(play)
        print('door',await ev("S.door")); await pos(-7.0,-5.1,-PI/2); await ev("K.KeyW=1"); await until("scn==='cel'"); await ev("K.KeyW=0"); await until("!!dl"); await shot('f1cor'); await dlg(0); await dlg(0,'f2cor'); await dlg(0); await until(play)
        await pos(0,1.6,PI); await shot('f3cellar'); await pos(1.2,-1.2,-2.2); await shot('f3b')
        await pos(.2,-3,PI); await shot('f4rack'); print(await ev("near&&near.l()")); await ev("void near.f()"); await dlg(0,'f5bottle'); await until("S.wall>.45"); await shot('f6slide'); await until(play); await shot('f7open')
        await ev("K.KeyW=1"); await until("mode==='cut'"); await ev("K.KeyW=0"); await adv(1.6); await shot('g1cut'); await dlg(0,'g2'); await dlg(0,'g3name'); await dlg(0); await dlg(0,'g4'); await dlg(0); await dlg(0); await dlg(0); await dlg(0); await dlg(0); await dlg(0,'g5pay'); await dlg(0); await dlg(0); await dlg(0,'g6'); await until(play); print('cut',await ev("[S.cutr,S.money,S.paid]")); await shot('g7')
        await pos(.55,-9.0,PI-.1); print(await ev("near&&near.l()")); await pos(0,-9.0,PI); print(await ev("near&&near.l()"))
        await pos(-1.0,1.4,-2.4); print(await ev("near&&near.l()")); await ev("void celTalk()"); await dlg(0); await dlg(0); await dlg(0); await until(play); print('tip',await ev("S.tip"))
        await ev("void go('town',9.8,13.6,1.4)"); await adv(1.4); await until(play); await shot('h1stones'); await pos(10.9,14,1.45,-.3); await adv(.2); await shot('h1b'); print(await ev("near&&near.l()")); await ev("void stones()"); await dlg(0,'h2'); await adv(3.2); await shot('h3turned'); await dlg(0,'h4'); await until(play)
        await ev("void go('doc',0,2.6,PI)"); await adv(1.4); await until(play); await pos(.6,.9,PI); await ev("void docTalk()"); await dlg(0); await dlg(0,'i1opt')
        await adv(3.6); await shot('i2smile'); await adv(2.4); await shot('i3'); await until("kell.sp0>.5"); await shot('i4specs'); await until("kell.tk0>.35"); await shot('i4b'); await dlg(0,'i5huh'); await dlg(0,'i6'); await dlg(0); await dlg(0,'i7'); await dlg(1,'i8'); await dlg(0); await dlg(0,'i9'); await until("kell.sp0<.4&&kell.specs"); await shot('j1on'); await dlg(0,'j2back'); await until(play); print('hyde',await ev("[S.hyde,$('#cap').textContent]"))
        await pos(.6,.9,PI); await ev("void docTalk()"); await dlg(0); await until(play)
        await ev("toTitle();resume()"); await adv(.6); print('resumed',await ev("[S.hyde,S.stone,S.cutr,S.door,S.cel,PE.cor.hide,S.arrow]"))
        await ev("void go('cel',0,1.6,PI)"); await adv(1.5); await until(play); await pos(0,-9,PI); await adv(.3); await shot('j3empty'); print(await ev("near&&near.l()"))
        await b.close()
asyncio.run(main())

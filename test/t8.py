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

        T='document.querySelectorAll("#btns button").length>0'
        async def btn(k):
            await until(T); return await ev("k=>{const b=[...document.querySelectorAll('#btns button')].find(b=>b.textContent.startsWith(k)&&!b.disabled);if(!b)return 'NO '+k+': '+[...document.querySelectorAll('#btns button')].map(b=>b.textContent).join('|');b.click();return 1}",k)
        await saloon(); await shot('01sal')
        await ev("pl.x=3.2;pl.z=-2.2;pl.yaw=PI"); await adv(.1); print(await ev("near&&near.l()")); await ev("void near.f()"); await dlg(0,'02abel')
        await until("mode==='play'"); await ev("S.social=5;pl.x=-5.4;pl.z=5.9;pl.yaw=-1.9"); await adv(.1); print(await ev("near&&near.l()")); await ev("void chat(MP[1])"); await dlg(0,'03pell'); await until("mode==='play'"); print(await ev("JSON.stringify(S.clue)"))
        for i in (2,3,4):
            await ev(f"pl.x=MP[{i}].x+(({i}==4)?1.3:-.8);pl.z=MP[{i}].z-(({i}==4)?0:1.1);pl.yaw=atan2(MP[{i}].x-pl.x,MP[{i}].z-pl.z)"); await adv(.1); print(await ev("near&&near.l()")); await ev("void near.f()"); await dlg(0,f'04m{i}'); await until("mode==='play'")
        await ev("pl.x=2.6;pl.z=3.6;pl.yaw=PI"); await adv(.1); await ev("void near.f()"); await until(T); await shot('05bet'); await ev("$('#bu').click();$('#bu').click()"); await adv(.1); await shot('06bet2'); await ev("$('#bg').click()"); await until(T); await shot('07hand')
        for ty in ['sleeve','stare','throat','pulse','dark']:
            await ev("t=>{S.t0=0;S.mark.sus=0;S.res=null;sink(S.mark,t).then(r=>S.res=r)}",ty); await adv(.15); await shot('1'+ty+'a')
            if ty=='stare':
                await ev("MG.drag=[0,0]"); await adv(1.0); await shot('1stareb'); await ev("MG.ph=2;MG.et=1;MG.lid=1;MG.p=.5;MG.gr=0"); await adv(.1); await shot('1starec'); await ev("MG.drag=null;MG.ph=0;MG.et=9"); await ev("MG.p=.98;MG.drag=[0,0]"); await adv(.5)
            elif ty=='pulse':
                await ev("MG.tap=1"); await adv(.3); 
                for i in range(5):
                    await ev("MG&&(MG.u=.985,MG.tap=1)"); await adv(.1)
                    if i==2: await adv(.3); await shot('1pulseb')
            elif ty=='throat':
                await ev("MG.go=1"); 
                for y in range(368,16,-4):
                    await ev("y=>{if(MG){MG.y=y;MG.x=MG.cx(y);if(y===200)MG.sh=1}}",y); await adv(.05)
                    if y==200: await shot('1throatb')
            else:
                await ev("MG.go=1;MG.inv=9;MG.x=150;MG.y=200"); await adv(.3); await shot('1'+ty+'b'); await ev("MG.x=150;MG.y=30"); await adv(.1)
            await adv(.2); print(ty, await ev("JSON.stringify([S.res,!!MG,S.mark.sus])"))
        await b.close()
asyncio.run(main())

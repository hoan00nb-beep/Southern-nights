import asyncio, sys
from math import pi as PI
from playwright.async_api import async_playwright
OUT='/home/claude/test/'
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--autoplay-policy=no-user-gesture-required','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
        c=await b.new_context(viewport={'width':390,'height':760},has_touch=True,is_mobile=True)
        g=await c.new_page()
        g.on('console',lambda m:print('LOG',m.text[:300])); g.on('pageerror',lambda e:print('ERR',str(e)[:600]))
        await g.goto('http://127.0.0.1:8123/index.html',wait_until='domcontentloaded')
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

        await g.mouse.click(200,300); await g.wait_for_timeout(1500)
        print('ctx',await ev("[A.c&&A.c.state,!!A.sb,A.so,MUS.bad]"))
        await ev("(()=>{const a=window.an=A.c.createAnalyser();a.fftSize=32768;A.o.connect(a);window.lev=()=>{const b=new Float32Array(32768);an.getFloatTimeDomainData(b);return +Math.sqrt(b.reduce((s,x)=>s+x*x,0)/b.length).toFixed(4)}})()")
        async def st(n):
            await adv(.3); await g.wait_for_timeout(2600); await adv(.2); await g.wait_for_timeout(700); print(n,await ev("[scn,mode,MUS.cur,Object.keys(MUS.on).map(k=>k+':'+(MUS.on[k].g?MUS.on[k].g.gain.value.toFixed(2):'-')).join(' '),lev(),Object.keys(MUS.b).length,MUS.bad]"))
        await st('title')
        for j in ['sal','0','1','2','4','6']:
            await ev("openMenu(1)"); await ev(f"document.querySelector('[data-j=\"{j}\"]').click()")
            if j=='sal':
                for _ in range(60):
                    if await ev("mode==='play'"): break
                    await adv(.5)
                    if await ev("!!dl"): await dlg(0)
            else: await adv(2.5)
            await st(j)
        await ev("toTitle();run2={money:90,met:1,hc:1,slept:1,pen:1,br:1,cu:1,cab:1,rump:2,cv:1,clue:{},q:{}};resume();S.cab=1;Object.assign(MP[4],{f:FC.raw});void startChase()"); await until("mode==='play'"); await st('chase wait'); await ev("S.ct=9"); await adv(.2); await st('chase')
        print('chase end',await ev("[scn,mode,S.go2]"))
        await ev("toTitle();start();S.seen=1;pl.x=rider.x+2;pl.z=rider.z-2"); await st('near him')
        # every effect actually makes sound
        await ev("toTitle();for(const k in MUS.on)MUS.stop(k);MUS.tick=()=>{};A.wg.gain.value=0"); await g.wait_for_timeout(3500)
        r=await ev("""(async()=>{const o={};for(const k in SFX){A.s(k,1);await new Promise(r=>setTimeout(r,Math.min(SFX[k][1]*1000,900)));o[k]=lev();await new Promise(r=>setTimeout(r,Math.max(0,SFX[k][1]*1000-800)+850))}return o})()"""); print(r)
        await b.close()
asyncio.run(main())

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
        cp="[$('#cap').textContent,+$('#cap').style.opacity]"
        import json
        async def jump(i): await ev("toTitle();openMenu(1)"); await ev(f"document.querySelector('[data-j=\"{i}\"]').click()"); await adv(2.6); await until(play)
        async def goals(n,m=8):
            seen=[]
            for _ in range(int(m/.4)):
                await adv(.4); c=await ev(cp)
                if c[1] and c[0] and c[0] not in seen: seen.append(c[0])
            print(n,seen)
        await saloon(); await goals('saloon ch1'); await ev("S.sat=1"); await goals('sat',12); await shot('s0'); await ev("S.money=120"); await goals('rich')
        await ev("S.quiet=0;cap('');cap('Go see the doctor, across from the undertaker\\'s.',0,9)"); await adv(.3); await pos(5.9,.9,PI,-.12); await shot('s0')
        # people talking
        await jump(4); await pos(0,-7.8,PI); await ev("S.wall=1;pl.z=-8.5"); await adv(4); 
        for k in range(3): await adv(.8); await shot(f's{k+1}'); await dlg(0)
        await until(play)
        await jump(7); await ev("void chat(MP[0])"); await adv(1.5); await shot('s4'); await adv(.9); await shot('s5'); await dlg(0); await until(play); await ev("void chat(MP[1])"); await adv(1.6); await shot('s6'); await dlg(0); await until(play)
        await jump(3); await ev("void go('doc',0,1.4,PI)"); await adv(1.6); await until(play); await ev("void docTalk()"); await adv(2); await dlg(0); await adv(1.2); await shot('s7'); await adv(1.4); await shot('s8')
        await jump(8); await ev("void report()"); await adv(2); await shot('s9'); await jump(2); await ev("void go('lob',0,-.6,PI)"); await adv(1.6); await until(play); await ev('void USE.lob[0].f()'); await adv(1.8); await shot('sa'); await ev('toTitle()'); await saloon(); await ev('S.corner=0;pl.x=-5.6;pl.z=-4.6;void corner()'); await adv(1.9); await shot('sb')
        await b.close()
asyncio.run(main())

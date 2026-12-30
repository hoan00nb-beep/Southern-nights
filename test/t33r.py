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

        await g.set_viewport_size({'width':420,'height':560})
        await saloon(); await ev("dark=1.6;window.tp=PE.m3;for(const p of Object.values(PE))if(p!==tp)p.hide=1;rider.hide=1;Object.assign(tp,{x:0,z:1,yaw:0,pose:'stand',y:0,hide:0,home:[0,1,0,'stand']});Object.assign(cam,{x:.35,y:1.35,z:3.1,yaw:Math.PI+.17,pitch:-.05,fov:42});mode='x'")
        ks=await ev("Object.keys(PO)")
        import os
        for i,k in enumerate(ks):
            await ev(f"(()=>{{const q=PO['{k}'],v=typeof q==='function'?q(1):q;tp.aR=v;tp.aL={{clasp:PO.clasp,crossA:PO.crossB,knead:PO.knead2(1),wide:PO.wide,shrug:PO.shrug,vest:PO.vest,belt:PO.belt}}['{k}']||PO.hang}})()"); await adv(1.2)
            await ev("document.querySelectorAll('#g>div:not(.bar)').forEach(e=>e.hidden=true)"); await shot(f'po_{i:02d}')
        os.system('cd /home/claude/test && montage '+' '.join(f"-label {k} po_{i:02d}.png" for i,k in enumerate(ks))+' -tile 9x -geometry 210x+2+2 m1.png')
        await b.close()
asyncio.run(main())

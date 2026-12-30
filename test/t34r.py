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
        import os
        await saloon(); hid="document.querySelectorAll('#g>div:not(.bar),#act').forEach(e=>e.hidden=true)"
        await ev("dark=1.5;for(const p of Object.values(PE))p.hide=1;Object.assign(rider,{x:0,z:1,yaw:0,y:0,pose:'stand',hold:null,hy:0,hp:0,lean:0,J:null,aR:null,aL:null});Object.assign(cam,{x:.3,y:1.75,z:3.5,yaw:Math.PI+.12,pitch:-.02,fov:40});mode='x';void say(rider.name,'x'.repeat(900))")
        for i in range(6): await adv(1.3); await ev(hid); await shot(f'q_{i}')
        await ev("dl=null;rider.hide=1;1")
        P=[('tul','Tully'),('dol','Dol'),('drk','LM'),('m4','raw')]
        # mouths up close
        async def fc(setup,n,d=.75):
            await ev(setup); await adv(.4); await ev(f"(()=>{{const p=window.tp,h=headPos(p);Object.assign(cam,{{x:h[0]+sin(p.yaw+.25)*{d},y:h[1],z:h[2]+cos(p.yaw+.25)*{d},fov:38}});Object.assign(cam,aim(cam,[h[0],h[1]-.02,h[2]]))}})()"); await adv(.05); await ev(hid); await shot(n)
        b0="x:0,z:1,yaw:0,y:0,pose:'stand',hide:0,J:null,lean:0,hp:0"
        await fc("tp=rider;Object.assign(tp,{hide:0,smile:1.1,mo:1});","r_0",.95)
        await fc("rider.hide=1;tp=PE.drk;Object.assign(tp,{"+b0+",smile:1.1,mo:1});","r_1",.85)
        await fc("PE.drk.hide=1;tp=MP[4];Object.assign(tp,{"+b0+",f:FC.raw,smile:1.2,mo:1,gape:.35});","r_2")
        await fc("MP[4].hide=1;asCut();tp=kell;Object.assign(tp,{"+b0+"});scn='sal';PE.kk=kell;dl={who:'Mr. Sly',text:'x'.repeat(900),i:0,opts:null,r(){},b:0};1","r_3")
        await fc("Object.assign(cam,{x:.5,y:1.3,z:3.2,yaw:PI+.22,pitch:-.03,fov:46});1","r_4",2.3)
        await fc("kell.hide=1;tp=PE.tul;dl.who='Tully Crane';dl.i=0;dl.done=0;Object.assign(tp,{"+b0+"});1","r_5")
        os.system('cd /home/claude/test && montage q_?.png r_?.png -tile 6x -geometry 310x+2+2 m2.png')
        await b.close()
asyncio.run(main())

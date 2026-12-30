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

        await ev("run2={money:90,sleight:2,social:5,met:1,hc:1,pen:1,br:1,cu:1,slept:1,rump:0,clue:{},q:{}};resume()"); await adv(1)
        await ev("""window.SHOWF=(p,o={},full=1)=>{scn='lob';mode='cut';$('#hud').hidden=true;$('#mute').hidden=true;cap('');const k={...p};for(const q of ['tuft','tash','specs','ribbon','round','fingers','straw','bun','hat','star','wrapK','noeyes','nk','es','skirt','long','sk','_g','_s','_m','hatc','drape','seam','blink','acc','dress','slv','glove','garter','mourn','cuff','gring','pants','fat','limb'])rec[q]=undefined;Object.assign(rec,k,{J:null,x:0,y:0,z:0,yaw:.22,pose:'stand',lean:0,hp:0,hr:0,hy:0,tip:0,hide:0,walk:0,aR:null,aL:null,hold:null,gape:0,look:null,sk:null},o);dl=null;dark=1;$('#fade').style.opacity=0;const h=headPos(rec);Object.assign(cam,{x:h[0],y:h[1]-.03,z:h[2]+.95,yaw:PI,pitch:0,roll:0,fov:32,sx:0,sy:0});if(full){Object.assign(cam,{y:1.05,z:h[2]+2.6,fov:46});rec.pants=k.pants;rec.yaw=.35;cam.y=1.0}}""")
        L=[('rider','{mo:0,smile:.3}'),('rider','{mo:.6,smile:1}'),('rider','{mo:1,smile:1.2,gape:.6}'),('PE.dol','{}'),('PE.tul','{}'),('PE.cor','{}'),('PE.drk','{h:1}'),('MP[0]','{}'),('MP[1]','{}'),('MP[2]','{}'),('MP[3]','{}'),('MP[4]','{}'),('osc','{}'),('REC0','{}'),('kell','{f:KF[0],tash:1,specs:1,lens:0,smile:.5,mo:0}'),('kell','{f:KF[1],tash:0,specs:0,smile:.9,mo:.5,hat:"hat",hatc:[.2,.15,.13]}'),('kell','{f:KF[1],tash:0,specs:0,smile:0,mo:0}'),('MP[4]','{f:FC.raw,mo:1,smile:1.3,gape:.1}')]
        await ev("window.REC0={...rec}")
        for i,(a,o) in enumerate(L):
            await ev(f"SHOWF({a},{o})"); await shot('w%02d'%i)
        await b.close()
asyncio.run(main())

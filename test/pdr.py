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

        await ev("""(()=>{const mk=()=>Array.from({length:17},()=>({pressed:false,value:0}));window.GP={connected:true,mapping:'standard',buttons:mk(),axes:[0,0,0,0],vibrationActuator:{n:0,playEffect(){this.n++;return Promise.resolve()}}};
          Object.defineProperty(navigator,'getGamepads',{value:()=>[window.GPON?GP:null],configurable:true});window.btn=(i,v)=>{GP.buttons[i]={pressed:!!v,value:v?1:0}};localStorage.clear();toTitle()})()""")
        async def pa(s,dt=.05): await ev("async([s,dt])=>{for(let i=0;i<s/dt;i++){padTick(dt);step(dt);for(let k=0;k<5;k++)await null}}",[s,dt])
        async def press(i): await ev(f"btn({i},1)"); await pa(.1); await ev(f"btn({i},0)"); await pa(.1)
        async def ax(a,b,c,d,s): await ev(f"GP.axes=[{a},{b},{c},{d}]"); await pa(s); await ev("GP.axes=[0,0,0,0]"); await pa(.1)
        foc="PAD.f&&(PAD.f.id||PAD.f.textContent.slice(0,30)||PAD.f.getAttribute('aria-label'))"
        await pa(.1); print('none',await ev("[PAD.on,$('#padst').textContent]"))
        await ev("GPON=1"); await pa(.1); await press(13); print('title',await ev(foc),await ev("$('#how').textContent"),await ev("$('#padst').textContent")); await shot('p0')
        await ax(0,1,0,0,.1); print('down',await ev(foc)); await press(1); 
        await press(12); await press(12); print('up',await ev(foc)); await press(0); print('start',await ev("[scn,mode]")); await until("mode==='play'")
        z=await ev("pl.z"); await ax(0,-1,0,0,.6); print('walk',z,await ev("[pl.x,pl.z,pl.yaw]")); await ax(0,0,.8,0,.3); print('look',await ev("[pl.yaw,pl.pitch]"))
        await press(9); print('menu',await ev("mode"),await ev(foc)); await shot('p1')
        for d in range(2): await press(13); print('  dn',await ev(foc))
        await press(1); print('B closes',await ev("mode"),await ev("$('#mback').textContent"))
        y=await ev("pl.yaw"); await press(1); await pa(.5); print('turn',await ev("pl.yaw")-y)
        await ev("openMenu(1)"); await ev("document.querySelector('[data-j=\"8\"]').click()"); await pa(3)
        await ev("pl.x=rider.x-1.2;pl.z=rider.z+1.2;pl.yaw=Math.atan2(rider.x-pl.x,rider.z-pl.z)"); await pa(.2); print('near',await ev("$('#act').textContent")); await press(0)
        for _ in range(60):
            await pa(.5)
            if await ev("!!(dl&&dl.opts&&dl.done)"): break
            if await ev("!!dl"): await press(0)
        await pa(.1); print('opts',await ev("dl&&dl.opts"),await ev(foc)); await press(13); await press(13); print('pick',await ev(foc)); await shot('p3'); await press(0); await pa(2); print('went',await ev("dl&&dl.text")); await ev("demoMenu()"); await pa(.2)
        # cards
        for k in ['blackjack','queen','read']:
            await ev(f"void demo('{k}')"); 
            seen=[]
            for _ in range(140):
                await pa(.4); f=await ev(foc)
                if f and f not in seen: seen.append(f); 
                if f and len(seen)==1: await shot('p_'+k)
                if f: 
                    
                    await press(0)
                elif await ev("!!dl||!!MG"): await press(0)
                if await ev("mode==='over'"): break
            print(k,await ev("mode"),seen[:14])
        print('start quits',await ev("(async()=>1)()")); await ev("void demo('queen')"); await pa(2); await press(9); print(await ev("[mode,$('#demo').hidden,S.demo]"))
        # cheats: stick steers, A holds
        await ev("void demo('sleeve')"); await pa(1.5); x=await ev("MG&&[MG.x,MG.y]"); await ax(.5,-1,0,0,.4); print('sleeve',x,await ev("MG&&[MG.x,MG.y,MG.go]"))
        await ev("demoMenu();void demo('stare')"); await pa(1.5); await ev("btn(0,1)"); await pa(.4); print('eye',await ev("MG&&[MG.p,MG.go]")); await ev("btn(0,0)"); await pa(.1); print('let go',await ev("K.Space"))
        await ev("demoMenu();void demo('pulse')"); await pa(1.5); await press(0); print('beat',await ev("MG&&MG.go"))
        await ev("demoMenu()"); await pa(.2); print('demo list',await ev(foc)); await press(1); print('B',await ev("mode"),await ev("$('#title').hidden"))
        await ev("A.scream()"); print('rumble',await ev("GP.vibrationActuator.n"))
        await ev("Object.defineProperty(navigator,'getGamepads',{value:()=>{throw new DOMException('no','SecurityError')}})"); await pa(.1); print(await ev("$('#padst').textContent"))
        await b.close()
asyncio.run(main())

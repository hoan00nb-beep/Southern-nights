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
        await saloon(); await ev("S.money=60;S.social=4;pl.x=2.6;pl.z=3.6;pl.yaw=PI"); await adv(.1); await ev("void near.f()")
        log=[]; 
        r=await ev("""async()=>{const out={};let errs=0;const tick=async n=>{for(let i=0;i<n;i++){step(.05);await null;await null;await null;await null}};let shots=0;
          for(let i=0;i<2600;i++){await tick(4);if(mode==='over'){out['over:'+$('#over p').textContent]=(out['over:'+$('#over p').textContent]||0)+1;start();await tick(3);S.seen=1;enter();for(let k=0;k<80&&mode!=='play';k++){await tick(4);if(dl){dl.done||dlgFull();dlgEnd(0)}}S.money=60;S.social=4;pl.x=2.6;pl.z=3.6;pl.yaw=PI;await tick(1);if(near)near.f();continue}
          if(dl){dl.done||dlgFull();dlgEnd(0);continue}
          if(MG){out['mg:'+MG.type]=(out['mg:'+MG.type]||0)+1;const q=Math.random();if(q<.8){mgEnd('ok')}else if(q<.93){MG.inv=0;mgHit(MG);if(MG)mgEnd('slow')}else mgEnd('caught');continue}
          if(mode==='play'){out.play=(out.play||0)+1;pl.x=2.6;pl.z=3.6;pl.yaw=PI;pl.pitch=0;await tick(1);if(near&&near.l()==='Sit and deal')near.f();continue}
          const b=[...document.querySelectorAll('#btns button')].filter(b=>!b.disabled);if(b.length&&!$('#tbl').hidden){const c=b[floor(random()*b.length)];if(c.textContent==='Get up'&&random()<.7)continue;const n=c.id||c.textContent.replace(/[^A-Za-z ].*/,'');out[n]=(out[n]||0)+1;c.click()}
          if(S.money<0||(S.mark&&(S.mark.left<0||!isFinite(S.money))))errs++}
          out.errs=errs;out.money=S.money;out.state=[mode,scn,tw.length].join();return JSON.stringify(out)}""")
        print(r)
        await g.set_viewport_size({'width':760,'height':390}); await saloon(); await ev("S.money=60;S.social=4;pl.x=2.6;pl.z=3.6;pl.yaw=PI"); await adv(.1); await ev("void near.f()"); await until('document.querySelectorAll("#btns button").length>0'); await shot('1land'); await ev("$('#bg').click()"); await until('document.querySelectorAll("#btns button").length>0'); await g.wait_for_timeout(300); await shot('2land')
        await g.set_viewport_size({'width':375,'height':600}); await adv(.1); await ev("H1=[nc(5),nc(2),nc(1),nc(3),nc(2)];hands()"); await g.wait_for_timeout(300); await shot('3small')
        await ev("run2={money:90,sleight:2,social:5,met:0,hc:0,clue:{letter:1},q:{}};resume()"); await g.set_viewport_size({'width':390,'height':760}); await ev("pl.x=9;pl.z=-3;pl.yaw=PI/2"); await adv(2); await shot('4hot'); await ev("void go('lob',0,4.2,PI)"); await adv(1.5); await shot('5lob')
        await ev("S.met=1;void go('room',-1.4,2.0,2.5)"); await adv(1.6); await shot('6room'); await ev("void go('bsh',.2,3.2,PI)"); await adv(1.5); await ev("void haircut()"); 
        for _ in range(90):
            if await ev("S.mr===1"): break
            if await ev("!!dl"): await ev("dl.done||dlgFull();dlgEnd(0)")
            await adv(.1)
        await adv(.8); await shot('7mirror')
        await b.close()
asyncio.run(main())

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
        R="S.debt=0;run2={money:90,sleight:2,social:5,met:1,hc:1,pen:1,br:1,cu:1,slept:1,cv:1,od:0,clue:{},q:{}};resume()"
        async def use(l):
            await adv(.1); q=await ev("near&&near.l()"); print('  use',q,'' if q==l else '!!! wanted '+l); await ev("void near.f()")
        async def talk(end=play,pick=0,shots=None,m=200):
            """tap through until it's over; stop at options and pick"""
            k=0
            for _ in range(m):
                if await ev(end): return
                if await ev("!!dl"):
                    await ev("dl.done||dlgFull()"); t=await ev("[dl.who,dl.text,dl.opts||null]"); print('   ',t)
                    if shots and k in shots: await shot(shots[k])
                    k+=1; o=t[2]; await ev("i=>dlgEnd(i)",(pick if o and len(o)>pick else 0)); await adv(.1)
                else: await adv(.25)
            print('STUCK',await ev("JSON.stringify([mode,scn,dl&&dl.text])"))
        async def toyard(): 
            await ev(R.replace('od:0','btn:1,rul:1,osq:1,rz:1,od:0')); await adv(1); await until(play); await pos(14.4,17.5,PI/2); await use('Lay out the pennies and wait'); 


        async def pickt(want,shot_at=None,end=play,m=120):
            """answer by text; want = list of prefixes in order"""
            w=list(want)
            for _ in range(m):
                if await ev(end) and not await ev("!!dl"): return
                if await ev("!!dl"):
                    await ev("dl.done||dlgFull()"); t=await ev("[dl.who,dl.text,dl.opts||null]"); print('   ',t)
                    if shot_at and shot_at[0] in (t[1] or ''): await shot(shot_at[1])
                    k=0
                    if t[2] and len(t[2])>1:
                        x=[j for j,o in enumerate(t[2]) if w and o.startswith(w[0])]
                        if x: k=x[0]; w.pop(0)
                        else: print('!!! no',w[:1],t[2])
                    await ev("i=>dlgEnd(i)",k); await adv(.1)
                else: await adv(.2)
            print('STUCK',await ev("JSON.stringify([mode,scn])"))

        B="run2={money:60,cv:1,met:1,hc:1,pen:1,br:1,cu:1,slept:1,btn:1,rul:1,osq:1,rz:1,ros:1,od:1,doc:1,cutr:1,cel:1,door:4,clue:{},q:{}%s};resume()"
        async def sly(): 
            await ev("void go('cel',0,1.6,PI)"); await adv(1.5); await until(play); await ev("S.wall=1;pl.x=0;pl.z=-9;pl.yaw=PI;pl.pitch=0"); await adv(.4); print('   goal:',await ev("goal()")); await ev("void cutTalk()")
        async def cards(win):
            """play it out, reading (or misreading) his smile"""
            n=0;seen=0
            for _ in range(900):
                if await ev("mode!=='cards'") and n: break
                sm=await ev("kell.cig||0"); seen=max(seen,sm or 0)
                b=await ev("[...document.querySelectorAll('#btns button')].map(x=>x.textContent)")
                if b:
                    if b[0]=='Deal': k=0; await shot('k0')
                    else:
                        lie=seen>.3; k=(1 if lie else 0) if win else (0 if lie else 1); n+=1
                        if n==1: await shot('k1')
                    print('     ',await ev("$('#talk').textContent"),b[k]); await ev("k=>document.querySelectorAll('#btns button')[k].click()",k); seen=0
                await adv(.05)

        await ev(B%",board:1,cab:1,sct:3,tr:4,key:1"); await adv(1); print('no badge'); await sly(); await pickt(['Can I']); print(await ev("$('#cap').textContent"))
        await ev(B%",board:1,cab:1,sct:3,tr:6,key:1,badge:1"); await adv(1); print('badge'); await sly(); await pickt(['Show',"What's a vis","What about","Let's","This badge"],None,"mode==='cards'"); await adv(.8); await cards(0)
        for n in range(400):
            await adv(.1); x=await ev("[!!dl,kell.star||0,kell.hold||'',kell.aR&&kell.aR[0],mode]")
            if n==0: st=0
            if x[1] and st==0: await adv(.3); await shot('q0'); st=1
            if x[0]: await ev("dl.done||dlgFull()"); print('   ',await ev("dl.text")); await shot('q1'); await dlg(0)
            if x[2]=='shot' and st==1: await adv(.4); await shot('q2'); st=2
            if x[4]=='over': break
        await g.wait_for_timeout(500); await g.screenshot(path='q3.png'); print(await ev("[$('#over h1').textContent,$('#over p').textContent,$('#over .f').textContent,$('#again').textContent]"))
        await ev("$('#again').click()"); await adv(2); await until(play); print('back',await ev("[scn,S.badge,S.bs,S.vq,S.pot,+pl.z.toFixed(1),kell.hide,S.wall]")); await shot('q4')
        await ev("void cutTalk()"); await pickt(["Let's","This badge"],None,"mode==='cards'"); await adv(.8); await cards(1); await pickt([]); print('won',await ev("[S.pot,S.badge,mode,$('#cap').textContent]"))
        await b.close()
asyncio.run(main())

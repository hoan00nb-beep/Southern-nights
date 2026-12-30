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
        B="run2={money:100,cv:1,met:1,hc:1,pen:1,br:1,cu:1,slept:1,btn:1,rul:1,osq:1,rz:1,ros:1,od:1,doc:1,cutr:1,cel:1,door:4,clue:{},q:{}%s};resume()"
        await ev(B%""); await adv(1); await ev("void go('hall',.2,1.4,2.2)"); await adv(1.4); await until(play); await pos(.4,.6,PI/2); await use('Try the door'); await pickt([])
        await ev("void go('room',.4,-.2,PI-.8)"); await adv(1.4); await until(play); await ev("void report()"); await pickt(['You got','Buy it'],('brass key','g0')); print(await ev("[S.key,S.money]"))
        await ev("void go('hall',.2,1.4,2.2)"); await adv(1.4); await until(play); print(await ev("goal()")); await pos(.4,.6,PI/2); await use('Use the key'); await adv(1.6); await until("!!dl"); await shot('g1')
        await pickt(['I found']); print(await ev("[scn,S.tr,$('#cap').textContent]"))
        await pos(.4,.6,PI/2); await ev("void near.f()"); await adv(1.5); await until(play); await pos(-1.0,2.0,PI-.4); await shot('g2'); await pos(-1.2,-1.0,PI+.2,.05); await shot('g3'); await ev("void depTalk()"); await pickt(['The judge','I took','I cheat','I know','You did']); print(await ev("[scn,S.tr]"))
        await ev("void go('dep',-1.1,1.75,PI-.45)"); await adv(1.5); await until(play); await ev("void depTalk()"); await pickt(['You could'],('This was his','g4')); print(await ev("[S.badge,goal()]"))
        await ev("S.badge=1;S.show='badge'"); await shot('g5'); await ev("S.show=0")
        await ev("void go('cel',0,1.6,PI)"); await adv(1.5); await until(play); print(await ev("goal()")); await ev("S.wall=1;S.money=100;pl.x=0;pl.z=-9"); await adv(.3); await ev("void cutTalk()"); await pickt(['Show','Buy'],('It changes','g6')); print(await ev("[S.pot,S.money]"))
        await ev("void go('sal',-6.2,-1.6,-PI/2)"); await adv(1.5); await until(play); print(await ev("goal()")); await adv(.2); await use('Give him the bottle'); await until("!!dl"); await shot('g7')
        for _ in range(200):
            if await ev("S.peel>.3"): break
            if await ev("!!dl"): await dlg(0)
            await adv(.15)
        await shot('g8'); await adv(.9); await shot('g9'); await until("!!dl"); await shot('ga'); await pickt([]); print(await ev("[S.sv,S.pot,MP[4].name,goal()]")); await ev("void near.f()"); await pickt([])
        # Hezekiah, with his face already back
        await ev("void go('sal',-4.6,4.4,-PI*.6)"); await adv(1.5); await until(play); await ev("S.nameK=1;void wakeUp()")
        for _ in range(500):
            if await ev("S.sv===2"): break
            if await ev("!!dl"):
                await ev("dl.done||dlgFull()"); o=await ev("dl.opts||[]"); k=[j for j,x in enumerate(o) if 'Nettlebone' in x]; await ev("i=>dlgEnd(i)",k[0] if k else 0); await adv(.05)
            else: await adv(.25)
        await until("!!dl"); await adv(.5); await shot('gb'); await pickt([]); await adv(4); print(await ev("[S.sv,S.debt,S.rump,mode,scn,goal(),MP[4].name]")); await shot('gc')
        await ev("resume()"); await adv(1); print('resumed',await ev("[S.sv,MP[4].name,S.key,S.badge,S.pot]"))
        await adv(3); print('last night',await ev("S.fin"))
        await ev("toTitle();start()"); print(await ev("[MP[4].name,MP[4].h,MP[3].hide]"))
        await b.close()
asyncio.run(main())

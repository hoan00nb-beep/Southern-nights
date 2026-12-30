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

        B="run2={money:180,cv:1,met:1,hc:1,pen:1,br:1,cu:1,slept:1,btn:1,rul:1,osq:1,rz:1,ros:1,od:1,doc:1,cel:1,door:4,key:1,clue:{},q:{}%s};resume()"
        await ev(B%""); await adv(1); await ev("void go('dep',-1.1,1.75,PI-.45)"); await adv(1.5); await until(play); await ev("void depTalk()"); await pickt(['The judge','I took','I cheat',"I'll go"]); print(await ev("[S.tr,S.sct,scn]"))
        await ev("void go('town',0,12,0)"); await adv(1.5); await until(play); print(await ev("goal()")); await ev("pl.z=14.8"); await until("scn==='out'",20); await until(play); print('out',await ev("goal()"))
        await ev("void go('cab',0,2.1,PI)"); await adv(1.5); await until(play); await ev("void board()"); await pickt([]); await ev("void theReal()"); 
        for _ in range(200):
            if await ev("S.show==='page'"): break
            if await ev("!!dl"): await dlg(0)
            await adv(.15)
        await adv(.6); await shot('h0'); await pickt([]); print(await ev("[S.cab,S.sct,goal()]"))
        await ev("void go('town',0,12,PI)"); await adv(1.5); await until(play); print(await ev("goal()"))
        await ev("void go('sal',-6.2,-1.6,-PI/2)"); await adv(1.5); await until(play); await adv(.2); await use('Talk to him'); await pickt(['No, I'])
        await ev("void go('dep',-1.1,1.75,PI-.45)"); await adv(1.5); await until(play); await ev("void depTalk()"); await pickt(['Nothing']); print(await ev("[scn,S.tr,S.sct]"))
        await ev("void go('dep',-1.1,1.75,PI-.45)"); await adv(1.5); await until(play); await ev("void depTalk()"); await pickt(['A man','I know','You were'],('This was his','h1')); print(await ev("[S.badge,S.tr,S.sct]")); 
        await ev("S.wall=1;void go('cel',0,1.6,PI)"); await adv(1.5); await until(play); await ev("S.wall=1;S.cutr=1;pl.x=0;pl.z=-9"); await adv(.3); await ev("void cutTalk()"); await pickt(['Show','Buy']); print(await ev("[S.pot,goal()]"))
        await ev("void go('sal',-6.2,-1.6,-PI/2)"); await adv(1.5); await until(play); print(await ev("goal()")); await adv(.2); await use('Give him the bottle'); await pickt([]); print(await ev("[S.sv,S.pot]"))
        await ev("void go('dep',-1.1,1.75,PI-.45)"); await adv(1.5); await until(play); await ev("void depTalk()"); await pickt([])
        # knew, no bottle, woke the name: he turns
        await ev(B%",tr:4,sct:3,board:1,cab:1"); await adv(1); await ev("void go('sal',-4.6,4.4,-PI*.6)"); await adv(1.5); await until(play); await ev("S.nameK=1;void wakeUp()")
        for _ in range(700):
            if await ev("S.chase===1"): break
            if await ev("!!dl"):
                await ev("dl.done||dlgFull()"); x=await ev("[dl.who,dl.text]"); o=await ev("dl.opts||[]"); 
                if await ev("S.rump===2"): print('   ',x)
                k=[j for j,y in enumerate(o) if 'Nettlebone' in y]; await ev("i=>dlgEnd(i)",k[0] if k else 0); await adv(.05)
            else: await adv(.25)
        print('chase',await ev("[S.chase,S.rump,S.debt]"))
        # and asking him straight out does it too
        await ev("toTitle()"); await ev(B%",tr:4,sct:3,board:1,cab:1"); await adv(1); await ev("void go('sal',-6.2,-1.6,-PI/2)"); await adv(1.5); await until(play); await adv(.2); await ev("void near.f()"); await pickt(['Whose'],None,"S.chase===1"); print('asked',await ev("S.chase"))
        await b.close()
asyncio.run(main())

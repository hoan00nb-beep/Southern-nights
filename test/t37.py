pre=open('/home/claude/test/pre.py').read()
if 'b.close' in pre: pre=pre[:pre.index('        await b.close')]
body='''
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
            await ev(R.replace('od:0','btn:1,rul:1,osq:1,rz:1,od:0')); await adv(1); await until(play); await pos(14.4,17.5,PI/2); await use('Lay them out and wait'); 
'''
open('/home/claude/test/t37r.py','w').write(pre+body+'''
        await ev(R); await adv(1); await until(play); print(await ev("goal()"))
        await pos(-10.6,8.5,-PI/2); await use('Try the door'); await talk()
        await ev("void go('hall',-.2,-1.0,PI)"); await adv(1.4); await until(play); print(await ev("goal()")); await pos(.2,-1.6,-2.2,-.5); await shot('o0'); await use('Look at the pennies'); await talk(shots={1:'o1'}); await pos(.5,-2,-PI/2); await shot('o2')
        await ev("void go('lob',-1.6,-1.2,PI)"); await adv(1.4); await until(play); print(await ev("goal()")); await use('Talk to her'); await talk()
        await ev("void go('bsh',.6,.6,PI)"); await adv(1.4); await until(play); print(await ev("goal()")); await ev("void oscTalk()"); await talk(shots={1:'o3',2:'o4'}); print(await ev("goal()")); await pos(.5,-2.3,PI,-.3); await shot('o5'); await use('Take the razor'); await talk(shots={0:'o6'}); print(await ev("goal()"))
        await ev("void go('town',14.4,14.8,PI/2)"); await adv(1.4); await until(play); await pos(14.4,17.5,PI/2); await use('Lay them out and wait')
        await until("!!dl"); await shot('o7'); await talk("!!osc.walk",m=80); await shot('o8'); await until("!!dl"); await shot('o9'); await talk("!!ROU"); await adv(1.6); await shot('oa'); await until("!!dl"); await shot('ob'); await talk("S.yg===1"); await adv(1); await shot('oc')
        # sneak
        await ev("K.KeyW=1")
        for i in range(160):
            await adv(.1); l=await ev("[S.yl,S.yn,+pl.x.toFixed(2),mode,!!near]")
            await ev("K.KeyW=S.yl?0:1")
            if l[0] and i%6==0: await shot('od')
            if l[4] or l[3]!='play': break
        print('reached',l,i/10); await shot('oe'); await ev("K.KeyW=0;void near.f()"); await until("!!(dl&&dl.opts)"); await adv(.5); await shot('of'); await ev("dlgEnd(0)"); await adv(.6); await shot('og'); await until("!!dl"); await adv(.3); await shot('oh'); await talk(pick=1); print('ros',await ev("[S.ros,scn,pl.x,pl.z,S.quiet]"),await ev("goal()")); await adv(.3); await shot('oi')
        await ev("void go('room',-1.2,.6,PI-.5)"); await adv(1.4); await until(play); await ev("void report()"); await talk(); print('od',await ev("[S.od,S.money]"),await ev("goal()"))
        await ev("void report()"); await talk(); await ev("void go('bsh',.6,.6,PI)"); await adv(1.4); await until(play); await ev("void oscTalk()"); await talk()
        await ev("void go('town',-9,8.5,-PI/2)"); await adv(1.4); await until(play); await pos(-10.6,8.5,-PI/2); await shot('oj'); await use('Go in'); await adv(1.5); print(await ev("scn"))
        await ev("toTitle();resume()"); await adv(.6); print('saved',await ev("[S.ros,S.od]"))
        await b.close()
asyncio.run(main())
''')
open('/home/claude/test/t38r.py','w').write(pre+body+'''
        # caught moving
        await toyard(); await talk("S.yg===1"); await ev("K.KeyW=1"); await until("mode==='cut'",20); await adv(.7); await shot('u0'); await until("mode==='over'"); print(await ev("$('#over p').textContent")); await ev("K.KeyW=0;$('#again').click()"); await adv(1); print('retry',await ev("[scn,mode,S.rz,S.ros,!!ROU]"))
        # standing still is safe
        await toyard(); await talk("S.yg===1"); await adv(14); print('still',await ev("[mode,S.yg]"))
        await ev("pl.x=18.8"); await adv(.2); await ev("void near.f()"); await until("!!(dl&&dl.opts)"); await ev("dlgEnd(1)"); await until("!!dl"); await adv(.3); await shot('u1'); await talk("dl&&/Oscar Laboux/.test(dl.text)"); await shot('u2'); await talk(); print('ros',await ev("[S.ros]"),await ev("goal()")); await pos(20.9,14.95,PI/2,-.2); await shot('u3'); print(await ev("near&&near.l()"))
        await ev("void go('town',-10,-3,-PI/2)"); await adv(1.4); await until(play); await pos(-10.6,-3,-PI/2); await use('Go in'); await talk()
        await ev("void go('room',-1.2,.6,PI-.5)"); await adv(1.4); await until(play); await ev("void report()"); await until("!!dl"); await ev("dlgEnd(0)"); await until("dl&&dl.opts"); print(await ev("dl.opts")); await ev("dlgEnd(1)")
        for k in range(60):
            await adv(.3)
            if await ev("S.cl>.95"): break
            if await ev("!!dl"): await dlg(0)
        await shot('u4'); await talk("mode==='over'"); print(await ev("$('#over p').textContent"))
        # guessing
        await ev(R); await adv(1); await until(play); await ev("void go('room',-1.2,.6,PI-.5)"); await adv(1.4); await until(play); await ev("void report()"); await talk(pick=1)
        # the board
        await ev("run2={money:90,met:1,hc:1,slept:1,rump:2,debt:1,cv:1,clue:{},q:{}};resume()"); await adv(1); await ev("void go('cab',0,0,PI)"); await adv(1.4); await until(play); await pos(-.6,-.3,PI,.02); await shot('u5'); await ev("Object.assign(cam,{x:-1.2,y:1.6,z:-1.95,yaw:PI,pitch:0,fov:60});mode='x'"); await shot('u6'); await ev("Object.assign(cam,{x:.2,y:1.6,z:-1.95,yaw:PI,pitch:0,fov:60})"); await shot('u7')
        await b.close()
asyncio.run(main())
''')

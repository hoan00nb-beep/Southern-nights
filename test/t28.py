pre=open('/home/claude/test/pre.py').read()
if 'b.close' in pre: pre=pre[:pre.index('        await b.close')]
open('/home/claude/test/t28r.py','w').write(pre+'''
        play="mode==='play'"
        async def pos(x,z,y,p=-.03): await ev(f"pl.x={x};pl.z={z};pl.yaw={y};pl.pitch={p}"); await adv(.12)
        await ev("run2={money:90,sleight:2,social:5,met:1,hc:1,pen:1,br:1,cu:1,slept:1,rump:0,clue:{},q:{}};resume()"); await adv(1)
        await ev("void go('sal',0,5.6,PI)"); await adv(1.5); await until(play)
        await pos(-3.4,3.2,-1.35,-.2); await shot('y1'); await pos(-4.1,5.9,-2.6,-.2); await shot('y2'); await pos(-4.2,3.0,-1.3,-.2); print(await ev("near&&near.l()")); await shot('y3')
        await adv(20); print('heard',await ev("[S.nameK,$('#cap').textContent]"))
        await ev("void wakeUp()"); await dlg(0,'y4'); await dlg(0); await dlg(0); await adv(1); await until("dl&&dl.opts"); print(await ev("dl.opts")); await adv(1); await shot('y5'); await dlg(1); await dlg(0); await until("dl&&dl.opts"); print(await ev("dl.opts")); await dlg(0); await adv(4); await shot('y6'); await dlg(0,'y7'); await dlg(0); await dlg(0,'y8')
        await ev("S.nameK=0;toTitle();run2={money:90,met:1,hc:1,pen:1,slept:1,clue:{},q:{}};resume()"); await ev("void go('sal',0,5.6,PI)"); await adv(1.5); await until(play); await ev("void wakeUp()"); await dlg(0); await dlg(0); await dlg(0); await until("dl&&dl.opts"); print('not heard',await ev("dl.opts"))
        # judge in place
        await ev("toTitle()"); await ev("void start()"); await adv(.5); await ev("Object.assign(rider,{x:0,z:6});pl.yaw=0;Object.assign(cam,{x:0,z:1,yaw:0,pitch:.1,fov:50});mode='cut'"); await shot('y9')
        await b.close()
asyncio.run(main())
''')

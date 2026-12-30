pre=open('/home/claude/test/pre.py').read()
if 'b.close' in pre: pre=pre[:pre.index('        await b.close')]
open('/home/claude/test/t30r.py','w').write(pre+'''
        play="mode==='play'"
        async def pos(x,z,y,p=-.03): await ev(f"pl.x={x};pl.z={z};pl.yaw={y};pl.pitch={p}"); await adv(.12)
        await ev("run2={money:90,sleight:2,social:5,met:1,hc:1,pen:1,br:1,cu:1,slept:1,rump:0,clue:{},q:{}};resume()"); await adv(1)
        await ev("void go('sal',0,5.6,PI)"); await adv(1.5); await until(play)
        await pos(1.2,3.6,.35); await shot('x1'); await pos(-3.6,3.2,-.75,-.08); await shot('x2'); await pos(1.8,-1.0,2.55,-.08); await shot('x3')
        await pos(-4.6,2.9,PI,-.12); await shot('x4'); await pos(5.9,.9,PI,-.12); await shot('x5'); await pos(-5.6,-3.6,-2.4,-.1); await shot('x6'); await pos(-5.9,-1.4,-1.7,-.05); await shot('x7')
        await ev("void chat(MP[2])"); await dlg(0,'x8'); await until(play)
        await ev("void go('lob',0,1.0,PI)"); await adv(1.5); await until(play); await pos(-1.2,.2,PI+.05,-.05); await shot('x9')
        await ev("void go('bsh',.2,2.2,PI)"); await adv(1.5); await until(play); await pos(.3,1.6,PI-.2,-.08); await shot('xa'); await ev("void haircut()"); await adv(1.6); await shot('xb')
        await ev("toTitle();resume()"); await adv(.6); await ev("void go('doc',0,2.4,PI)"); await adv(1.5); await until(play); await pos(.3,1.6,PI-.1,-.08); await shot('xc')
        await ev("void go('cel',0,-9.0,PI)"); await adv(1.5); await ev("S.wall=1;S.cutr=1"); await adv(.3); await shot('xd')
        await ev("toTitle()"); await adv(.5); await shot('xe')
        await saloon(); await pos(1.6,-1.5,PI+.6); await shot('xf')
        await b.close()
asyncio.run(main())
''')

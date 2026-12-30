pre=open('/home/claude/test/pre.py').read()
if 'b.close' in pre: pre=pre[:pre.index('        await b.close')]
open('/home/claude/test/t35r.py','w').write(pre+'''
        play="mode==='play'"
        await g.set_viewport_size({'width':620,'height':620})
        async def pos(x,z,y,p=-.03): await ev(f"pl.x={x};pl.z={z};pl.yaw={y};pl.pitch={p}"); await adv(.12)
        await ev("run2={money:90,sleight:2,social:5,met:0,hc:0,rump:0,clue:{},q:{}};resume()"); await adv(1)
        await ev("void go('lob',0,1.0,PI)"); await adv(1.5); await until(play)
        await pos(-1,3.5,2.2); await shot('l0'); await pos(3,3.6,2.1); await shot('l1'); await pos(5,4.2,PI,.1); await shot('l2'); await pos(5,1.6,PI,.25); await shot('l3'); await pos(5,-2.2,PI,.1); await shot('l4'); await pos(3.2,-1,2.3); await shot('l5')
        await b.close()
asyncio.run(main())
''')

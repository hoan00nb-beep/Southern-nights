pre=open('/home/claude/test/pre.py').read()
if 'b.close' in pre: pre=pre[:pre.index('        await b.close')]
open('/home/claude/test/t31r.py','w').write(pre+'''
        play="mode==='play'"
        await ev("run2={money:90,met:1,hc:1,pen:1,br:1,cu:1,slept:1,clue:{},q:{}};resume()"); await adv(1)
        await ev("void go('doc',0,2.4,PI)"); await adv(1.5); await until(play); await ev("pl.x=.9;pl.z=1.2;pl.yaw=PI-.45"); await adv(.2); await shot('q2')
        await ev("pl.x=.2;pl.z=0;pl.yaw=-.85"); await adv(.2); await shot('q3'); await ev("pl.x=-2.9;pl.z=1.6;pl.yaw=-.3"); await adv(.2); await shot('q4'); print('prompt',await ev("near&&near.l()"))
        await ev("pl.x=.6;pl.z=1.3;pl.yaw=PI;pl.pitch=-.2"); await adv(.2); await shot('q5')
        await b.close()
asyncio.run(main())
''')

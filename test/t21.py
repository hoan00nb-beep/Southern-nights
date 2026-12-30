pre=open('/home/claude/test/pre.py').read()
if 'b.close' in pre: pre=pre[:pre.index('        await b.close')]
open('/home/claude/test/t21r.py','w').write(pre+'''
        await ev("run2={money:90,sleight:2,social:5,met:1,hc:1,pen:1,br:1,cu:1,slept:1,rump:2,debt:1,jn:1,clue:{},q:{}};resume()"); await adv(1)
        await ev("scn='cab';mode='cut';Object.assign(cam,{x:-.6,y:1.6,z:-1.3,yaw:PI,pitch:0,fov:60,roll:0,sx:0,sy:0});dark=1;tw=[]"); await shot('c0')
        await b.close()
asyncio.run(main())
''')

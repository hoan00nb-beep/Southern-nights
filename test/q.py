import re
s=open('/home/claude/test/t32r.py').read();i=s.index("        await pos(9,14.6")
s=s[:i]+'''        print(await ev("JSON.stringify(COL.filter(c=>c[1]>13&&c[3]>11&&c[2]<20))") if await ev("typeof COL!=='undefined'") else 'nocol')
        await ev("pl.x=16.5;pl.z=17.6;pl.yaw=PI;K.KeyW=1")
        for i in range(12): await adv(.25); print(await ev("[pl.x,pl.z]"))
        await b.close()
asyncio.run(main())
'''
open('/home/claude/test/qr.py','w').write(s)

pre=open('/home/claude/test/pre.py').read()
if 'b.close' in pre: pre=pre[:pre.index('        await b.close')]
open('/home/claude/test/t34r.py','w').write(pre+'''
        await g.set_viewport_size({'width':420,'height':560})
        import os
        await saloon(); hid="document.querySelectorAll('#g>div:not(.bar),#act').forEach(e=>e.hidden=true)"
        await ev("dark=1.5;for(const p of Object.values(PE))p.hide=1;Object.assign(rider,{x:0,z:1,yaw:0,y:0,pose:'stand',hold:null,hy:0,hp:0,lean:0,J:null,aR:null,aL:null});Object.assign(cam,{x:.3,y:1.75,z:3.5,yaw:Math.PI+.12,pitch:-.02,fov:40});mode='x';void say(rider.name,'x'.repeat(900))")
        for i in range(6): await adv(1.3); await ev(hid); await shot(f'q_{i}')
        await ev("dl=null;rider.hide=1;1")
        P=[('tul','Tully'),('dol','Dol'),('drk','LM'),('m4','raw')]
        # mouths up close
        async def fc(setup,n,d=.75):
            await ev(setup); await adv(.4); await ev(f"(()=>{{const p=window.tp,h=headPos(p);Object.assign(cam,{{x:h[0]+sin(p.yaw+.25)*{d},y:h[1],z:h[2]+cos(p.yaw+.25)*{d},fov:38}});Object.assign(cam,aim(cam,[h[0],h[1]-.02,h[2]]))}})()"); await adv(.05); await ev(hid); await shot(n)
        b0="x:0,z:1,yaw:0,y:0,pose:'stand',hide:0,J:null,lean:0,hp:0"
        await fc("tp=rider;Object.assign(tp,{hide:0,smile:1.1,mo:1});","r_0",.95)
        await fc("rider.hide=1;tp=PE.drk;Object.assign(tp,{"+b0+",smile:1.1,mo:1});","r_1",.85)
        await fc("PE.drk.hide=1;tp=MP[4];Object.assign(tp,{"+b0+",f:FC.raw,smile:1.2,mo:1,gape:.35});","r_2")
        await fc("MP[4].hide=1;asCut();tp=kell;Object.assign(tp,{"+b0+"});scn='sal';PE.kk=kell;dl={who:'Mr. Sly',text:'x'.repeat(900),i:0,opts:null,r(){},b:0};1","r_3")
        await fc("Object.assign(cam,{x:.5,y:1.3,z:3.2,yaw:PI+.22,pitch:-.03,fov:46});1","r_4",2.3)
        await fc("kell.hide=1;tp=PE.tul;dl.who='Tully Crane';dl.i=0;dl.done=0;Object.assign(tp,{"+b0+"});1","r_5")
        os.system('cd /home/claude/test && montage q_?.png r_?.png -tile 6x -geometry 310x+2+2 m2.png')
        await b.close()
asyncio.run(main())
''')

pre=open('/home/claude/test/pre.py').read()
if 'b.close' in pre: pre=pre[:pre.index('        await b.close')]
open('/home/claude/test/t33r.py','w').write(pre+'''
        await g.set_viewport_size({'width':420,'height':560})
        await saloon(); await ev("dark=1.6;window.tp=PE.m3;for(const p of Object.values(PE))if(p!==tp)p.hide=1;rider.hide=1;Object.assign(tp,{x:0,z:1,yaw:0,pose:'stand',y:0,hide:0,home:[0,1,0,'stand']});Object.assign(cam,{x:.35,y:1.35,z:3.1,yaw:Math.PI+.17,pitch:-.05,fov:42});mode='x'")
        ks=await ev("Object.keys(PO)")
        import os
        for i,k in enumerate(ks):
            await ev(f"(()=>{{const q=PO['{k}'],v=typeof q==='function'?q(1):q;tp.aR=v;tp.aL={{clasp:PO.clasp,crossA:PO.crossB,knead:PO.knead2(1),wide:PO.wide,shrug:PO.shrug,vest:PO.vest,belt:PO.belt}}['{k}']||PO.hang}})()"); await adv(1.2)
            await ev("document.querySelectorAll('#g>div:not(.bar)').forEach(e=>e.hidden=true)"); await shot(f'po_{i:02d}')
        os.system('cd /home/claude/test && montage '+' '.join(f"-label {k} po_{i:02d}.png" for i,k in enumerate(ks))+' -tile 9x -geometry 210x+2+2 m1.png')
        await b.close()
asyncio.run(main())
''')

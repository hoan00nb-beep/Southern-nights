pre=open('/home/claude/test/pre.py').read()
if 'b.close' in pre: pre=pre[:pre.index('        await b.close')]
open('/home/claude/test/t29r.py','w').write(pre+'''
        await ev("run2={money:90,sleight:2,social:5,met:1,hc:1,pen:1,br:1,cu:1,slept:1,rump:0,clue:{},q:{}};resume()"); await adv(1)
        await ev("""window.SHOWF=(p,o={},full=1)=>{scn='lob';mode='cut';$('#hud').hidden=true;$('#mute').hidden=true;cap('');const k={...p};for(const q of ['tuft','tash','specs','ribbon','round','fingers','straw','bun','hat','star','wrapK','noeyes','nk','es','skirt','long','sk','_g','_s','_m','hatc','drape','seam','blink','acc','dress','slv','glove','garter','mourn','cuff','gring','pants','fat','limb'])rec[q]=undefined;Object.assign(rec,k,{J:null,x:0,y:0,z:0,yaw:.22,pose:'stand',lean:0,hp:0,hr:0,hy:0,tip:0,hide:0,walk:0,aR:null,aL:null,hold:null,gape:0,look:null,sk:null},o);dl=null;dark=1;$('#fade').style.opacity=0;const h=headPos(rec);Object.assign(cam,{x:h[0],y:h[1]-.03,z:h[2]+.95,yaw:PI,pitch:0,roll:0,fov:32,sx:0,sy:0});if(full){Object.assign(cam,{y:1.05,z:h[2]+2.6,fov:46});rec.pants=k.pants;rec.yaw=.35;cam.y=1.0}}""")
        L=[('rider','{mo:0,smile:.3}'),('rider','{mo:.6,smile:1}'),('rider','{mo:1,smile:1.2,gape:.6}'),('PE.dol','{}'),('PE.tul','{}'),('PE.cor','{}'),('PE.drk','{h:1}'),('MP[0]','{}'),('MP[1]','{}'),('MP[2]','{}'),('MP[3]','{}'),('MP[4]','{}'),('osc','{}'),('REC0','{}'),('kell','{f:KF[0],tash:1,specs:1,lens:0,smile:.5,mo:0}'),('kell','{f:KF[1],tash:0,specs:0,smile:.9,mo:.5,hat:"hat",hatc:[.2,.15,.13]}'),('kell','{f:KF[1],tash:0,specs:0,smile:0,mo:0}'),('MP[4]','{f:FC.raw,mo:1,smile:1.3,gape:.1}')]
        await ev("window.REC0={...rec}")
        for i,(a,o) in enumerate(L):
            await ev(f"SHOWF({a},{o})"); await shot('w%02d'%i)
        await b.close()
asyncio.run(main())
''')

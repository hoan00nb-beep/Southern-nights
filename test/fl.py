import sys
pre=open('/home/claude/test/pre.py').read()
if 'b.close' in pre: pre=pre[:pre.index('        await b.close')]
body='''
        play="mode==='play'"
        await ev("run2={money:90,sleight:2,social:5,met:0,hc:0,rump:0,door:4,cv:1,clue:{},q:{}};resume()"); await adv(1); await until(play)
        js="""([x,z,y,p,n])=>{Object.assign(cam,{x,z,y:1.62+FL(x,z),yaw:y,pitch:p,roll:0,fov:62,sx:0,sy:0});const L=[];let A=null;const w=()=>{const b=new Uint8Array(W*H*4);gl.readPixels(0,0,W,H,gl.RGBA,gl.UNSIGNED_BYTE,b);return b};let bad=0,tot=0;for(let k=0;k<n;k++){cam.x=x+.0021*k*Math.cos(y);cam.z=z-.0021*k*Math.sin(y);render();const B=w();if(A){for(let i=0;i<B.length;i+=4){const d=Math.abs(B[i]-A[i])+Math.abs(B[i+1]-A[i+1])+Math.abs(B[i+2]-A[i+2]);if(d>70)bad++;tot++}}A=B}return bad/tot*100}"""
        V={'cel':[(0,1,PI,-.05),(1.4,-.5,2.2,-.1),(-1,0,-2.3,-.1),(0,-1.5,0,.1),(1.5,-2.5,1.4,-.1)],'lob':[(-1,3.5,2.2,-.05),(5,4.2,PI,.1),(0,1,PI,-.05),(3,-2,.6,-.1)],'hall':[(0,2,PI,-.1),(0,-5,0,-.1)],'doc':[(0,2.4,PI,-.05),(-2,-1,1.2,-.1)],'bsh':[(.2,3,PI,-.05)],'my':[(0,2,PI,-.05)],'room':[(0,2,PI,-.05)],'cab':[(0,2.4,PI,-.05)],'sal':[(0,5.5,PI,-.03),(-3,3,-.8,-.05),(4,-1,2.4,-.05)],'town':[(0,10,PI,0),(5,5,.8,0),(17,15,1,-.2),(-6,0,-1.2,0)],'out':[(0,2,0,0)]}
        for s,P in V.items():
            await ev(f"scn='{s}';mode='x';if(scn==='doc')asDoc();if(scn==='cel')inCel();rider.hide=1;void 0"); r=[]
            for q in P: r.append(round(await ev(js,[*q,10]),2))
            print(s,r)
        await b.close()
asyncio.run(main())
'''
for n,f in(('old','v23.html'),('new','index.html')):open(f'/home/claude/test/fl_{n}.py','w').write(pre.replace('game/index.html','game/'+f)+body)

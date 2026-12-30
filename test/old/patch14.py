p='/home/claude/game/index.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100])
    s=s.replace(a,b)
i=s.index("if(p.seam){if(!p.open)");j=s.index("\nif(!p.noeyes&&!(p.f===FC.raw))",i)
s=s[:i]+"""if(p.seam)for(const c of SEAM){const m=mul(hd,T(c[0],c[1],c[2]),RZ(c[3]));draw(MS.cube,'white',mul(m,T(0,-.002,0),Sc(.0165,.0035,.006)),[.33,.06,.05]);if(c[4])draw(MS.cube,'white',mul(m,T(0,-.011,0),RZ(.15),Sc(.0036,.022,.008)),[.05,.02,.02])}"""+s[j:]
r("MP[4].seam=1;MP[4].f0=MP[4].f;","MP[4].seam=1;MP[4].f0=MP[4].f;\nconst SEAM=Array.from({length:29},(_,i)=>{const a=.2+i/28*(PI-.4),pt=b=>{let x=.9*cos(b),y=.08-.93*sin(b);const l=hypot(x,y);if(l>.96){x*=.96/l;y*=.96/l}const q=skull(MP[4].f0,{gape:0,smile:1},x,y,sqrt(1-x*x-y*y));return[q[0]*1.012,q[1]-.002,q[2]+.002]},q=pt(a),n=pt(a+.05);return[...q,atan2(n[1]-q[1],n[0]-q[0])+PI,i%2]});")
r("const nk=xf(bodyM(n).t,[0,.645,.03]),lo={x:cam.x,y:nk[1]-.16,z:cam.z};await camTo(1.4,{...lo,...aim(lo,nk),fov:15,sy:-.1});","const nk=xf(bodyM(n).hd,[.02,-.125,.07]),lo={x:cam.x,y:nk[1]-.1,z:cam.z};await camTo(1.4,{...lo,...aim(lo,nk),fov:17,sy:-.12});")
open(p,'w').write(s)
i=s.rindex('<script>')+8;open('/tmp/a.js','w').write(s[i:s.rindex('</script>')])
t=open('t18.py').read();a=t.index("        await ev(R); await adv(1); await pos(0,14.2,0)");b=t.index("        await ev(\"void go('sal',0,5.6,PI)\")");c=t.index("await until(\"S.peel>.1\")")
open('t19.py','w').write(t[:a]+"        await ev(R); await adv(1); await ev('S.cab=1')\n"+t[b:c]+"\n        await b.close()\nasyncio.run(main())\n")

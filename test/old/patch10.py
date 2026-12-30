p='/home/claude/game/index.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100])
    s=s.replace(a,b)
def cut(a,b,new):
    global s
    assert s.count(a)==1,(s.count(a),a[:80])
    i=s.index(a);j=s.index(b,i);s=s[:i]+new+s[j:]
r("drk:F('#c0845e','#8b8172',{mouth:1,old:6,nose:1.9,rx:.126,ry:.15,rz:.132,chin:1.2,gaunt:.8,taper:.9,brow:1.5,sock:17,sd:.85,","drk:F('#a08c6e','#3d372f',{mouth:1,old:7,nose:1.2,rx:.116,ry:.16,rz:.128,chin:1.5,gaunt:1.25,taper:.75,brow:1.3,sock:24,sd:.97,")
r("coat:[.55,.4,.1],pants:[.22,.3,.17],shirt:[.4,.12,.09],hat:'slouch',hatc:[.42,.13,.09]","coat:[.36,.27,.09],pants:[.17,.19,.13],shirt:[.26,.09,.08],hat:'slouch',hatc:[.15,.1,.085]")
r("()=>g.soft([[.087,-.01],[.055,.1],[.012,.2],[.001,.21]],9,ONE,2))}),","()=>g.soft([[.087,-.02],[.06,.035],[.001,.05]],9,ONE,2))}),")
cut("draw(MS.tube,'fur',mul(hd,T(0,-.115,.075),RX(-.18),Sc(.17,.2,.07))","draw(MS.ball,'white',mul(hd,T(q*.15","""for(let i=0;i<7;i++){const q=(i-3)/3;draw(MS.tube,'fur',mul(hd,T(q*.05,-.152+q*q*.03,.075-q*q*.03),RZ(q*.16),RX(-.12+sin(i*3)*.1),Sc(.022,.15+.09*((i*37)%5)/5,.018)),[.42,.38,.32])}for(let i=0;i<8;i++){const a=PI*(.4+i/7*1.2);draw(MS.limb,'fur',mul(hd,T(sin(a)*.113,.06,cos(a)*.118),RY(a),RX(.06),Sc(.03,.2+.05*(i%3),.01)),[.3,.27,.22])}
draw(MS.tube,'white',mul(hd,T(0,.045,.128),RX(-.62),Sc(.036,.088,.042)),[sk[0]*.98,sk[1]*.9,sk[2]*.86]);draw(MS.ball,'white',mul(hd,T(0,-.035,.176),Sc(.02,.024,.02)),[sk[0]*.98,sk[1]*.82,sk[2]*.78]);for(const q of[-1,1]){""")
r("draw(MS.ball,'white',mul(hd,T(0,-.018,.158),Sc(.03,.03,.042)),[sk[0]*1.05,sk[1]*.72,sk[2]*.68])}","}")
r("Sc(.022,.075,.03)),sk)}}","Sc(.018,.062,.026)),sk)}}")
r("if(!town&&!S.seat&&!S.nt&&S.fill>.02)","if(S.rs){li[2]=[cam.x+.1,cam.y-.55,cam.z,3.1,1.9,1.35,.8];li[0]=[li[0][0],li[0][1],li[0][2],8,.35,.28,.14]}else if(!town&&!S.seat&&!S.nt&&S.fill>.02)")
r("async function ripped(){const q=LM;S.quiet=1;","async function ripped(){const q=LM;S.quiet=1;S.rs=1;")
r("async function taken(){const q=LM;","async function taken(){const q=LM;S.rs=1;")
r("S.sp=0;S.rump=2;","S.sp=0;S.rs=0;S.rump=2;")
r("},t=>t*t);\n$('#fade').style.opacity=1;shake=0;A.drone(0,.02)","},t=>t*t*.6+t*.4);\n$('#fade').style.opacity=1;shake=0;A.drone(0,.02)")
r("await tween(.62,t=>{S.sp=t;","await tween(.95,t=>{S.sp=t;")
open(p,'w').write(s)
t=open('t16.py').read()
a=t.index("        for i in range(48):");b=t.index("        await adv(.5); await shot('2end')")
t=t[:a]+'''        await adv(2.0); await shot('100')
        async def go(): 
            await until("!!dl",20)
            await adv(.9); await ev("dl.done||dlgFull();dlgEnd(0)")
        await until("S.hole"); await adv(.3); await shot('101'); await until("!!dl",20); await adv(.6); await shot('102'); await go(); await adv(.8); await shot('103'); await go(); await adv(1.5); await shot('104'); await until("!!dl",20); await adv(.5); await shot('105'); await go()
        await until("S.sp>.05",20); await shot('106'); await adv(.2,.03); await shot('107'); await adv(.25,.03); await shot('108'); await adv(.2,.03); await shot('109')
        await until("S.rump===2"); await until("+$('#fade').style.opacity<.05",12); await shot('110'); await until("!!dl",15); await shot('111'); await go(); await until(play)
'''+t[b:]
open('t16.py','w').write(t)

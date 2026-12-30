# TONIGHT: item 6 (Sly's tell must be seen every time) and item 18 (dead Sly no longer "dabs")
p='/home/claude/game/index.html';s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
# 6: the tell fired on every false bid already, but it was a few red pixels for about a second. Bigger ember, a glow you can't miss, light on his face, held longer
rep("draw(MS.ball,'white',mul(m,T(0,.074,0),Sc(.0088)),[lerp(.34,.74,f),lerp(.32,.19,f),lerp(.31,.08,f)],.42*c);",
    "draw(MS.ball,'white',mul(m,T(0,.074,0),Sc(.0088+.0075*c)),[lerp(.34,1.9,f),lerp(.32,.55,f),lerp(.31,.12,f)],min(1,1.6*c));p.cgT=xf(m,[0,.078,0]);")
rep("const to=pick([1,2,3]),mv=t=>{if(to===1)p.hy=.22*t;else if(to===2)p.hp=.02+.12*t;else p.hr=.12*t},hold=max(.55,1.05-.2*(W[0]+W[1]));",
    "const to=pick([1,2,3]),mv=t=>{if(to===1)p.hy=.22*t;else if(to===2)p.hp=.02+.12*t;else p.hr=.12*t},hold=max(.95,1.25-.1*(W[0]+W[1]));")
rep("if(lie){for(let k=0;k<5;k++)A.n(.03,.07,5200,3000,'highpass',.1+k*.15+R(0,.06));","if(lie){for(let k=0;k<6;k++)A.n(.035,.13,5200,3000,'highpass',.1+k*.15+R(0,.06));")
rep("if(scn==='town'&&S.yg&&mode==='play'){const P=yPts();if(P)for(const[kk,c,K]of",
    "if(!kell.hide&&kell.cig>.03&&kell.cgT&&(scn==='cel'||scn==='doc'||scn==='my')){const c=kell.cig*(calm?1:.86+.14*sin(tm*17));B(kell.cgT,.03+.045*c,[1.7*c,.5*c,.1*c]);B(kell.cgT,.13*c,[.42*c,.1*c,.02*c])}\nif(scn==='town'&&S.yg&&mode==='play'){const P=yPts();if(P)for(const[kk,c,K]of")
rep("if(S.lh>0)li[min(5,li.length)]=lanLi();","if(S.lh>0)li[min(5,li.length)]=lanLi();if(!kell.hide&&kell.cig>.03&&kell.cgT&&scn==='cel'){const c=kell.cig;li[min(5,li.length)]=[kell.cgT[0],kell.cgT[1]+.02,kell.cgT[2]+.12,1.3,2.6*c,.85*c,.3*c]}")
# 18: how he lies when he's dead. One hand on the hole in his chest, the other arm down by his side
rep("flEnd(kell,'back');kell.aL=[.62,1.9,.1,-.9,.1,.5,.2,0];","flEnd(kell,'back');kell.aR=[.05,.4,.42,.35,0,0,.45,0];{const a=rch(kell,xf(bodyM(kell).t,[.05,.3,.2]),1,.25);kell.aL=[a[0],a[1],a[2],a[3],.05,-.9,.25,0]}")
open(p,'w').write(s);print('p180 ok',len(s))

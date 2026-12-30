# TONIGHT item 20: the black hole in the middle of the Judge's smile. The dark sheet behind his teeth bulged forward in the middle, 2 cm behind them; half way into a smile the teeth are still pulled back 3 cm, so the middle ones went behind it. The middle of the sheet is flat now and sits behind the teeth at every point of the smile.
p='/home/claude/game/index.html';s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
rep("const TN=[1,1,1];o.tn=TN;\no.leg=",
    "const TN=[1,1,1];o.tn=TN;\n/* the dark behind his teeth: flat across the middle, and always behind them */{const m=M.mouth;for(let i=0;i<m.nv;i++)if(m.a[i*11+2]>.094)m.a[i*11+2]=.094;up(m)}\no.leg=")
open(p,'w').write(s);print('p186 ok',len(s))

p='/home/claude/game/index.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:160]);s=s.replace(a,b)
# out of matches and no bottle: that's it. He comes straight for you, and there's no getting up the ladder
r("else if(MO.hunt){MO.hunt+=dt;if(MO.hunt>2.5){","else if(MO.hunt){MO.hunt+=dt;const no=!MO.got;if(no&&MO.hunt>5){MO.hunt=0;void morDie(1);return}if(MO.hunt>(no?1.8:2.5)){")
r("l=hypot(dx,dz),s=min(l,1.0*dt);u.x+=","l=hypot(dx,dz),s=min(l,(no?1.6+2.2*(MO.hunt-1.8):1)*dt);u.x+=")
r("MO.hs2=.75;","MO.hs2=no?max(.24,.6-.13*(MO.hunt-1.8)):.75;")
r("if(at(0,6.4,1.5,.55))near=","if(at(0,6.4,1.5,.55)&&(MO.got||MO.left>0||MO.lit>0))near=")
open(p,'w').write(s)

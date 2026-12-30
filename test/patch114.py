p='/home/claude/game/index.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:200]);s=s.replace(a,b)
# it's the same water that's out in the swamp
r("z=-1.5+1.265*a,Z=-1.5+1.265*b;g.quad([5.24-x,0,z],[5.24+x,0,z],[5.24+X,0,Z],[5.24-X,0,Z],ONE)}});","z=-1.5+1.265*a,Z=-1.5+1.265*b,P=[[5.24-x,0,z],[5.24+x,0,z],[5.24+X,0,Z],[5.24-X,0,Z]];for(const m of[0,1,2,0,2,3]){const v=P[m];g.v.push(...v,0,1,0,v[0]*.62+.1,v[2]*.62+.3,...ONE)}}});")
r("mixd(nt?.94:.62,()=>draw(tubW,'white',T(0,y,0),nt?[.12,.17,.16]:[.36,.47,.42]));","mixd(nt?.97:.93,()=>draw(tubW,'water',T(0,y,0),nt?[.8,.95,.9]:[.98,1.05,.88]));")
i=s.index("for(const o of[0,.11]){const v=(u-.12-o)/.6;");j=s.index("}\n/* yours: a bed",i)
s=s[:i]+"for(const o of[0,.11]){const v=(u-.12-o)/.6;if(v>0&&v<1&&!calm)mixd(.75*(1-v),()=>draw(ripM,'white',mul(T(5.24,y+.002,-2.52),Sc(.03+.19*v)),[.5,.6,.52],.2))}"+s[j:]
r("lerp(.765,y,q*q),z)","lerp(.765,y,q*q),-2.52)") if "lerp(.765,y,q*q),z)" in s else None
r("5.24,.87,-3)),.31,.024);pipe(T(5.24,.79,-2.69)","5.24,.87,-3)),.48,.024);pipe(T(5.24,.79,-2.52)")
r("at(T(5.24,.775,-2.69)","at(T(5.24,.775,-2.52)");r("at(T(5.24,.872,-2.69)","at(T(5.24,.872,-2.52)")
r("[[.8,.8,.73]],[.415","[[.8,.8,.73]],[.415") if 0 else None
# slime at the water line, and what it left when it was higher
r("[.45,.315,1.215,[.8,.8,.73]],[.415,.31,1.2,[.62,.56,.42]],[.38,.305,1.19,[.76,.77,.7]]","[.47,.317,1.22,[.79,.8,.72]],[.435,.313,1.21,[.5,.52,.34]],[.4,.308,1.195,[.3,.34,.2]]")
r("/* the tap */","""/* it's grown things */
for(const[z,l,b,k]of[[-.62,.2,.016,0],[-.68,.34,.012,1],[-2.12,.27,.015,1],[-2.2,.13,.011,0]]){const P=[[4.99,.41],[4.925,.5],[4.905,.602],[4.86,.612],[4.812,.6],[4.803,.56],[4.804,.6-l*.6],[4.812,.6-l]],c=k?[.24,.29,.15]:[.3,.36,.18];for(let i=0;i<P.length-1;i++){const[a,e]=P[i],[f,h]=P[i+1],o=t=>.006*sin(t*.9+z*9)*t,w=i===P.length-2?b*.3:b;W.quad([a,e,z-b+o(i)],[a,e,z+b+o(i)],[f,h,z+w+o(i+1)],[f,h,z-w+o(i+1)],c)}}
for(let i=0;i<34;i++){const a=(i*.618)%1,z=-.45-a*2.1,y=.44+((i*.37)%1)**2*.11,e=i%3?1:-1;W.box(5.24+e*(.309+(y-.44)*.09),y,z,.008,.012,.016,i%2?[.36,.44,.2]:[.28,.35,.17])}
/* the tap */""")
r("\"at(T(5.24\"","") if 0 else None
# lily pads
r("/* the tap drips */","""for(const[x,z,q,a]of[[5.4,-.72,.085,.4],[5.11,-.98,.055,2],[5.38,-1.98,.06,4],[5.08,-2.2,.075,5.2]])draw(padM,'white',mul(T(x,y+.004,z),RY(a+(calm?0:.1*sin(tm*.5+a))),Sc(q)),nt?[.17,.26,.14]:[.3,.42,.2]);
/* the tap drips */""")
r("const tubW=mk(","const padM=mk(g=>{for(let i=0;i<9;i++){const a=.35+i/9*5.6,b=.35+(i+1)/9*5.6;for(const v of[[0,0,0],[cos(a),.05,sin(a)],[cos(b),.05,sin(b)]])g.v.push(...v,0,1,0,.5,.5,...(v[0]||v[2]?[1,1,1]:[.7,.75,.7]))}}),tubW=mk(")
open(p,'w').write(s)

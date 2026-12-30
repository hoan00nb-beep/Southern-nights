p='/home/claude/game/index.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:200]);s=s.replace(a,b)
# a real tub: a rim, an inside, a drain, a tap, and water in it
r("W.box(5.24,0,-1.5,.84,.58,2.7,[.8,.82,.78]);W.quad([4.9,.585,-.25],[5.6,.585,-.25],[5.6,.585,-2.75],[4.9,.585,-2.75],[.1,.11,.11]);",
"""{const E=[.86,.88,.84],H=[/* y, half width, half length, color */[0,.36,1.26,E],[.1,.385,1.3,E],[.53,.405,1.335,E],[.575,.42,1.35,E],[.592,.4,1.33,E],[.585,.345,1.27,E],[.54,.325,1.235,E],[.45,.315,1.215,[.8,.8,.73]],[.415,.31,1.2,[.62,.56,.42]],[.38,.305,1.19,[.76,.77,.7]],[.2,.265,1.07,[.74,.78,.74]],[.13,.17,.93,[.7,.74,.7]]].map(([y,a,b,k])=>[tubR(y,a,b),k]);
for(let i=0;i<H.length-1;i++)for(let j=0;j<TUBN;j++){const q=(j+1)%TUBN,A=H[i][0],B=H[i+1][0];W.quad(A[j],A[q],B[q],B[j],H[i+1][1])}
{const h=z=>.215*(1-abs(z)**(2/.42))**(.42/2);for(let i=0;i<12;i++){const a=-1+i/6,b=-1+(i+1)/6,x=h(a)||.001,X=h(b)||.001,z=-1.5+.985*a,Z=-1.5+.985*b;W.quad([5.24-x,.13,z],[5.24+x,.13,z],[5.24+X,.13,Z],[5.24-X,.13,Z],[.7,.74,.7])}}
/* the drain, and rust running down to it */
at(T(5.24,.134,-2.2),()=>W.lathe([[.045,0],[.03,.004],[.001,.004]],8,[.1,.09,.08]));W.quad([5.225,.137,-2.24],[5.255,.137,-2.24],[5.25,.139,-2.46],[5.23,.139,-2.46],[.6,.5,.36]);
/* the tap */
const N=[.92,.9,.8],pipe=(m,l,a,k=N)=>at(m,()=>W.lathe([[a,0],[a,l]],8,k)),Z=m=>mul(m,RX(PI/2));
pipe(Z(T(5.24,.87,-3)),.31,.024);pipe(T(5.24,.79,-2.69),.09,.024);at(T(5.24,.775,-2.69),()=>W.lathe([[.001,0],[.03,.0],[.03,.02]],8,N));at(T(5.24,.872,-2.69),()=>W.lathe([[.026,0],[.001,.018]],8,N));
for(const x of[5.1,5.38]){at(Z(T(x,.87,-3)),()=>W.lathe([[.045,0],[.045,.012],[.018,.03],[.018,.09],[.026,.1],[.001,.112]],9,N));for(const a of[.4,.4+PI/2]){const c=[cos(a)*.055,sin(a)*.055];W.quad([x-c[0]-.008*sin(a),.87-c[1]+.008*cos(a),-2.9],[x-c[0]+.008*sin(a),.87-c[1]-.008*cos(a),-2.9],[x+c[0]+.008*sin(a),.87+c[1]-.008*cos(a),-2.9],[x+c[0]-.008*sin(a),.87+c[1]+.008*cos(a),-2.9],[.82,.8,.7])}}}
""")
r("/* yours: a bed, a washroom with a dead mirror, and a curtain */","""/* the bathtub, as a loop of points */
const TUBN=20,tubR=(y,a,b)=>Array.from({length:TUBN},(_,i)=>{const q=(i+.5)/TUBN*2*PI,c=cos(q),n=sin(q),e=.42;return[5.24+a*Math.sign(c)*abs(c)**e,y,-1.5+b*Math.sign(n)*abs(n)**e]}),TUBY=.415;
const tubW=mk(g=>{const N=14,h=z=>.345*(1-abs(z)**(2/.42))**(.42/2);for(let i=0;i<N;i++){const a=-1+2*i/N,b=-1+2*(i+1)/N,x=h(a)||.001,X=h(b)||.001,z=-1.5+1.265*a,Z=-1.5+1.265*b;g.quad([5.24-x,0,z],[5.24+x,0,z],[5.24+X,0,Z],[5.24-X,0,Z],ONE)}});
/* you can see down into it, a little */
function tubDraw(){const nt=S.nt||S.tub?1:0,b=calm?0:.0015*sin(tm*1.3),y=TUBY+b,mixd=(k,f)=>{gl.enable(gl.BLEND);gl.blendColor(0,0,0,k);gl.blendFunc(gl.CONSTANT_ALPHA,gl.ONE_MINUS_CONSTANT_ALPHA);gl.depthMask(false);f();gl.depthMask(true);gl.disable(gl.BLEND)};
mixd(nt?.94:.62,()=>draw(tubW,'white',T(0,y,0),nt?[.12,.17,.16]:[.36,.47,.42]));
/* the tap drips */
const u=(tm%3.1)/3.1,z=-2.69;if(!calm&&u<.12){const q=u/.12;draw(MS.ball,'white',T(5.24,lerp(.765,y,q*q),z),null)}
for(const o of[0,.11]){const v=(u-.12-o)/.6;if(v>0&&v<1&&!calm)mixd(.5*(1-v),()=>{const R=.03+.24*v;for(let i=0;i<18;i++){const a=i/18*2*PI,X=5.24+cos(a)*R,Z=max(-2.68,z+sin(a)*R);if(abs(X-5.24)<.3)draw(MS.cube,'white',mul(T(X,y+.001,Z),RY(-a),Sc(.006,.002,R*.36)),[.8,.92,.88],.25)}})}}
/* yours: a bed, a washroom with a dead mirror, and a curtain */""")
r("draw(MS.ball,'white',T(5.24,lerp(.765,y,q*q),z),null)","draw(MS.ball,'white',mul(T(5.24,lerp(.765,y,q*q),z),Sc(.008,.014,.008)),[.8,.92,.88],.3)")
r("if(S.tub){const q=S.tub;sirenDraw(q);","if(S.tub){const q=S.tub;sirenDraw(q);tubDraw();")
r("doorHand(S.dh);if(S.vt)person(kell);","doorHand(S.dh);if(!S.tub&&S.cur>.02)tubDraw();if(S.vt)person(kell);")
open(p,'w').write(s)

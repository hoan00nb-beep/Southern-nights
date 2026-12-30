import json,re
p='/home/claude/game/index.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:150]);s=s.replace(a,b)
M=json.load(open('/home/claude/up/m/models.json'));F=json.load(open('/home/claude/up/fonts.json'));USE=['barrel', 'barrelh', 'barrelw', 'bed', 'bench', 'bottle', 'bull', 'chair', 'chestb', 'chestt', 'crate', 'locker', 'paper1', 'paper2', 'paper3', 'piano', 'pick', 'ptable', 'stump', 'table', 'tower', 'wagon', 'well', 'wheel'];M['m']={k:v for k,v in M['m'].items() if k in USE}
# ---------------- fonts, in the page itself so they always load
s=re.sub(r'<link[^>]*fonts\.googleapis[^>]*>\n?','',s);s=re.sub(r'<link[^>]*(gstatic|googleapis)[^>]*>\n?','',s)
face=''.join("@font-face{font-family:'%s';src:url(data:font/woff;base64,%s) format('woff');%sfont-display:block}\n"%(('Fell' if k=='FellI' else k),v,'font-style:italic;' if k=='FellI' else '') for k,v in F.items())
i=s.index('<style>')+7;s=s[:i]+'\n'+face+s[i:]
r("font:18px/1.4 'IM Fell English',Georgia,serif","font:19px/1.4 Fell,Georgia,serif")
r("17px \"IM Fell English\",Georgia,serif","17px Fell,Georgia,serif");r("F=\"'IM Fell English',Georgia,serif\"",'F="Fell,Georgia,serif"')
r(".scr h1{margin:0;font-weight:400;font-size:clamp(46px,13vw,104px)",".scr h1{margin:0;font-weight:400;font-family:Rye,Georgia,serif;font-size:clamp(40px,11.4vw,98px)")
r("<style>\n.pf{","<style>\n#go,#again,#crb{font-family:Rye,Georgia,serif}#dlg h2{font-family:FellSC,Georgia,serif}#credits h2,#jour h2,#pause h2{font-family:FellSC,Georgia,serif}#jour h1{font-family:Hand,Georgia,serif}\n.pf{")
# signs: every shop paid a different painter
r("function signTex(name,text,sub,w=256,h=64){","const SFN={sgS:['Rye',.92],sgB:['Sanc',1.18],sgH:['Smok',1.35],sgG:['FellSC',1.12],sgU:['Goth',1.12],sgF:['Rye',.86],sgM:['Rye',.98]};\nfunction signTex(name,text,sub,w=256,h=64){const[fn,fz]=SFN[name]||['Fell',1];")
r("x.font=`bold ${sub?h*.44:h*.55}px Georgia,serif`;x.fillText(text,","x.font=`${(sub?h*.44:h*.55)*fz}px ${fn},Georgia,serif`;x.fillText(text,")
i=s.index("function signTex(");j=s.index("signTex('sgS'",i);b=s[i:j];b=b.replace("x.font=`bold ${h*.27}px Georgia,serif`","x.font=`${h*.29}px FellSC,Georgia,serif`").replace("x.font=`bold ${h*.29}px Georgia,serif`","x.font=`${h*.3}px FellSC,Georgia,serif`");s=s[:i]+b+s[j:]
# headstones, posters, notes
r("x.font=f+'px Georgia,serif'","x.font=f.replace('bold ','')*1.12+'px FellSC,Georgia,serif'") if 0 else r("x.font=f+'px Georgia,serif'","x.font=f+'px FellSC,Georgia,serif'")
r("x.font='bold 25px Georgia,serif'","x.font='bold 27px FellSC,Georgia,serif'")
r("x.font='bold 17px Georgia,serif';x.fillText('VISAGE'","x.font='bold 19px Hand,Georgia,serif';x.fillText('VISAGE'")
r("x.font='italic 12px Georgia,serif'","x.font='bold 13px Hand,Georgia,serif'")
r("x.font=`bold ${z}px Georgia,serif`;x.fillStyle=c;x.fillText(t,w/2,y,m)};T('WANTED',40,56","x.font=`${z}px ${z>30?'Rye':'FellSC'},Georgia,serif`;x.fillStyle=c;x.fillText(t,w/2,y,m)};T('WANTED',40,50")
r("x.font='italic bold 15px Georgia,serif'","x.font='bold 16px Hand,Georgia,serif'")
r("x.font='bold 13px Georgia,serif';x.fillText('WANTED'","x.font='12px Rye,Georgia,serif';x.fillText('WANTED'")
# paint anything with words on it again, once the letters are here
r("function tex(name,w,h,paint,rep=true){","const TXT=[];\nfunction tex(name,w,h,paint,rep=true){if(/\\.font|fillText/.test(paint+''))TXT.push([name,w,h,paint]);")
r("/* real surfaces laid over","setTimeout(()=>{if(document.fonts&&document.fonts.load)Promise.all(['Rye','Fell','FellSC','Sanc','Smok','Goth','Hand'].map(f=>document.fonts.load('20px '+f))).then(()=>{for(const[n,w,h,paint]of TXT){const c=document.createElement('canvas');c.width=w;c.height=h;paint(c.getContext('2d'),w,h);gl.bindTexture(gl.TEXTURE_2D,TX[n]);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,c);if(!(w&w-1)&&!(h&h-1)&&w>2)gl.generateMipmap(gl.TEXTURE_2D)}TX.fn=1}).catch(()=>{})});\n/* real surfaces laid over")
# ---------------- new surfaces: wool, linen, twill, leather, bare wood, iron, stone
r("const PIX={","const PIX={"+''.join('"%s":"%s",'%(k,v) for k,v in M['t'].items()))
r("setTimeout(()=>{for(const k in PIX){","for(const k of['wool','linen','twill','leath','grain','iron','stone','canv','pX','pS','blot'])tex(k,4,4,(x,w,h)=>{x.fillStyle=k==='blot'?'#fff':'#ccc';x.fillRect(0,0,w,h)});\nsetTimeout(()=>{for(const k in PIX){")
# what people are wearing
i=s.index("function person(p){");j=s.index("\nfunction ",i+20)
c=0;e=i
while True:
    ch=s[e]
    if ch=='{':c+=1
    elif ch=='}':
        c-=1
        if c==0:e+=1;break
    e+=1
b=s[i:e];n=len(re.findall(r'(?<![\w.])draw\(',b));b=re.sub(r'(?<![\w.])draw\(','dr(',b)
b=b.replace("function person(p){","const HATT={parson:'wool',bowl:'wool',topper:'wool',pipe:'wool',cap:'wool',bonn:'linen'};\nfunction person(p){const dr=(m,t,M,k,e)=>draw(m,t==='cloth'?k&&(k===p.pants||k===p.mud)?'twill':k&&(k===p.shirt||k===p.slv)?'linen':k&&k===p.dress?p.ct||'linen':k&&k===p.hatc?HATT[p.hat]||'leath':p.ct||'wool':t,M,k,e);",1)
b=b.replace("dr(MS.shoe,'white'","dr(MS.shoe,'leath'")
s=s[:i]+b+s[e:];print('person draws',n)
# the weave has to run once around a sleeve, not four times
for a,c in [("[.41,-.95],[.3,-1.03],[.001,-1.05]],9,ONE,2))","[.41,-.95],[.3,-1.03],[.001,-1.05]],9,ONE,.5))"),("[1,1,1],2,3);g.quad(u[i],u[j],w[j],w[i],[1,1,1],2,1)","[1,1,1],.8,1);g.quad(u[i],u[j],w[j],w[i],[1,1,1],.8,.3)"),("[.13,.545],[.075,.58],[.001,.59]],14,ONE,3)","[.13,.545],[.075,.58],[.001,.59]],14,ONE,1)"),("[.168,.505],[.1,.57],[.001,.6]],14,ONE,3)","[.168,.505],[.1,.57],[.001,.6]],14,ONE,1)"),("[.205,-.47],[.215,-.72]],9,ONE,2,-.12,PI+.12)","[.205,-.47],[.215,-.72]],9,ONE,1,-.12,PI+.12)"),("[.205,-.47],[.215,-.72]],9,ONE,2,PI-.12,2*PI+.12)","[.205,-.47],[.215,-.72]],9,ONE,1,PI-.12,2*PI+.12)"),("[.3,-.5],[.345,-.83]],14,ONE,4)","[.3,-.5],[.345,-.83]],14,ONE,1.5)"),("[.15,.56],[.08,.6],[.001,.61]],16,ONE,3)","[.15,.56],[.08,.6],[.001,.61]],16,ONE,1)"),("[.305,.37],[.312,.2]],14,ONE,4)","[.305,.37],[.312,.2]],14,ONE,1.5)")]:r(a,c)
r("g.v.push(...p,...q,.5,.5,...c(k))","g.v.push(...p,...q,p[0]*7,p[2]*7+p[1]*5,...c(k))")
# ---------------- the prop box: Lucian Pavel's western objects
r("function scene(build){","/* ready-made props. Each one carries its own colours and gets wrapped in the game's own wood, iron and cloth */\nconst MDL="+json.dumps(M['m'],separators=(',',':'))+r""";
const b64=(q,T)=>{const a=atob(q),u=new Uint8Array(a.length);for(let i=0;i<a.length;i++)u[i]=a.charCodeAt(i);return T?new T(u.buffer):u};
for(const k in MDL)for(const g of MDL[k].g){g[2]=b64(g[2],Int16Array);g[3]=b64(g[3])}
function md(G,n,x,y,z,a=0,o={}){const D=MDL[n],q=o.s||1,Q=Array.isArray(q)?q:[q,q,q],k=o.k||[.6,.5,.46],f=D.m/32767,lo=D.s[1]/2;at(mul(T(x,y,z),RY(a),RX(o.rx||0),RZ(o.rz||0),Sc(...Q)),()=>{for(const[t,c,V,K,uv]of D.g){if(o.no===t)continue;const O=G(o.t&&o.t[t]||t).v,kk=t==='pX'||t==='pS'?o.kp||[.8,.72,.62]:o.kt&&o.kt[t]||k;for(let i=0;i<c;i++){const L=[0,1,2].map(j=>[V[i*9+j*3]*f,V[i*9+j*3+1]*f,V[i*9+j*3+2]*f]),P=L.map(p=>xf(bm,p)),N=norm(cross(sub(P[1],P[0]),sub(P[2],P[0]))),m=norm(cross(sub(L[1],L[0]),sub(L[2],L[0]))),A=abs(m[0])>abs(m[1])&&abs(m[0])>abs(m[2])?[2,1]:abs(m[1])>abs(m[2])?[0,2]:[0,1];
/* the grain runs the long way down every board */let b=0,E=0;for(let j=0;j<3;j++){const e=sub(L[(j+1)%3],L[j]),l=hypot(...e);if(l>b){b=l;E=abs(e[A[0]]*Q[A[0]])>=abs(e[A[1]]*Q[A[1]])?0:1}}const off=((i>>1)*.37)%1,w=1-.1*((i>>1)*7%5)/4;
for(let j=0;j<3;j++){const u=uv?uv[i*6+j*2]:L[j][A[E]]*Q[A[E]]*.9+off,v=uv?uv[i*6+j*2+1]:L[j][A[1-E]]*Q[A[1-E]]*2+off*2;const C=o.kc&&o.kc[t];O.push(...P[j],...N,u,v,...(C?C.map(q=>q*1.25*w):[0,1,2].map(q=>K[i*3+q]/255*k0(kk,q,w))))}}}})}
const k0=(k,i,w)=>k[i]*1.28*w;
function scene(build){""")
r("function layers(g){const by=new Map;for(const t in g){","function layers(g){const by=new Map;for(const t in g){if(/^(grain|iron|canv|stone|pX|pS|blot)$/.test(t))continue;")
s=s.replace('["white",','["blot",') # model groups only
open(p,'w').write(s)

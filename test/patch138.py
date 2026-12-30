# preview only: heavy-lidded pixel eyes in place of the dot eyes. v98 -> /home/claude/gameeyes/index.html
s=open('/home/claude/game/index.html').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:60]);s=s.replace(a,b)
rep("let SLYE=0;const CATE=1.1,",r"""let HOOD=1;const HOODG=["..rRRRRRrrm.....",".mdDDDDRRrmm....","mdDKKKKDDdmmm...",".mDKKKKKDddmm...","..mdDDDddmmm....","....mmmmm......."],HOODC={m:[.72,.6,.52],r:[.66,.42,.36],R:[.52,.28,.22],d:[.5,.37,.28],D:[.38,.26,.18],K:[.29,.18,.12]};
for(const s of[-1,1])tex('hood'+(s<0?'R':'L'),16,8,(x,W,H)=>{x.clearRect(0,0,W,H);HOODG.forEach((row,j)=>[...row].forEach((ch,i)=>{const c=HOODC[ch];if(!c)return;x.fillStyle='rgb('+c.map(v=>round(v*255))+')';x.fillRect(s<0?i:15-i,1+j,1,1)}))},false);
const hoodTint=(f,p)=>f.hsk||(f.hsk=typeof f.skin==='string'?[1,3,5].map(i=>parseInt(f.skin.slice(i,i+2),16)/255):p.sk||[.75,.58,.46]);
let SLYE=0;const CATE=1.1,""")
rep("draw(MS.ball,'white',sh?mul(M,Sc(g*2,g*.3,g*.7)):mul(M,Sc(g,g,g*.8)),[.014,.011,.012])}};",
    "if(HOOD){draw(EYEQ,q<0?'hoodR':'hoodL',mul(M,T(-q*gx,-gy,.004),Sc(1.6,sh?1.4:2,1.6)),hoodTint(f,p));continue}draw(MS.ball,'white',sh?mul(M,Sc(g*2,g*.3,g*.7)):mul(M,Sc(g,g,g*.8)),[.014,.011,.012])}};")
rep("<title>Southern Nights</title>","<title>Southern Nights (eyes test)</title>")
open('/home/claude/gameeyes/index.html','w').write(s);print(len(s))

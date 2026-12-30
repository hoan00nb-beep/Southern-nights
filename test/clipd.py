# walks through every skip and every line of a scene, and lists any part of a person that is inside a wall, chair, table...
import asyncio,sys,json,subprocess
from playwright.async_api import async_playwright
A,B,T=int(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3])
JS=r"""async([A,B,T])=>{window.HOLD=1;TST=1;let sd=5;Math.random=()=>{sd=(sd*16807)%2147483647;return sd/2147483647};
const NAME=new Map();for(const k in MS)NAME.set(MS[k],k);let P=null,CU=null,R=null;const d0=draw,p0=person;
person=p=>{P=p;p0(p);P=null};draw=(m,t,M=ID,k=ONE,em=0)=>{if(R){if(P){let v=m.v,nm=NAME.get(m),n=m.n;if(m.b===SQV){nm='limb';v=SQF.slice(0,m.n*11)}if(!nm){for(const q in HM)if(HM[q]===m)nm='hand'}if(!nm)nm=m.tn?'head':'other';if(v&&em<.5)R.push([P,nm,v,M,k])}else if(m.bx&&!SG.has(m))for(const b of m.bx)CU.push([mul(M,b[0]),...b.slice(1)]);}d0(m,t,M,k,em)};
const inv=M=>{const[a,b,c,,d,e,f,,g,h,i]=M,A_=e*i-f*h,B_=f*g-d*i,C_=d*h-e*g,D=a*A_+b*B_+c*C_;if(abs(D)<1e-12)return null;const t=[M[12],M[13],M[14]],r=[[A_/D,(c*h-b*i)/D,(b*f-c*e)/D],[B_/D,(a*i-c*g)/D,(c*d-a*f)/D],[C_/D,(b*g-a*h)/D,(a*e-b*d)/D]];const n=[hypot(a,b,c),hypot(d,e,f),hypot(g,h,i)];return{r,t,n}};
const SG=new Set;for(const s in SC)for(const[t,m]of SC[s].g)SG.add(m);const SB={};const boxes=()=>{const L=[];for(const s of new Set([scn,(SC.sal===SC[scn]?'sal':scn)])){if(!SB[s]){SB[s]=[];for(const[t,m]of SC[s].g)for(const b of m.bx||[])SB[s].push(b)}L.push(...SB[s])}return[...L,...CU]};
const prep=b=>{if(b.i!==undefined)return b;b.i=inv(b[0]);let lo=[1e9,1e9,1e9],hi=[-1e9,-1e9,-1e9];for(let q=0;q<8;q++){const p=xf(b[0],[q&1?b[4]:b[1],q&2?b[5]:b[2],q&4?b[6]:b[3]]);for(let j=0;j<3;j++){lo[j]=min(lo[j],p[j]);hi[j]=max(hi[j],p[j])}}b.lo=lo;b.hi=hi;b.sz=b.i?[(b[4]-b[1])*b.i.n[0],(b[5]-b[2])*b.i.n[1],(b[6]-b[3])*b.i.n[2]]:[0,0,0];return b};
const OUT={};let at='';
const look1=()=>{R=[];CU=[];render();const r=R,c=CU;R=null;const BX=boxes().map(prep).filter(b=>b.i&&min(...b.sz)>.012&&!(max(...b.sz)<.13));
for(const[p,nm,v,M,k]of r){const W=[];let lo=[1e9,1e9,1e9],hi=[-1e9,-1e9,-1e9];for(let i=0;i<v.length;i+=11){const q=xf(M,[v[i],v[i+1],v[i+2]]);W.push(q);for(let j=0;j<3;j++){lo[j]=min(lo[j],q[j]);hi[j]=max(hi[j],q[j])}}
for(const b of BX){if(b.lo[0]>hi[0]||b.hi[0]<lo[0]||b.lo[1]>hi[1]||b.hi[1]<lo[1]||b.lo[2]>hi[2]||b.hi[2]<lo[2])continue;let dm=0,n=0;const{r:q,t,n:s}=b.i;for(const w of W){const a=w[0]-t[0],e=w[1]-t[1],f=w[2]-t[2],X=a*q[0][0]+e*q[0][1]+f*q[0][2],Y=a*q[1][0]+e*q[1][1]+f*q[1][2],Z=a*q[2][0]+e*q[2][1]+f*q[2][2];if(X<=b[1]||X>=b[4]||Y<=b[2]||Y>=b[5]||Z<=b[3]||Z>=b[6])continue;n++;dm=max(dm,min((X-b[1])*s[0],(b[4]-X)*s[0],(Y-b[2])*s[1],(b[5]-Y)*s[1],(Z-b[3])*s[2],(b[6]-Z)*s[2]))}
if(dm>.012||(n>2&&n/W.length>.3)){if(window.DBG)window.DBG(p,nm,v,M,b,dm);const key=scn+' | '+(p.name||p.short||'?')+' | '+nm+' | '+b.sz.map(v=>v.toFixed(2)).join('x')+' @'+[0,1,2].map(j=>((b.lo[j]+b.hi[j])/2).toFixed(2)).join(','),o=OUT[key]||(OUT[key]={d:0,n:0,f:0,at:''});o.f++;if(dm>=o.d){o.d=dm;o.n=n/W.length;o.at=at+' '+mode}}}}};
const L=[];for(let g=0;g<JG.length;g++)for(const[k,n]of JG[g][1])if(k!=='cash')L.push([g,k,n]);
let hd=0;for(const[g,k,n]of L.slice(A,B)){openMenu(1);document.querySelector(`[data-g="${g}"]`).click();const b=document.querySelector(`[data-j="${k}"]`);if(!b)continue;b.click();for(let i=0;i<T/.05;i++){step(.05);for(let z=0;z<5;z++)await null;if(dl&&(hd+=.05)>.9){hd=0;dlgFull();dlgEnd(0)}at=n+' '+(i*.05).toFixed(1);if(i%8===0)look1()}}
return OUT}"""
JS=JS.replace('const OUT={};','''const OUT={};const LG=[];window.DBG=(p,nm,v,M,b,dm)=>{if(LG.length>40||dm<.02)return;let best=null,bd=0;for(let i=0;i<v.length;i+=11){const L=[v[i],v[i+1],v[i+2]],w=xf(M,L);if(w[0]>b.lo[0]&&w[0]<b.hi[0]&&w[2]>b.lo[2]&&w[2]<b.hi[2]&&w[1]>b.lo[1]&&w[1]<b.hi[1]&&b.hi[1]-w[1]>bd){bd=b.hi[1]-w[1];best=L}}LG.push([p.name,nm,bd.toFixed(3),best&&best.map(q=>q.toFixed(3)).join(),p.J.L.map(q=>q.toFixed(2)).join(' '),p.J.R.map(q=>q.toFixed(2)).join(' '),!!p.mc,p.J.w.toFixed(2)].join(' | '))};window.LG=LG;''')

async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=await (await b.new_context(viewport={'width':300,'height':200})).new_page();g.on('pageerror',lambda e:print('ERR',str(e)[:500]))
    await g.goto('file:///home/claude/bp/audit.html',wait_until='domcontentloaded');await g.wait_for_timeout(1500)
    o=await g.evaluate(JS,[A,B,T]);json.dump(o,open('/tmp/clip_%d.json'%A,'w'));print(chr(10).join(await g.evaluate('LG')));await b.close()
asyncio.run(main())

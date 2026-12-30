import asyncio,sys,json
from playwright.async_api import async_playwright
s=open('/home/claude/game/index.html').read()
k="gl.bufferData(gl.ARRAY_BUFFER,new Float32Array(this.v),gl.STATIC_DRAW);return{b,n:this.v.length/11}}"
assert s.count(k)==1;s=s.replace(k,k.replace("n:this.v.length/11}","n:this.v.length/11,v:this.v}"))
open('/home/claude/game/_a.html','w').write(s)
JS=r"""async([RUNS])=>{window.HOLD=1;TST=1;const hits={};let inP=null,cap=null,segs=[];const D0=draw,P0=person;
const pos=(m,M)=>{const v=m.v,o=new Float32Array(v.length/11*3);for(let i=0,j=0;i<v.length;i+=11,j+=3){const x=v[i],y=v[i+1],z=v[i+2];o[j]=M[0]*x+M[4]*y+M[8]*z+M[12];o[j+1]=M[1]*x+M[5]*y+M[9]*z+M[13];o[j+2]=M[2]*x+M[6]*y+M[10]*z+M[14]}return o};
const ST=new Map();
window.draw=function(m,t,M=ID,k,em){if(cap&&!inP&&!mir&&m.v&&t!=='sky'&&m.n<60000){let P;if(M===ID){P=ST.get(m);if(!P){P=pos(m,ID);ST.set(m,P)}}else if(m.n<6000)P=pos(m,M);if(P)cap.push([P,t,M===ID?0:hypot(M[0],M[1],M[2])+hypot(M[4],M[5],M[6])])}return D0.apply(this,arguments)};
window.person=function(p){const o=inP;inP=p;try{const r=P0.apply(this,arguments);if(cap&&!p.hide&&!mir&&p.J&&!p.drape){const B=bodyM(p),t=B.t,h=xf(B.hd,[0,0,0]),nk=xf(t,[0,.56,0]),pv=xf(t,[0,.03,0]),A=(n,a,b)=>segs.push([p.name||'?',n,a,b]);A('head',nk,xf(B.hd,[0,.1,.0]));A('torso',pv,nk);
for(const s of[-1,1]){const[u,e,ou,tw]=s>0?p.J.L:p.J.R,b=mul(t,T(s*SHW(p)*p.w,p.round?.475:.5,0),RZ(s*ou),RX(-u)),E=mul(b,T(0,-.3,0),RY(s*tw),RX(-max(.02,e))),n=s<0?'R':'L';A('upper arm '+n,xf(b,[0,-.06,0]),xf(E,[0,0,0]));A('forearm '+n,xf(E,[0,0,0]),xf(E,[0,-.27,0]));const H=s<0?p.HM:p.HL;if(H)A('hand '+n,xf(H,[0,0,0]),xf(H,[0,-.12,0]))}
if(!(p.J.k>.5)){const fl=p.fl,h0=fl?fl.h:B.hip;if(!p.flo&&!fl)A('legs',xf(B.r,[0,h0,0]),xf(B.r,[0,.16,0]))}}return r}finally{inP=o}};
const cr=(P,i,a,d)=>{const x0=P[i],y0=P[i+1],z0=P[i+2],e1x=P[i+3]-x0,e1y=P[i+4]-y0,e1z=P[i+5]-z0,e2x=P[i+6]-x0,e2y=P[i+7]-y0,e2z=P[i+8]-z0,px=d[1]*e2z-d[2]*e2y,py=d[2]*e2x-d[0]*e2z,pz=d[0]*e2y-d[1]*e2x,dt=e1x*px+e1y*py+e1z*pz;if(abs(dt)<1e-9)return false;const f=1/dt,tx=a[0]-x0,ty=a[1]-y0,tz=a[2]-z0,u=(tx*px+ty*py+tz*pz)*f;if(u<0||u>1)return false;const qx=ty*e1z-tz*e1y,qy=tz*e1x-tx*e1z,qz=tx*e1y-ty*e1x,v=(d[0]*qx+d[1]*qy+d[2]*qz)*f;if(v<0||u+v>1)return false;const t=(e2x*qx+e2y*qy+e2z*qz)*f;return t>0&&t<1?t:false};
const test=run=>{cap=[];segs=[];try{render()}catch(e){hits['EXC '+e.message]=[1,run]}const C=cap;cap=null;for(const[P,tx,sz]of C){let x0=1e9,x1=-1e9,y0=1e9,y1=-1e9,z0=1e9,z1=-1e9;for(let i=0;i<P.length;i+=3){if(P[i]<x0)x0=P[i];if(P[i]>x1)x1=P[i];if(P[i+1]<y0)y0=P[i+1];if(P[i+1]>y1)y1=P[i+1];if(P[i+2]<z0)z0=P[i+2];if(P[i+2]>z1)z1=P[i+2]}const small=max(x1-x0,y1-y0,z1-z0)<.42;
for(const[n,l,a,b]of segs){if(small&&!/torso|head/.test(l))continue;const X0=min(a[0],b[0]),X1=max(a[0],b[0]),Y0=min(a[1],b[1]),Y1=max(a[1],b[1]),Z0=min(a[2],b[2]),Z1=max(a[2],b[2]);if(X1<x0||X0>x1||Y1<y0||Y0>y1||Z1<z0||Z0>z1)continue;const d=[b[0]-a[0],b[1]-a[1],b[2]-a[2]];for(let i=0;i<P.length;i+=9){if(max(P[i],P[i+3],P[i+6])<X0||min(P[i],P[i+3],P[i+6])>X1||max(P[i+1],P[i+4],P[i+7])<Y0||min(P[i+1],P[i+4],P[i+7])>Y1||max(P[i+2],P[i+5],P[i+8])<Z0||min(P[i+2],P[i+5],P[i+8])>Z1)continue;const t=cr(P,i,a,d);if(t===false)continue;const w=a.map((v,j)=>(v+d[j]*t).toFixed(1)).join(','),k=[run,scn,n,l,tx].join(' | ');const h=hits[k]||(hits[k]=[0,w,tm0.toFixed(1),mode]);h[0]++;break}}}};
let tm0=0;const ad=async(s,run)=>{for(let i=0;i<s/.05;i++){step(.05);tm0+=.05;for(let k=0;k<5;k++)await null;if(dl&&(ad.h=(ad.h||0)+.05)>.6){ad.h=0;dlgFull();dlgEnd(0)}if(run&&i%8===0)test(run)}};
for(const[name,pre,len]of RUNS){tm0=0;run2={money:100,cv:1,met:1,hc:1,pen:1,br:1,cu:1,slept:1,btn:1,rul:1,osq:1,rz:1,ros:1,od:1,doc:1,cutr:1,cel:1,door:4,clue:{},q:{},sv:0,rump:0,jn:0,el:3,cat:1,pk:1,ev:7,tl:2,tr:6,sct:3};resume();await ad(.6);try{await(0,eval)('(async(ad)=>{'+pre+'})')(s=>ad(s,0))}catch(e){hits['EXC '+name+' '+e.message]=[1]}await ad(len,name)}
return JSON.stringify(hits)}"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=await (await b.new_context(viewport={'width':240,'height':160})).new_page();g.on('pageerror',lambda e:print('ERR',str(e)[:300]))
    await g.goto('file:///home/claude/game/_a.html',wait_until='domcontentloaded');await g.wait_for_timeout(1200)
    R=json.load(open(sys.argv[1]));h=json.loads(await g.evaluate(JS,[R]));
    for k,v in sorted(h.items(),key=lambda x:-x[1][0]):
      if v[0]>1:print(v[0],k,v[1:])
    await b.close()
asyncio.run(main())

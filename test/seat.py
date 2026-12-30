import asyncio
from playwright.async_api import async_playwright
s=open('/home/claude/game/index.html').read()
a="layers(g);o.g=Object.entries(g).map(([t,q])=>[t,q.mesh()]);return o}";assert s.count(a)==1
s=s.replace(a,"o.raw=Object.entries(g).map(([t,q])=>[t,Float32Array.from(q.v)]);"+a);open('/home/claude/game/_s.html','w').write(s)
JS="""()=>{const top=(sc,x,z,hi=1.5)=>{let b=0,T='';for(const[t,v]of SC[sc].raw)for(let i=0;i+33<=v.length;i+=33){const A=[v[i],v[i+1],v[i+2]],B=[v[i+11],v[i+12],v[i+13]],C=[v[i+22],v[i+23],v[i+24]],d=(B[2]-C[2])*(A[0]-C[0])+(C[0]-B[0])*(A[2]-C[2]);if(Math.abs(d)<1e-9)continue;const l=((B[2]-C[2])*(x-C[0])+(C[0]-B[0])*(z-C[2]))/d,m=((C[2]-A[2])*(x-C[0])+(A[0]-C[0])*(z-C[2]))/d,n=1-l-m;if(l<0||m<0||n<0)continue;const y=l*A[1]+m*B[1]+n*C[1];if(y<hi&&y>b){b=y;T=t}}return b.toFixed(3)+T};
const P=[['sal','judge',0,-3.42,Math.PI],['sal','Dolores',-4.6,.75,0],['sal','Tully',5.9,-1.75,0],['sal','corner',-7.05,-5.1,Math.PI/2],['sal','little',-5.55,3.4,.3],['sal','mark',2.6,.52,0],['room','judge',rider.x,rider.z,0],['cel','corner',-1.75,.55,.75],['cel','sly',0,-10.75,0],['cab','man',2.05,-1.15,-Math.PI/2],['bsh','you',0,-2.28,Math.PI],['dep','dep',.25,-1,0]];
return P.map(([s,n,x,z,a])=>s+' '+n+' '+[-.2,-.1,0,.1,.2,.3].map(d=>top(s,x+Math.sin(a)*d,z+Math.cos(a)*d)).join(' ')).join('\\n')+'\\n'+JSON.stringify(Object.values(PE).map(p=>[p.name,p.h,p.y]))}"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=await (await b.new_context(viewport={'width':500,'height':300})).new_page();g.on('pageerror',lambda e:print('ERR',str(e)[:300]))
    await g.goto('file:///home/claude/game/_s.html',wait_until='domcontentloaded');await g.wait_for_timeout(1200);print(await g.evaluate(JS));await b.close()
asyncio.run(main())

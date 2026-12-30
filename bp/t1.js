const p=rider;const un=neutral(p,{hold:'lantern'});p.smile=.1;const C=(a,d,y,ty,f)=>({x:sin(a)*d,y,z:cos(a)*d,...aim({x:sin(a)*d,y,z:cos(a)*d},[0,ty,0]),fov:f});
const L=[];studio(p,{cam:C(0,8,1.2,1.2,20),rec:L});const [c,x]=sheet(2000,1100);[0,.7,PI/2,PI].forEach((a,i)=>x.drawImage(studio(p,{w:500,h:1100,cam:C(a,8,1.3,1.25,20)}),i*500,0));
let H0=0,lo=9;for(const r of L){H0=max(H0,r.hi[1]);lo=min(lo,r.lo[1])}console.log('height',H0,lo,'parts',L.length);
for(const r of L)console.log(r.nm+'|'+r.t+'|'+r.k.map(v=>v.toFixed(2))+'|size '+r.hi.map((v,i)=>((v-r.lo[i])*39.37).toFixed(1)).join('x')+'|at '+r.c.map(v=>(v*39.37).toFixed(1)).join(',')+'|tri '+r.tri);
return{'a.jpg':c.toDataURL('image/jpeg',.9)}

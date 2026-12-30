const o={};for(const n in MDL){const D=MDL[n],f=D.m/32767;let lo=[9,9,9],hi=[-9,-9,-9];const V=[];for(const[t,c,v]of D.g)for(let i=0;i<v.length;i+=3){const p=[v[i]*f,v[i+1]*f,v[i+2]*f];V.push(p);for(let j=0;j<3;j++){lo[j]=min(lo[j],p[j]);hi[j]=max(hi[j],p[j])}}o[n]=[...lo,...hi].map(v=>+v.toFixed(3))}
return{'m.json':JSON.stringify(o)}

const W1=520,H1=760,C=(a,d,y,ty,f)=>({x:sin(a)*d,y,z:cos(a)*d,...aim({x:sin(a)*d,y,z:cos(a)*d},[0,ty,0]),fov:f});const[c,x]=sheet(W1*5,H1);let i=0;
for(const[a,y,ty,f]of[[.4,1.3,.95,17],[1.57,1.3,.95,17],[2.8,1.3,.95,17],[.35,1.7,1.65,6],[1.4,1.7,1.65,6]]){const u=neutral(UT);x.drawImage(studio(UT,{w:W1,h:H1,amb:1.4,cam:C(a,8,y,ty,f)}),i++*W1,0);u&&u()}
return{'x.jpg':c.toDataURL('image/jpeg',.88)}

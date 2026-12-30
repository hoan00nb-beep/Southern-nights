const p=rider;neutral(p,{hold:null});p.smile=.1;const C=(a,d,y,ty,f)=>({x:sin(a)*d,y,z:cos(a)*d,...aim({x:sin(a)*d,y,z:cos(a)*d},[0,ty,0]),fov:f});
const [c,x]=sheet(2000,1650);[0,.7,PI/2,PI].forEach((a,i)=>x.drawImage(studio(p,{w:500,h:1000,amb:1.6,cam:C(a,8,1.45,1.35,22)}),i*500,0));
[0,.6,PI/2,PI*.8].forEach((a,i)=>x.drawImage(studio(p,{w:500,h:650,amb:2.6,cam:C(a,6,1.8,1.75,11)}),i*500,1000));
return{'a.jpg':c.toDataURL('image/jpeg',.9)}

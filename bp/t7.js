const W1=440,H1=760,C=(a,d,y,ty,f)=>({x:sin(a)*d,y,z:cos(a)*d,...aim({x:sin(a)*d,y,z:cos(a)*d},[0,ty,0]),fov:f});const[c,x]=sheet(W1*6,H1);
Object.assign(real,{...BPX('jack',FC.rip),f:FC.rip,skirt:1,wrapK:0,noeyes:0,sk:null});for(let i=0;i<6;i++){const u=neutral(real,{aR:null,aL:null,walk:1});for(let k=0;k<30;k++){real.ph+=.12;animate(real,.05)}real.ph=i*PI/3;animate(real,.02);x.drawImage(studio(real,{w:W1,h:H1,amb:1.6,cam:C(i<3?.6:i<5?1.6:2.7,8,1.2,.85,15)}),i*W1,0);u&&u()}
return{'x.jpg':c.toDataURL('image/jpeg',.85)}

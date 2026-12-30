const W1=440,H1=760,C=(a,d,y,ty,f)=>({x:sin(a)*d,y,z:cos(a)*d,...aim({x:sin(a)*d,y,z:cos(a)*d},[0,ty,0]),fov:f});const[c,x]=sheet(W1*6,H1*2);let i=0;const P=(p,o,a,y=1.4,ty=1.3,f=20)=>{const u=neutral(p,o);if(o.walk){for(let k=0;k<30;k++){p.ph+=.12;animate(p,.05)}}x.drawImage(studio(p,{w:W1,h:H1,amb:1.6,cam:C(a,8,y,ty,f)}),(i%6)*W1,(i/6|0)*H1);i++;u&&u()};
const R={aR:null,aL:null};
P(rider,{...R,pose:'sit'},.5);P(rider,{...R,pose:'sit'},1.57);P(rider,{...R,walk:1},.5);P(rider,{...R,walk:1},1.57);P(rider,{...R,walk:1},2.7);P(rider,{aR:[1.5,.2,.1,0,0,0,.2]},.5);
asCut();P(kell,{...R,pose:'sit',htilt:.2},.5);P(kell,{...R,walk:1},1.57);S.cutr=0;S.el=0;asDoc();P(kell,{...R},0);P(kell,{...R,walk:1},1.2);Object.assign(real,{...BPX('jack',FC.rip),f:FC.rip,skirt:1,wrapK:0,noeyes:0,sk:null});P(real,{...R,walk:1},.6);P(real,{...R,pose:'sit'},1.0);
return{'x.jpg':c.toDataURL('image/jpeg',.9)}

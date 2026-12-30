const OFF=11;
const C=(a,d,y,ty,f)=>({x:sin(a)*d,y,z:cos(a)*d,...aim({x:sin(a)*d,y,z:cos(a)*d},[0,ty,0]),fov:f});S.ev=0;S.sv=0;
const list=[['abel',MP[0]],['pell',MP[1]],['cobb',MP[2]],['hale',MP[3]],['nobody',MP[4]],['corner',PE.cor],['dolores',PE.dol],['tully',PE.tul],['hez',PE.drk],['oscar',osc],['desk',rec],['doctor',kell,()=>asDoc()],['sly',kell,()=>asCut()],['under',UT],['cabin',real],['emmett',MP[4],()=>ownFace(1)],['jack',real,()=>{Object.assign(real,{...BPX('jack',FC.rip),f:FC.rip,skirt:1,wrapK:0,noeyes:0,sk:null})}]].slice(+OFF,+OFF+6);
const W1=330,H1=640,[c,x]=sheet(W1*6,H1*2);let i=0;for(const[n,p,f]of list){if(f)f();const un=neutral(p,{hold:null,h:p.h});const col=i%6,row=(i/6|0)*2;const H=p.h*1.95;for(const[k,a]of[[0,.35],[1,PI*.85]]){x.drawImage(studio(p,{w:W1,h:H1,amb:1.3,cam:C(a,8,H*.55,H*.47,15.5*p.h)}),col*W1,(row+k)*H1)}x.fillStyle='#000';x.font='22px sans-serif';x.fillText(n+' h'+p.h,col*W1+8,row*H1+24);un();i++}
return{'cast.jpg':c.toDataURL('image/jpeg',.9)}

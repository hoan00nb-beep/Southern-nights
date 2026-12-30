const out={},H=760,W1=420,list=[[MP[1],0],[MP[1],1.2],[MP[2],.5],[MP[2],PI-.5],[MP[0],.5],[MP[0],PI-.5]];const[c,x]=sheet(W1*6,H);const C=(yaw,dist,y,ty,fov)=>{const px=sin(yaw)*dist,pz=cos(yaw)*dist,d=hypot(px,pz);return{x:px,y,z:pz,yaw:atan2(-px,-pz),pitch:atan2(ty-y,d),fov}};
list.forEach(([p,a],i)=>{const u=neutral(p);x.drawImage(studio(p,{w:W1,h:H,amb:1.3,cam:C(a,5,i<2?1.6:1.5,i<2?1.45:1.25,i<2?14:18)}),i*W1,0);u&&u()});
return{'x.jpg':c.toDataURL('image/jpeg',.9)}

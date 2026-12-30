const A0=13,A1=19;
const C=(a,d,y,ty,f)=>({x:sin(a)*d,y,z:cos(a)*d,...aim({x:sin(a)*d,y,z:cos(a)*d},[0,ty,0]),fov:f});S.ev=0;S.sv=0;
const L=[['judge',rider],['abel',MP[0]],['pell',MP[1]],['cobb',MP[2]],['hale',MP[3]],['nobody',MP[4]],['emmett',MP[4],()=>ownFace(1),()=>ownFace(0)],['corner',PE.cor],['dolores',PE.dol],['tully',PE.tul],['hezekiah',PE.drk],['oscar',osc],['desk',rec],['doctor',kell,()=>{S.cutr=0;asDoc()}],['doctor2',kell,()=>{S.cutr=1;S.el=0;asDoc()}],['sly',kell,()=>asCut()],['undertaker',UT],['cabin',real],['jack',real,()=>Object.assign(real,{...BPX('jack',FC.rip),f:FC.rip,skirt:1,wrapK:0,noeyes:0,sk:null})]].slice(+A0,+A1);
const out={},stats={};
for(const[id,p,pre,post]of L){if(pre)pre();const un=neutral(p,{hold:id==='judge'?'lantern':null,h:p.h});const R=[];studio(p,{w:64,h:64,cam:C(0,8,1,1,20),rec:R});let top=0,bot=9,wx=0;const mats={},parts={};let tri=0;for(const r of R){top=max(top,r.hi[1]);bot=min(bot,r.lo[1]);tri+=r.tri;mats[r.t]=1;parts[r.nm.replace(/ \d+$/,'')]=(parts[r.nm.replace(/ \d+$/,'')]||0)+1}
const H=top,sc=H/2,[c,x]=sheet(2400,900),f=15.5*H/1.95;
/* front, flat, with sizes */{const v=studio(p,{w:480,h:900,amb:1.5,orth:H*.56,cam:C(0,8,H*.5,H*.5,20)});x.drawImage(v,0,0);x.strokeStyle='#7a2a1c';x.fillStyle='#7a2a1c';x.lineWidth=2;x.font='bold 20px Georgia';const ln=(a,b,t,dx=0,dy=-8)=>{const A=v.at(a),B=v.at(b);x.beginPath();x.moveTo(...A);x.lineTo(...B);x.stroke();for(const q of[A,B]){x.beginPath();x.arc(q[0],q[1],4,0,7);x.fill()}x.fillText(t,(A[0]+B[0])/2+dx,(A[1]+B[1])/2+dy)};
const b=p.bp||BLUE[id],sx=H*.265;ln([-sx,0,0],[-sx,top,0],(top*IN).toFixed(1)+" in",8,-200);ln([sx,0,0],[sx,b.joints.hip/IN,0],b.joints.hip.toFixed(1)+" in",-78,0);const sy=H*1.05;ln([-b.joints.shoulders/IN/2,top+.06,0],[b.joints.shoulders/IN/2,top+.06,0],b.joints.shoulders.toFixed(1)+' in',-38,-10)}
/* hero */x.drawImage(studio(p,{w:480,h:900,amb:1.35,cam:C(.5,8,H*.6,H*.48,f)}),480,0);
/* taken apart */{const v=studio(p,{w:640,h:900,amb:1.5,cam:C(.45,8,H*.62,H*.5,f*1.42),exp:r=>[r.c[0]*1.05,(r.c[1]-H*.45)*.4+(r.c[1]>H*.8?.1*H:0),r.c[2]*1.6+(/skin|trunk|head|seat|shoe|hand/.test(r.nm)?0:.12*H)]});x.drawImage(v,960,0)}
/* all the way round */for(let i=0;i<8;i++)x.drawImage(studio(p,{w:200,h:450,amb:1.4,cam:C(i*PI/4,8,H*.55,H*.48,f*1.05)}),1600+(i%4)*200,(i/4|0)*450);
x.fillStyle='#3a2a20';x.font='bold 22px Georgia';[['FRONT, MEASURED',14],['HERO',494],['TAKEN APART',974],['TURNAROUND',1614]].forEach(([t,X])=>x.fillText(t,X,888));
out[id+'.jpg']=c.toDataURL('image/jpeg',.82);stats[id]={top:+(top*IN).toFixed(1),parts:R.length,tri,mats:Object.keys(mats),kinds:parts};un&&un();if(post)post()}
out['stats_'+A0+'.json']=JSON.stringify(stats);return out

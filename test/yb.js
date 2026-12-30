const T=(n,c)=>o.push((c?'ok ':'FAIL ')+n),act=()=>document.querySelector('#act').hidden?'':document.querySelector('#act').textContent,hud=()=>document.querySelector('#yst').textContent;
const at=async(x,z,yaw,pitch)=>{Object.assign(pl,{x,z,yaw,pitch});await w(350)};
const look=async p=>{const a=aim(cam,p);pl.yaw=a.yaw;pl.pitch=a.pitch;await w(350)};
T('fn yBehind',typeof yBehind==='function');if(typeof yBehind!=='function')return o.join(' | ');
T('behind at west',yBehind(15.6,17.5)&&!yBehind(19,17.5)&&!yBehind(16.9,15.6));
S.yt=99;/* keep him counting */
await at(15.2,17.5,PI/2,0);pl.x=16.5;await w(400);T('stops behind his back x='+pl.x.toFixed(2),pl.x>15.9&&pl.x<16.35);T('hud behind: '+hud(),hud()==='Behind him');
const P=yPts();T('pts',P.nape&&P.hand);o.push('nape '+P.nape.map(v=>v.toFixed(2))+' stone-hand target '+P.hand.map(v=>v.toFixed(2))+' his right hand '+WB.hand.map(v=>v.toFixed(2))+' left '+WB.handL.map(v=>v.toFixed(2)));T('right hand on the stone',hypot(WB.hand[0]-YFS[0],WB.hand[2]-YFS[1])<.2&&abs(WB.hand[1]-YFS[2])<.16);
await look(P.nape);T('nape -> '+act(),yLock()===2&&/^Kill him/.test(act()));
await look(P.hand);T('stone hand -> '+act(),yLock()===1&&/^Wound him/.test(act()));
await look([P.nape[0],P.nape[1]+1.2,P.nape[2]]);T('sky -> nothing',yLock()===0);
/* head up while I stand behind him in the open: he never has me */
S.yl=1;S.ya=1;S.yt=3;S.yw=0;await w(2600);T('unseen behind, yg='+S.yg+' yw='+(S.yw||0).toFixed(2),S.yg===1&&!(S.yw>0));
S.yl=1;S.ya=1;S.yt=99;await w(300);await look(yPts().nape);T('nape head up -> '+act(),yLock()===2);o.push('head up: right hand '+WB.hand.map(v=>v.toFixed(2)));T('hand still on the stone, head up',hypot(WB.hand[0]-YFS[0],WB.hand[2]-YFS[1])<.22&&abs(WB.hand[1]-YFS[2])<.2);
/* front */
S.yl=0;S.yt=99;await w(700);await at(18.9,17.6,-PI/2,-.5);await look(yPts().hand);T('front: no wound from there ('+act()+') hud '+hud(),yLock()===0);await at(17.55,18.45,-PI/2,-.3);o.push('side at '+pl.x.toFixed(2)+','+pl.z.toFixed(2));await look(yPts().hand);T('his right side -> '+act(),yLock()===1&&/^Wound him/.test(act()));
await at(19.3,17.5,-PI/2,0);await look(yPts().nape);T('front: no nape',yLock()!==2);
S.yl=1;S.ya=1;S.yt=99;S.yw=-99;await at(18.6,17.5,-PI/2,0);await w(300);await look(yPts().throat);T('front throat -> '+act(),yLock()===2&&/^Kill him/.test(act()));
/* in the open in front with his head up: caught */
S.yw=0;S.yt=99;await at(19.55,17.5,-PI/2,0);o.push("hid "+yHid()+" bh "+yBehind());await w(900);T('seen in front, yg='+S.yg,!S.yg);

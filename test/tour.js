/* ============ the title: nobody's in a hurry, and none of them know you're looking ============ */
let TI=0,TT=-1;const TOUR=[
/* the street, and him in it */
{d:10,s(){scn='town';Object.assign(rider,{J:null,hide:0,x:.1,y:0,z:27,yaw:PI,pose:'stand',walk:0,aR:[.75,1.05,.25],aL:null,hold:'lantern',hy:-.35,smile:.3})},a:[1.25,1.3,31.3,.95,1.68,27,46],b:[.55,1.28,30.6,.7,1.66,27,44]},
/* the regulars */
{d:9,s(){scn='sal';bar1()},a:[4.4,1.75,5.4,-1,1.0,-1.5,52],b:[-1.6,1.5,4.5,-4.3,.95,.4,50],t(u){rider.hy=-.9*ease(clamp((u-.35)/.5))}},
{d:7,s(){scn='sal';bar1()},a:[-3.5,1.15,5.0,-5.55,.86,3.4,46],b:[-3.9,1.05,3.3,-5.6,.9,3.45,40]},
{d:7,s(){scn='sal';bar1()},a:[-4.6,1.35,-2.2,-7.05,1.0,-5.1,44],b:[-5.3,1.25,-3.4,-7.05,1.05,-5.1,40]},
/* a haircut */
{d:9,s(){scn='bsh';S.ch2=1;Object.assign(osc,{...OSC0,J:null,hide:0,ill:0,x:.46,z:-1.72,yaw:PI+.28,hold:'snip'});rider.hide=1},a:[-2.3,1.5,-.2,.1,1.25,-2.3,48],b:[-1.5,1.55,-3.3,.25,1.3,-2.1,48],t(u){Object.assign(you,{x:0,z:-2.28,y:-.02,yaw:PI,pose:'sit',drape:1,hat:null,walk:0});osc.aR=[1.5+.06*sin(tm*1.3),.92+.05*sin(tm*1.9),-.22+.1*sin(tm*.7)];osc.aL=[1.35,1.05,.02];osc.hp=.18}},
/* the hotel */
{d:8,s(){scn='lob';S.ch2=S.hc=1;Object.assign(rec,{J:null,hide:0,x:-1.6,z:-3.35,yaw:0})},a:[2.6,1.6,3.6,-.8,1.25,-3,52],b:[.3,1.5,.9,-1.5,1.3,-3.3,46]},
{d:7,s(){scn='hall';S.ch2=1;rec.hide=1},a:[.15,1.5,2.2,-.05,1.35,-6,56],b:[-.1,1.45,-1.4,0,1.35,-6.3,50]},
/* the law */
{d:7,s(){scn='dep';S.ch2=1;Object.assign(MP[3],{J:null,hide:0,x:.25,z:-.9,y:0,yaw:.12,pose:'sit',stare:0,look:null,hold:null,aR:DHR,aL:DHL,lean:.05,hp:.1,hr:0,hy:0,smile:0})},a:[-2.1,1.5,2.0,.2,1.05,-1,50],b:[-.2,1.35,1.5,.25,1.1,-.95,44]},
/* the cat, looking in on somebody */
{d:9,s(){scn='town';S.ch2=S.od=S.cat=1;rider.hide=1;catPut(0);CAT.t=99},a:[-8.2,1.5,12.6,-12.9,1.35,10.2,48],b:[-10.7,1.35,11.7,-13,1.22,10.5,38]},
{d:8,s(){scn='doc';S.ch2=S.od=1;asDoc();Object.assign(kell,{stare:0,ges:0,hp:.12})},a:[-1.6,1.6,2.2,.5,1.3,-1.4,52],b:[.1,1.5,1.3,.75,1.4,-1.2,44]},
/* where they all end up */
{d:9,s(){scn='town';S.ch2=S.cat=1;rider.hide=1;catPut(3)},a:[15.3,1.9,14.2,20.8,.7,16.2,54],b:[17.6,1.5,18.6,22,.3,15,48]},
/* the road, and the water */
{d:9,s(){scn='out';S.ch2=1;rider.hide=1;MP[4].hide=1;S.sw=0},a:[path(6),1.7,5,path(16),1.6,16,56],b:[path(13),1.6,12.5,path(24),1.6,24,52]},
{d:9,s(){scn='out';S.ch2=1;rider.hide=1;MP[4].hide=1;S.sw=.55;S.si={t:0,k:0,s:0,st:0,i:0,x:SWX+3.4,z:SWZ-1,yaw:PI/2,m:0,up:0,rt:0,seen:0,h:0,smile:.12,mo:0,gape:0,hp:0,hr:0}},a:[-14.5,1.5,30.5,-27,.4,30.2,50],b:[-17.5,.95,30.4,-27.4,.25,30,34],t(u){S.si.k=.55*ease(clamp((u-.4)/.35))}},
/* and him again */
{d:10,s(){scn='room';S.ch2=1;Object.assign(rider,{J:null,hide:0,x:2.1,y:-.1,z:-1.72,yaw:-.75,pose:'sit',walk:0,hold:'lantern',aR:[1,1.1,.1],aL:null,hy:0,smile:.1,stare:1})},a:[-1.4,1.5,1.7,2,1.35,-1.7,48],b:[.75,1.5,-.35,2.05,1.62,-1.68,34],t(u){rider.smile=lerp(.1,1,ease(clamp((u-.4)/.5)))}}],
bar1=()=>{for(const k in PE)PE[k].hide=0;resetLM();Object.assign(PE.cor,{J:null,x:-7.05,z:-5.1,yaw:PI/2,pose:'sit',lean:.18,hp:.2,hide:0,stare:0});for(const m of MP){goHome(m);m.hide=0}Object.assign(rider,{J:null,hide:0,x:0,y:-.02,z:-3.42,pose:'sit',yaw:PI,walk:0,hold:null,aR:[.85,1,.1],aL:[.85,1,.1],smile:.1,hy:0})};
function tour(dt){let q=TOUR[TI];if(TT>=0&&(TT+=dt)>q.d){TI=(TI+1)%TOUR.length;TT=-1;q=TOUR[TI]}
if(TT<0){TT=0;const first=S._t===undefined;S=fresh();S._t=1;S.quiet=0;GL=null;ROU=null;for(const p of[osc,rec,kell,MP[3],MP[4]])p.look=null;Object.assign(rider,{lean:0,hp:0,hr:0,gape:0,mo:0,eb:0,sr:0,still:0,hs:1.14,hy:0});q.s();TT=first?.9:0}
const u=clamp(TT/q.d),e=calm?.5:u,k=q.a.map((v,i)=>lerp(v,q.b[i],e*e*(3-2*e)*.6+e*.4)),tall=innerHeight>innerWidth;if(q.t)q.t(u);
Object.assign(cam,{x:k[0],y:k[1],z:k[2],...aim({x:k[0],y:k[1],z:k[2]},[k[3],k[4]+(tall?0:.12),k[5]]),fov:k[6]+(tall?12:0),sx:0,sy:0,roll:0});
dark=scn==='sal'?1.45:scn==='out'||scn==='hall'?1.2:1.1;$('#fade').style.opacity=TT<.9?1-TT/.9:TT>q.d-.8?1-(q.d-TT)/.8:0;if(scn==='bsh')animate(you,dt)}


window.HOLD=1;TST=1;let sd=SEED;const rnd=()=>{sd=(sd+0x6D2B79F5)|0;let t=Math.imul(sd^(sd>>>15),1|sd);t=(t+Math.imul(t^(t>>>7),61|t))^t;return((t^(t>>>14))>>>0)/4294967296};
/* the game's own dice are loaded the same way every time, so a run can be played back */
let gs=1;const seedG=n=>{gs=(n%2147483646)+1};Math.random=()=>{gs=(gs*48271)%2147483647;return gs/2147483647};
A.init=()=>{};lesson=async(p,x,z,fn)=>{cut(1);await fn(()=>{});cut(0)};let SLYW=1;slyGame=async()=>SLYW;
const adv=async s=>{for(let i=0;i<s/.05;i++){step(.05);for(let k=0;k<5;k++)await null}};
const PH=()=>{const o={};for(const[k,,f]of JR){const v=f();o[k]=v?(v.d?'*'+v.d:v[0]).slice(0,90):''}return o};
const VOL=/^(money|said|ec|clue|q|dq|jl|lg|jo|nch|aw|sleight|social|cv|wh|hyde)$/;const FL=()=>{const s=snap(),o={};for(const k in s)if(!VOL.test(k)&&typeof s[k]!=='object'&&s[k])o[k]=s[k];return o};
const LINES={},WHO={},ENDS={},PROB={},HIDN={};const prob=(k,v)=>{const p=PROB[k]||(PROB[k]={n:0,ex:v});p.n++};
let CUR={ch:[],ln:[],over:null,op:[]},POL=null,LOSE=0;
const everyone=()=>[rider,kell,rec,osc,real,UT,...MP,...Object.values(PE)];
const hear=(who,t)=>{if(!t)return;t=String(t);if(/undefined|NaN|\[object/.test(t))prob('BROKEN TEXT',t);CUR.ln.push(who+': '+t);const k=who+': '+t,ph=CUR.ph||PH(),L=LINES[k]||(LINES[k]={n:0,at:{},ph:{}});L.n++;L.at[scn+' '+(CUR.a||'')]=1;for(const q in ph){const m=L.ph[q]||(L.ph[q]={});m[ph[q]]=(m[ph[q]]||0)+1}};
{const c0=cap;cap=(t,...r)=>{if(t)hear('(thought)',t);return c0(t,...r)}}
let lastD=null;
const settle=async()=>{let t=0,calmT=0;while(t++<2600){if(dl){if(dl!==lastD){lastD=dl;hear(dl.who||'',dl.text);if(dl.opts)for(const o of dl.opts)CUR.op.push(dl.text.slice(0,50)+' > '+o)}let c=0;if(dl.opts&&dl.opts.length>1){c=POL(dl.opts,dl.text,dl.who);CUR.ch.push(dl.opts[c])}dlgFull();await null;dlgEnd(c);await adv(.05);calmT=0;continue}
 if(mode==='over'){const e=$('#over h1').textContent+' / '+$('#over p').textContent;CUR.over=e;ENDS[e]=(ENDS[e]||0)+1;await adv(1);return 2}
 if(mode==='play'&&S.yg){if(LOSE&&(typeof YLOSE==='undefined'||YLOSE)){pl.x=20.2;pl.z=16.55;await adv(.4);continue}const yo=['Cut his hand','Cut his throat'],yc=POL(yo,'He hasn\'t heard you. The razor\'s open in your hand.','');CUR.ch.push(yo[yc]);CUR.op.push('(the ring) > '+yo[0]);CUR.op.push('(the ring) > '+yo[1]);void yCut(yc);await adv(.1);continue}
 if(mode==='play'&&S.chase){if(LOSE){await adv(.3);continue}pl.x=0;pl.z=-1.2;await adv(.2);continue}
 if(mode==='play'){calmT++;if(calmT>2)return 1;await adv(.05);continue}
 await adv(.2)}prob('STUCK in a cutscene',scn+' '+mode+' after '+CUR.a+' '+JSON.stringify(CUR.ch.slice(-2)));return 0};
let deaths=0;const WD={};
const free=(x,z)=>{for(const[a,b,c,d]of SC[scn].col)if(x>a-.3&&x<b+.3&&z>c-.3&&z<d+.3)return 0;return 1};
/* stand somewhere a person could, and see whether the prompt comes up */
const reach1=u=>{const C=[];for(const r of[.55,.8,1,1.3,1.6,1.9,2.3,2.8])for(let k=0;k<20;k++){if(r>u.r)continue;const a=k/20*2*PI,x=u.x+sin(a)*r,z=u.z+cos(a)*r;if(!free(x,z))continue;C.push([x,z])}C.sort(()=>rnd()-.5);
 for(const[x,z]of C){if(scn==='town'&&(x<-24||x>23||z<-13.4||z>19))continue;pl.x=x;pl.z=z;pl.yaw=atan2(u.x-x,u.z-z);if(u.on&&!u.on())continue;findUse();if(near===u)return 1}return 0};
const useAt=async(x,z,re)=>{const L=USE[scn].filter(u=>hypot(u.x-x,u.z-z)<.35&&(!u.on||u.on()));for(const u of L){if(!reach1(u))continue;if(re&&!re.test(u.l()))continue;near.f();await adv(.05);await settle();return 1}return 0};
const out=async()=>{pl.x=0;pl.z=14.8;pl.yaw=0;await adv(.15);await settle();if(scn!=='out')return 0;
 /* follow him, a good way back */let g=0;while(scn==='out'&&S.tail&&!S.tail.done&&g++<3000){pl.z=max(.8,MP[4].z-9.9);pl.x=path(pl.z);await adv(.05);if(mode!=='play')await settle()}return scn==='out'};
const D={town:{sal:()=>useAt(0,-13.6),bsh:()=>useAt(-13.2,-3),lob:()=>useAt(13.2,-3),doc:()=>useAt(-13.2,8.5),und:()=>useAt(13.2,9),out},sal:{town:()=>useAt(0,6.9),cel:async()=>{if(S.door!==2&&S.door!==4&&S.door!==1)return 0;pl.x=-7.5;pl.z=-5.1;pl.yaw=-PI/2;for(let i=0;i<30&&scn==='sal';i++){K.KeyW=1;await adv(.05);K.KeyW=0}await settle();return scn==='cel'}},lob:{town:()=>useAt(0,4.9),hall:async()=>{pl.x=4.8;pl.z=-4.5;await adv(.1);await settle();return scn==='hall'}},hall:{lob:()=>useAt(0,2.9),room:()=>useAt(0,-6.9),my:async()=>{if(S.hc&&!S.pen){pl.x=-.5;pl.z=-1.2;await adv(.2);await settle();if(scn==='my')return 1}return useAt(-1.25,-2)},dep:()=>useAt(1.25,.4)},room:{hall:()=>useAt(-2,2.95)},my:{hall:()=>useAt(1.5,2.95)},dep:{hall:()=>useAt(-1.1,2.5)},bsh:{town:()=>useAt(.2,3.9)},doc:{town:()=>useAt(0,3.3)},und:{town:()=>useAt(0,3)},cel:{sal:()=>useAt(0,2.5)},out:{town:async()=>{pl.z=-1;pl.x=0;await adv(.1);await settle();return scn==='town'},cab:()=>useAt(0,OZ-.1)},cab:{out:()=>useAt(0,2.9)},mor:{und:async()=>{MO.got=1;void morUp();await adv(2);await settle();return scn==='und'}}};
const nav=async to=>{for(let h=0;h<9&&scn!==to;h++){const Q=[[scn]],seen={[scn]:1};let P=null;while(Q.length){const p=Q.shift(),l=p[p.length-1];if(l===to){P=p;break}for(const n in D[l]||{})if(!seen[n]){seen[n]=1;Q.push([...p,n])}}if(!P)return 0;const s0=scn;await D[scn][P[1]]();if(scn===s0)return 0}return scn===to};

const FLAV=/^(Sit and deal|Ring the bell)$/;
/* places you walk into, rather than press a button for */
const WALKS={out:{'walk into the swamp':[()=>S.nm!==1&&!S.chase&&!S.tail,async()=>{for(const x of[-6,-12.5]){pl.x=x;pl.z=typeof swT==='function'?swT(x):12;await adv(1)}for(let i=0;i<900&&scn==='out'&&mode==='play';i++){const q=S.si;if(!q||pl.x>-11.2)break;if(q.s&&q.up&&q.k>.8&&LOSE){pl.x+=clamp(q.x-pl.x,-.12,.12);pl.z+=clamp(q.z-pl.z,-.12,.12);pl.yaw=atan2(q.x-pl.x,q.z-pl.z)}else if(q.s)pl.yaw=atan2(q.x-pl.x,q.z-pl.z);if(!LOSE&&q.up&&q.k>.9)break;if(S.lmp===3)break;await adv(.1)}if(mode!=='play')await settle();else{pl.x=0;pl.z=4;await adv(.3)}}],
'walk up to his fire':[()=>S.nm===1,async()=>{pl.x=HEZ[0]+3;pl.z=HEZ[1];await adv(3);await settle();const h=USE.out.find(u=>/Say his name/.test(u.l()));if(mode==='play'&&h.on()){pl.yaw=atan2(HEZ[0]-pl.x,HEZ[1]-pl.z);findUse();h.f();await adv(.1);await settle()}}]},
cel:{'go in the hole in the wall':[()=>!S.cutr||S.ev===5||S.ev===6,async()=>{if((S.wall||0)<.9){await useAt(.3,-4.7);await adv(2.5);if(mode!=='play')await settle()}pl.x=0;pl.z=S.cutr?-2.6:-8.6;await adv(.2);await settle()}]},
town:{'walk around back of the doctor\'s':[()=>S.el===3&&!S.pk,async()=>{pl.x=-22;pl.z=8.5;await adv(.3);await settle()}],'go out the gate':[()=>1,async()=>{pl.x=0;pl.z=14.8;pl.yaw=0;await adv(.15);await settle();let g=0;while(scn==='out'&&S.tail&&!S.tail.done&&g++<3000&&mode==='play'){pl.z=LOSE?max(.8,MP[4].z-2):max(.8,MP[4].z-9.9);pl.x=path(pl.z);await adv(.05);if(mode!=='play')await settle()}}]},
mor:{'take the jar':[()=>1,async()=>{MO.got=1;void morUp();await adv(2);await settle()}],'dawdle down there':[()=>1,async()=>{for(let i=0;i<400&&mode==='play'&&scn==='mor';i++)await adv(.3);await settle()}]}};
const uid=u=>u.l()+' @'+u.x.toFixed(1)+','+u.z.toFixed(1);
const acts=sc=>{const L=[];for(const u of USE[sc]||[]){let on=0;try{on=!u.on||u.on()}catch(e){prob('PROMPT THREW',sc+' '+e)}if(on&&!FLAV.test(u.l()))L.push(sc+'|'+uid(u))}for(const k in WALKS[sc]||{})if(WALKS[sc][k][0]())L.push(sc+'|~'+k);return L};
const doAct=async(id,seed)=>{seedG(seed);/* recordings from before the diary: he writes it without being told */if(/^my\|Go to sleep/.test(id)&&S.cu&&!S.slept)S.dy=1;const i=id.indexOf('|'),sc=id.slice(0,i),nm=id.slice(i+1);CUR={a:id,ph:PH(),ch:[],ln:[],op:[],over:null};/* recordings from before his door locked behind him the first night: he walks out anyway */if(scn==='my'&&sc!=='my'&&!S.slept){go('hall',-.2,-2,PI/2);await adv(1.5);await settle()}if(scn!==sc){const o=await nav(sc);if(CUR.over)return 2;if(!o||scn!==sc||mode!=='play')return 0}
 if(nm[0]==='~'){const w=WALKS[sc][nm.slice(1)];if(!w||!w[0]())return 0;await w[1]();if(mode==='over'&&!CUR.over)await settle();return CUR.over?2:1}
 const u=USE[sc].find(u=>(!u.on||u.on())&&uid(u)===nm);if(!u)return 0;if(!reach1(u))return -1;near.f();await adv(.05);const r=await settle();return CUR.over?2:r};
const load=async(sn,seed)=>{seedG(seed);CUR={a:'load',ch:[],ln:[],op:[],over:null};if(mode==='over'){el('#over',0)}run2=sn?JSON.parse(JSON.stringify(sn)):{money:400,cv:1,clue:{},q:{},door:0,cel:0};CK=null;dl=null;S.te=0;resume();await adv(1);await settle()};

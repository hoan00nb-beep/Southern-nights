# builds the playtester's page script out of the old bot's legs (how it walks from room to room)
s=open('/home/claude/test/bot.py').read()
js=s[s.index('JS=r"""')+7:s.index('"""\nasync def main')]
legs=js[js.index("const WD={};"):js.index('const SKIP=')]
nav=js[js.index('const nav='):js.index('const SKIP=')]
CORE=r"""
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
let deaths=0;"""+legs.replace("out});","out});")+nav.split('const nav=')[0]
CORE=CORE if 'const nav=' in CORE else CORE+nav
CORE+=r"""
const FLAV=/^(Sit and deal|Ring the bell)$/;
/* places you walk into, rather than press a button for */
const WALKS={out:{'walk into the swamp':[()=>S.nm!==1&&!S.chase&&!S.tail,async()=>{for(const x of[-6,-12.5]){pl.x=x;pl.z=typeof swT==='function'?swT(x):12;await adv(1)}for(let i=0;i<900&&scn==='out'&&mode==='play';i++){const q=S.si;if(!q||pl.x>-11.2)break;if(q.s&&q.up&&q.k>.8&&LOSE){pl.x+=clamp(q.x-pl.x,-.12,.12);pl.z+=clamp(q.z-pl.z,-.12,.12);pl.yaw=atan2(q.x-pl.x,q.z-pl.z)}else if(q.s)pl.yaw=atan2(q.x-pl.x,q.z-pl.z);if(!LOSE&&q.up&&q.k>.9)break;if(S.lmp===3)break;await adv(.1)}if(mode!=='play')await settle();else{pl.x=0;pl.z=4;await adv(.3)}}],
'walk up to his fire':[()=>S.nm===1,async()=>{pl.x=HEZ[0]+3;pl.z=HEZ[1];await adv(3);await settle();const h=USE.out.find(u=>/Say his name/.test(u.l()));if(mode==='play'&&h.on()){pl.yaw=atan2(HEZ[0]-pl.x,HEZ[1]-pl.z);findUse();h.f();await adv(.1);await settle()}}]},
cel:{'go in the hole in the wall':[()=>!S.cutr||S.ev===5||S.ev===6,async()=>{if((S.wall||0)<.9){await useAt(.3,-4.7);await adv(2.5);if(mode!=='play')await settle()}pl.x=0;pl.z=S.cutr?-2.6:-8.6;await adv(.2);await settle()}]},
town:{'walk around back of the doctor\'s':[()=>S.el===3&&!S.pk,async()=>{pl.x=-22;pl.z=8.5;await adv(.3);await settle()}],'go out the gate':[()=>1,async()=>{pl.x=0;pl.z=14.8;pl.yaw=0;await adv(.15);await settle();let g=0;while(scn==='out'&&S.tail&&!S.tail.done&&g++<3000&&mode==='play'){pl.z=LOSE?max(.8,MP[4].z-2):max(.8,MP[4].z-9.9);pl.x=path(pl.z);await adv(.05);if(mode!=='play')await settle()}}]},
mor:{'take the jar':[()=>1,async()=>{MO.got=1;void morUp();await adv(2);await settle()}],'dawdle down there':[()=>1,async()=>{for(let i=0;i<400&&mode==='play'&&scn==='mor';i++)await adv(.3);await settle()}]}};
const uid=u=>u.l()+' @'+u.x.toFixed(1)+','+u.z.toFixed(1);
const acts=sc=>{const L=[];for(const u of USE[sc]||[]){let on=0;try{on=!u.on||u.on()}catch(e){prob('PROMPT THREW',sc+' '+e)}if(on&&!FLAV.test(u.l()))L.push(sc+'|'+uid(u))}for(const k in WALKS[sc]||{})if(WALKS[sc][k][0]())L.push(sc+'|~'+k);return L};
const doAct=async(id,seed)=>{seedG(seed);const i=id.indexOf('|'),sc=id.slice(0,i),nm=id.slice(i+1);CUR={a:id,ph:PH(),ch:[],ln:[],op:[],over:null};if(scn!==sc){const o=await nav(sc);if(CUR.over)return 2;if(!o||scn!==sc||mode!=='play')return 0}
 if(nm[0]==='~'){const w=WALKS[sc][nm.slice(1)];if(!w||!w[0]())return 0;await w[1]();if(mode==='over'&&!CUR.over)await settle();return CUR.over?2:1}
 let u=USE[sc].find(u=>(!u.on||u.on())&&uid(u)===nm),r1=0;if(!u){u=USE[sc].find(u=>uid(u)===nm&&reach1(u));if(!u)return 0;r1=1}if(!r1&&!reach1(u))return -1;near.f();await adv(.05);const r=await settle();return CUR.over?2:r};
const load=async(sn,seed)=>{seedG(seed);CUR={a:'load',ch:[],ln:[],op:[],over:null};if(mode==='over'){el('#over',0)}run2=sn?JSON.parse(JSON.stringify(sn)):{money:400,cv:1,clue:{},q:{},door:0,cel:0};CK=null;dl=null;S.te=0;resume();await adv(1);await settle()};
"""
open('/home/claude/test/core.js','w').write(CORE)

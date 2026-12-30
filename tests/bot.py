import asyncio,sys,json
from playwright.async_api import async_playwright
RUNS=int(sys.argv[1]);SEED=int(sys.argv[2]);OPT=sys.argv[3] if len(sys.argv)>3 else '{}'
JS=r"""async([RUNS,SEED,OPT])=>{window.HOLD=1;TST=1;OPT=JSON.parse(OPT);
let sd=SEED;const rnd=()=>{sd=(sd+0x6D2B79F5)|0;let t=Math.imul(sd^(sd>>>15),1|sd);t=(t+Math.imul(t^(t>>>7),61|t))^t;return((t^(t>>>14))>>>0)/4294967296};const pk=a=>a[floor(rnd()*a.length)];
lesson=async(p,x,z,fn)=>{cut(1);await fn(()=>{});cut(0)};slyGame=async()=>OPT.lose&&rnd()<.5?0:1;
A.init=()=>{};
const adv=async s=>{for(let i=0;i<s/.05;i++){step(.05);for(let k=0;k<5;k++)await null}};
/* options that end or spoil a good run on purpose */
const NO=/He's the rougarou|Cut his throat|You will|I'm done here|I quit|"|I can't help you|^No$|Nobody's|It's Nobody|Say his name|^Nothing$|burn|throat|Give it to him|the judge$|^Ask who|^Who's |^You said it|Open the door|Give it to the bandaged/;
const YES=[[/hand/,/Cut his hand/],[/Will you help me/,/Yes/]];
const bad={};let log=[],prob={};const note1=(k,v)=>{prob[k]=prob[k]||{n:0,ex:v};prob[k].n++};
let last=[];
const choose=()=>{const o=dl.opts;if(!o||o.length<2)return 0;let L=o.map((t,i)=>[t,i]);const heard=L.find(q=>/you heard it/.test(q[0]));if(heard)return heard[1];
 if(/Cut his hand/.test(o.join('|')))return o.findIndex(t=>/hand/.test(t));if(/Will you help me/.test(dl.text))return 0;
 let g=L.filter(([t])=>!NO.test(t)&&(bad[dl.text+'|'+t]||0)<2);if(!g.length)g=L.filter(([t])=>(bad[dl.text+'|'+t]||0)<2);if(!g.length)g=L;const c=pk(g);last.push([dl.text,c[0]]);if(last.length>4)last.shift();return c[1]};
const settle=async()=>{let t=0,calmT=0;while(t++<1500){if(dl){dlgFull();await null;dlgEnd(choose());await adv(.05);calmT=0;continue}
 if(mode==='over'){note1('died: '+$('#over p').textContent,last.map(q=>q.join(' -> ')).slice(-2).join(' || '));for(const q of last.slice(-1))bad[q.join('|')]=(bad[q.join('|')]||0)+1;deaths++;last=[];$('#again').onclick();await adv(1.2);calmT=0;continue}
 if(mode==='play'&&S.yg){void yCut(0);await adv(.1);continue}
 if(mode==='play'&&S.chase){pl.x=0;pl.z=-1.2;await adv(.2);continue}
 if(mode==='play'){calmT++;if(calmT>2)return 1;await adv(.05);continue}
 await adv(.2)}note1('STUCK in cutscene',scn+' '+mode+' '+JSON.stringify(last));return 0};
let deaths=0,at='';const WD={};
const free=(x,z)=>{for(const[a,b,c,d]of SC[scn].col)if(x>a-.3&&x<b+.3&&z>c-.3&&z<d+.3)return 0;return 1};
/* stand somewhere a person could, and see whether the prompt comes up */
const reach1=u=>{const C=[];for(const r of[.55,.8,1,1.3,1.6,1.9,2.3,2.8])for(let k=0;k<20;k++){if(r>u.r)continue;const a=k/20*2*PI,x=u.x+sin(a)*r,z=u.z+cos(a)*r;if(!free(x,z))continue;C.push([x,z])}C.sort(()=>rnd()-.5);
 for(const[x,z]of C){if(scn==='town'&&(x<-24||x>23||z<-13.4||z>19))continue;pl.x=x;pl.z=z;pl.yaw=atan2(u.x-x,u.z-z);if(u.on&&!u.on())continue;findUse();if(near===u)return 1}return 0};
const useAt=async(x,z,re)=>{const L=USE[scn].filter(u=>hypot(u.x-x,u.z-z)<.35&&(!u.on||u.on()));for(const u of L){if(!reach1(u))continue;if(re&&!re.test(u.l()))continue;near.f();await adv(.05);await settle();return 1}return 0};
const out=async()=>{pl.x=0;pl.z=14.8;pl.yaw=0;await adv(.15);await settle();if(scn!=='out')return 0;
 /* follow him, a good way back */let g=0;while(scn==='out'&&S.tail&&!S.tail.done&&g++<3000){pl.z=max(.8,MP[4].z-9.9);pl.x=path(pl.z);await adv(.05);if(mode!=='play')await settle()}return scn==='out'};
const D={town:{sal:()=>useAt(0,-13.6),bsh:()=>useAt(-13.2,-3),lob:()=>useAt(13.2,-3),doc:()=>useAt(-13.2,8.5),und:()=>useAt(13.2,9),out},sal:{town:()=>useAt(0,6.9),cel:async()=>{if(S.door!==2&&S.door!==4&&S.door!==1)return 0;pl.x=-7.5;pl.z=-5.1;pl.yaw=-PI/2;for(let i=0;i<30&&scn==='sal';i++){K.KeyW=1;await adv(.05);K.KeyW=0}await settle();return scn==='cel'}},lob:{town:()=>useAt(0,4.9),hall:async()=>{pl.x=4.8;pl.z=-4.5;await adv(.1);await settle();return scn==='hall'}},hall:{lob:()=>useAt(0,2.9),room:()=>useAt(0,-6.9),my:async()=>{if(S.hc&&!S.pen){pl.x=-.5;pl.z=-1.2;await adv(.2);await settle();if(scn==='my')return 1}return useAt(-1.25,-2)},dep:()=>useAt(1.25,.4)},room:{hall:()=>useAt(-2,2.95)},my:{hall:()=>useAt(1.5,2.95)},dep:{hall:()=>useAt(-1.1,2.5)},bsh:{town:()=>useAt(.2,3.9)},doc:{town:()=>useAt(0,3.3)},und:{town:()=>useAt(0,3)},cel:{sal:()=>useAt(0,2.5)},out:{town:async()=>{pl.z=-1;pl.x=0;await adv(.1);await settle();return scn==='town'},cab:()=>useAt(0,OZ-.1)},cab:{out:()=>useAt(0,2.9)},mor:{und:async()=>{MO.got=1;void morUp();await adv(2);await settle();return scn==='und'}}};
const nav=async to=>{for(let h=0;h<9&&scn!==to;h++){const Q=[[scn]],seen={[scn]:1};let P=null;while(Q.length){const p=Q.shift(),l=p[p.length-1];if(l===to){P=p;break}for(const n in D[l]||{})if(!seen[n]){seen[n]=1;Q.push([...p,n])}}if(!P)return 0;const s0=scn;await D[scn][P[1]]();if(scn===s0)return 0}return scn===to};
const SKIP=/^(Leave|Go back up|Go out|Go downstairs|Go in|Try|Ring|Check the (clock|bed)|Look in the (basin|well|hole|mirror)|Look at (the (hat|coffins|shelf|apron|book|saucer|piano|table|bench|marks|casks|cot|dep|doc|drawings)|his stool|your)|Look through|Look where|Read the (stone|board|ledger|presc)|Look inside$|Sit and deal|Use the key|Talk to the cat|Check on)/;
const want=()=>S.ros===1&&S.sv>0&&S.ev>=7&&S.jn>0;const lost=()=>S.conf?'conf':S.ros===2?'ros2':S.pot===2&&!S.sv?'gave bottle away':S.rip&&!S.sv?'rip':'';
const F=()=>'ros'+S.ros+' od'+S.od+' doc'+S.doc+' cutr'+S.cutr+' el'+S.el+' pk'+S.pk+' ev'+S.ev+' key'+S.key+' tr'+S.tr+' sct'+S.sct+' tl'+S.tl+' cab'+S.cab+' bk'+S.bk+' badge'+S.badge+' vq'+S.vq+' pot'+S.pot+' hp'+S.hp+' sv'+S.sv+' nameK'+S.nameK+' rump'+S.rump+' jn'+S.jn+' nm'+S.nm+' debt'+S.debt+' door'+S.door+' slept'+S.slept+' osq'+S.osq+' rz'+S.rz;
const wins=[];const noReach={};
for(let r=0;r<RUNS;r++){for(const k in bad)delete bad[k];deaths=0;last=[];CK=null;run2={money:OPT.money||400,cv:1,clue:{},q:{},door:rnd()<.5?4:0,cel:0,...(OPT.st||{})};if(run2.door===4)run2.cel=1;resume();await adv(1);await settle();const order=[];let f0=F(),idle=0,n=0,ear=0;
 for(;n<(OPT.n||420)&&!want()&&!lost();n++){
  /* the name game, played the way a careful player would: the little man only says his name in his sleep, so go and
     stand by him and listen before anything can wake him. Guessing without having heard it has no right answer.
     With {"deaf":1} the player skips this, loses his name to the little man and has to win it back, as the old test player did. */
  if(!ear&&!OPT.deaf&&!S.nameK&&S.nm!==1&&!LM.hide&&!awake()&&mode==='play'){ear=1;if(await nav('sal')&&mode==='play'){let ok=0;for(const r of[1.2,1.5,1.8,.9])for(let k=0;k<16&&!ok;k++){const a=k/16*2*PI,x=LM.x+sin(a)*r,z=LM.z+cos(a)*r;if(free(x,z)){pl.x=x;pl.z=z;pl.yaw=atan2(LM.x-x,LM.z-z);ok=1}}
   for(let t=0;ok&&t<20&&!S.nameK&&scn==='sal';t+=.5){await adv(.5);if(mode!=='play')await settle()}
   if(S.nameK)order.push('sal:listen to the little man in his sleep');else note1('could not overhear the name',scn+' '+mode+' spot '+ok)}}
  if(n%60===59)console.log('   .. run '+r+' step '+n+' '+scn+' '+F()+' d'+deaths);
  /* something that killed you before may be safe once the story has moved on (the man upstairs, once you have your name back) */if(F()!==f0){f0=F();for(const k in bad)if(k[0]==='A')delete bad[k]}
  if(scn==='mor'){const q=MO.got;await D.mor.und();if(scn==='mor'){note1('mor stays',mode+' '+q);S.dead=0;go('und',0,1.5,PI);await adv(4)}continue}
  /* where to, and what to do there */
  const pl0=['sal','sal','bsh','lob','hall','room','my','dep','doc','und','cel','out','cab','town'];let to=pk(pl0);
  const a0=scn,nv=await nav(to);if(OPT.dbg&&S.ros&&!S.od){const k=a0+'>'+to+' '+(nv?'ok':'stop at '+scn);WD[k]=(WD[k]||0)+1}
  if(scn==='mor'||mode!=='play')continue;
  /* he went in the cabin: the woods, the swamp, back to the road, and in after him */
  if(scn==='out'&&typeof waitQ!=='undefined'&&waitQ()&&S.wq===1){order.push('wait:woods+swamp');if(!S.fs&&S.fam!==15){pl.x=FCX-5.5;pl.z=FCZ;await adv(.4);await settle()}if(scn==='out'&&!S.wqs){pl.x=-10.4;pl.z=swT(-10.4);await adv(.3);await settle()}if(scn==='out'&&S.wq===1){pl.x=path(29.5)-2.4;pl.z=29.5;await adv(.3);await settle()}continue}
  const L=USE[scn].filter(u=>(!u.on||u.on())&&!SKIP.test(u.l()));
  if(scn==='town'&&S.el===3&&!S.pk&&rnd()<.6){pl.x=-22;pl.z=8.5;await useAt(-20.7,8.5);}
  if(scn==='cel'&&S.wall<.5&&rnd()<.6)await useAt(.3,-4.7);
  if(scn==='cel'&&S.wall>.9&&(!S.cutr||S.ev===5||S.ev===6)&&rnd()<.6){if(!S.cutr||S.ev===6){pl.x=0;pl.z=S.cutr?-2.6:-8.6;await adv(.2);await settle()}}
  if(scn==='out'&&rnd()<.4&&S.nm===1){const h=USE.out.find(u=>/Say his name/.test(u.l()));pl.x=HEZ[0]+3;pl.z=HEZ[1];await adv(3);if(h.on()){pl.yaw=atan2(HEZ[0]-pl.x,HEZ[1]-pl.z);findUse();h.f();await adv(.1);await settle()}}
  /*YARD*/if(scn==='town'&&(canStk()||canPny())&&rnd()<.4){pl.x=14.2;pl.z=14.9;await adv(.1);const u=USE.town.find(u=>/Hide|Lay out/.test(u.l())&&(!u.on||u.on()));if(u){order.push('yard:'+u.l());u.f();await adv(.05);await settle();if(S.tl===1&&!S.cab){await nav('town');await nav('out');await settle()}continue}}
  if(scn==='room'&&S.bk&&!S.badge||scn==='room'&&!S.key){}
  const acts=USE[scn].filter(u=>(!u.on||u.on())&&!SKIP.test(u.l()));
  if(acts.length){const u=pk(acts),lb=u.l(),k=scn+': '+lb+' @'+u.x.toFixed(1)+','+u.z.toFixed(1);if((bad['A'+k]||0)>3)continue;if(!reach1(u)){noReach[k]=(noReach[k]||0)+1;continue}const s1=F(),d0=deaths;near.f();await adv(.05);await settle();if(deaths>d0)bad['A'+k]=(bad['A'+k]||0)+1;const s2=F();if(s1!==s2){order.push(scn+':'+lb);idle=0}else idle++}
 }
 const ok=want();const j=JR.map(q=>{const v=q[2]();return v&&!v.d?q[0]+': '+v[0]:0}).filter(Boolean);
 console.log((ok?'WIN ':'---- ')+'run '+r+' steps '+n+' deaths '+deaths+' lost:'+lost()+' order: '+[...new Set(order.map(q=>q.replace(/Talk to the /,'').replace(/Talk to /,'')))].slice(0,40).join(' > ')+' | '+F()+(ok?'':' | TODO '+j.join(' / ')+' | tail '+order.slice(-7).join(' > ')+' | last '+JSON.stringify(last.slice(-2))));
 if(ok){/* and does the ending let you say it */const q=canQuit()&&trueEnd();if(!q)console.log('  !! canQuit false');wins.push(order.filter((v,i)=>order.indexOf(v)===i).join(' > '))}
}
if(OPT.dbg)console.log('NAV '+JSON.stringify(WD));console.log('PROBLEMS '+JSON.stringify(prob,null,0));console.log('NOREACH '+JSON.stringify(noReach));return wins.length}"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=await (await b.new_context(viewport={'width':300,'height':200})).new_page();g.on('pageerror',lambda e:print('ERR',str(e)[:700],flush=True));g.on('console',lambda m:print(m.text[:1500],flush=True) if 'WebGL' not in m.text and 'ERR_' not in m.text else None)
    await g.goto('file:///home/claude/game/index.html',wait_until='domcontentloaded');await g.wait_for_timeout(1200);print('wins',await g.evaluate(JS,[RUNS,SEED,OPT]));await b.close()
asyncio.run(main())

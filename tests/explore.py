# plays the game for a set time, always going for what hasn't been tried yet at this point in the story
import asyncio,sys,json
from playwright.async_api import async_playwright
SEED,SECS,OUT=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
CORE=open('/home/claude/test/core.js').read()
JS="async([SEED,SECS])=>{"+CORE+r"""
const T0=performance.now(),el_=()=>(performance.now()-T0)/1000;const SEEN={},DIED={},POOL=[],PK={},EPS=[];let nact=0;
const key=(a,ph)=>{let n=0;for(const q in ph)if(!SEEN[a+'#'+q+'='+ph[q]])n++;return n},mark=(a,ph)=>{for(const q in ph)SEEN[a+'#'+q+'='+ph[q]]=1;SEEN['!'+a]=1};
POL=(o,t)=>{const ph=PH();let b=0,bs=-1;o.forEach((x,i)=>{const k='?'+t.slice(0,60)+'>'+x;let s=(SEEN['!'+k]?0:20)+key(k,ph)+rnd();if((DIED[k]||0)>5)s*=.02;if(s>bs){bs=s;b=i}});const k='?'+t.slice(0,60)+'>'+o[b];mark(k,ph);CUR.last=k;return b};
const pool=(tr,s0)=>{const ph=PH(),k=JSON.stringify(ph);if(PK[k]||S.fin&&!S.fc)return;PK[k]=1;POOL.push({sn:JSON.parse(JSON.stringify(run2||snap())),ph,n:0,tr:tr.slice(),s0,k})};
await load(null,1);pool([],null);let ep=0,noR={},rt=0;const PROG={};
while(el_()<SECS){ep++;let P;if(rnd()<.6)P=POOL[POOL.length-1-floor(rnd()*min(POOL.length,30))];else{const Q=[...POOL].sort((a,b)=>a.n-b.n||rnd()-.5);P=Q[floor(rnd()*min(Q.length,4))]}P.n++;await load(P.sn,ep);
 if(P.k!==JSON.stringify(PH())&&P.n===1){const a=JSON.parse(P.k),b=PH(),d=Object.keys(a).filter(q=>a[q]!==b[q]).map(q=>q+': "'+a[q]+'" -> "'+b[q]+'"').join(' ; ');prob('SAVE CHANGES THE STORY '+d.slice(0,120),d+' flags '+JSON.stringify(P.sn))}
 const E={start:P.sn,steps:[]};let dry=0,shut={},used={};
 for(let n=0;n<40&&el_()<SECS;n++){const ph=PH();
  if(S.ch2&&!S.fin){const td=Object.keys(ph).filter(q=>ph[q]&&ph[q][0]!=='*'&&q!=='rule');if(!td.length)prob('NOTHING LEFT TO DO',JSON.stringify(FL()))}
  const L=[];for(const sc of S.fin?['room']:Object.keys(USE).concat('mor')){if(sc==='mor'&&scn!=='mor'||scn==='mor'&&sc!=='mor'||shut[sc])continue;for(const a of acts(sc))if(!noR[a]||noR[a]<3)L.push(a)}
  let best=null,bs=-1;for(const a of L){let s=(SEEN['!'+a]?0:25)+key(a,ph)*(a.startsWith(scn+'|')?1.15:1)+rnd()*2.2;if(/Leave|Go out|Go down|Go back|Try /.test(a))s*=.5;s+=(PROG[a]||0)>0?5*rnd():0;if(used[a])s*=.3;if((DIED[a]||0)>5)s*=.1;if(s>bs){bs=s;best=a}}
  if(!best)break;LOSE=rnd()<.25?1:0;SLYW=rnd()<.7?1:0;const seed=1+floor(rnd()*1e6),f0=JSON.stringify(FL());mark(best,ph);const lose=LOSE,sw=SLYW;const r=await doAct(best,seed);nact++;
  if(r===-1){noR[best]=(noR[best]||0)+1;E.steps.push({a:best,seed,lose,sw,skip:1});continue}
  used[best]=1;if(r===0){shut[best.slice(0,best.indexOf('|'))]=1;if(mode!=='play')break;if(++dry>12)break}
  E.steps.push({a:best,seed,lose,sw,ch:CUR.ch,ln:CUR.ln,over:CUR.over,fl:FL(),r});
  if(r===2){if(ENDS[CUR.over]===1)E.keep=2;if(CUR.last)DIED[CUR.last]=(DIED[CUR.last]||0)+1;DIED[best]=(DIED[best]||0)+1;break}
  if(JSON.stringify(FL())!==f0){PROG[best]=1;shut={};used={};dry=0;save();const n0=POOL.length;pool(E.steps,P.sn);if(POOL.length>n0)E.keep=1}
 }if(E.keep||E.steps.some(q=>q.over))EPS.push(E);if(ep%60===0)console.log('ep '+ep+' acts '+nact+' pool '+POOL.length+' pairs '+Object.keys(SEEN).length+' ends '+Object.keys(ENDS).length+' prob '+Object.keys(PROB).length+' t'+el_().toFixed(0))}
return JSON.stringify({nact,eps:ep,EPS,LINES,ENDS,PROB,noR,pool:POOL.map(p=>({ph:p.ph,sn:p.sn})),ach:gotT,died:DIED,seen:Object.keys(SEEN).filter(k=>k[0]==='!')})}"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=await (await b.new_context(viewport={'width':300,'height':200})).new_page();g.set_default_timeout(0)
    er={}
    def pe(e):
      k=str(e)[:400];er[k]=er.get(k,0)+1
      if er[k]<3:print('ERR',k,flush=True)
    g.on('pageerror',pe);g.on('console',lambda m:print(m.text[:600],flush=True) if 'WebGL' not in m.text and 'ERR_' not in m.text and 'Error' not in m.type else None)
    await g.goto('file:///tmp/play.html',wait_until='domcontentloaded');await g.wait_for_timeout(1200)
    o=json.loads(await g.evaluate(JS,[SEED,SECS]));o['errors']=er;json.dump(o,open(OUT,'w'));print('done',len(o['EPS']));await b.close()
asyncio.run(main())

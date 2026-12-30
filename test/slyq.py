# the Sly quest, start to finish, without pictures: who talks, who's gone, what he pays, how it ends
import asyncio,sys,json
from playwright.async_api import async_playwright
JS="""async()=>{window.HOLD=1;TST=1;const LOG=[],bad=[];let WANT=[],hh=0;const ok=(c,m)=>{if(!c)bad.push(m);LOG.push((c?'ok   ':'FAIL ')+m)};
const ad=async s=>{for(let i=0;i<s/.05;i++){step(.05);for(let k=0;k<5;k++)await null;if(dl&&(hh+=.05)>.2){hh=0;LINES.push((dl.who||'')+': '+dl.text);let c=0;if(dl.opts){OPTS.push(dl.opts.join(' | '));c=-1;for(const w of WANT){c=dl.opts.indexOf(w);if(c>=0)break}if(c<0)c=dl.opts.length-1}dlgFull();dlgEnd(c)}}};let LINES=[],OPTS=[];
const fin=async(p,max=60)=>{let d=0;p.then(()=>d=1);for(let i=0;i<max*4&&!d;i++)await ad(.25);await ad(.5);return d};
const jump=async(st,f)=>{run2={money:100,sleight:3,social:3,owed:0,clue:{},q:{},dq:{},door:0,cv:1,...st};resume();if(f)await fin(f());await ad(1)};
const BASE={met:1,hc:1,pen:1,br:1,cu:1,slept:1,clue:{letter:1,dig:1,count:1,hand:1,name:1},btn:1,rul:1,osq:1,rz:1,ros:2,od:1,doc:1,cutr:1,cel:1,door:4,key:1,tr:6,badge:1};
/* 1. he makes the offer the first time you've shown him the badge */
await jump({...BASE,said:{dig:1,count:1,hand:1,dol:1,tul:1}},()=>go('cel',0,1.6,PI));S.wall=1;LINES=[];WANT=['Show him the badge','That\\'s all'];await fin(cutTalk());
ok(S.sq&&S.sq.on===1,'Sly makes his offer after the badge');ok(LINES.some(l=>/I buy things down here/.test(l)),'the offer is spoken');
/* 2. nobody trusts you yet */
await fin(go('sal',0,5.6,PI));LINES=[];await fin(chat(MP[0]));ok(!S.sq.sec.abel&&!LINES.some(l=>/too light/.test(l)),'Abel keeps his secret from somebody he doesn\\'t trust');
/* 3. one good turn, and they all talk */
S.lmp=3;for(const[p,k,f]of[[MP[0],'abel',()=>chat(MP[0])],[MP[1],'pell',()=>chat(MP[1])],[MP[2],'cobb',()=>chat(MP[2])],[PE.dol,'dol',dolores],[PE.tul,'tul',tully]]){S.jk=1;LINES=[];await fin(f());ok(S.sq.sec[k]===1,k+' tells their secret once trusted ('+LINES.length+' lines)');LINES=[];await fin(f());ok(LINES.length===1,k+' goes back to their usual talk after')}
S.hc=1;await fin(go('lob',0,4.2,PI));LINES=[];cut(1);await fin(deskTalk());cut(0);ok(S.sq.sec.rec===1,'the hotel woman tells hers');
/* 4. sell one: paid, and the man in black comes when you walk back up */
await fin(go('cel',0,1.6,PI));const m0=S.money;LINES=[];OPTS=[];WANT=['Cobb','Somebody else','That\\'s all'];await fin(cutTalk());ok(S.sq.sold.cobb===1&&S.money===m0+40,'sold Cobb for $40');ok(S.sq.take==='cobb','Cobb is the one he comes for');ok(OPTS[0]&&OPTS[0].split(' | ').length<=5,'no more than five choices at once: '+OPTS[0]);
ok(!MP[2].hide,'Cobb is still at the bar until you see it');LINES=[];const d=await fin(go('sal',-6.95,-3.75,.9),90);ok(d&&mode==='play','the cutscene ends and hands back control');ok(MP[2].hide&&rider.hide,'Cobb and the man in black are gone');ok(S.sq.seen===1&&!S.sq.take,'it only plays once');ok(LINES.some(l=>/looked up/.test(l)),'nobody looked up');
ok(USE.sal.some(u=>u.l()==='Look where he stood'&&u.on()),'something to look at where Cobb stood');
/* 4a. Mrs. Pell has something to say about it, once */
LINES=[];await fin(chat(MP[1]));ok(LINES.length===1&&/spilled their beans\.\.\. I hope it wasn't you\./.test(LINES[0]),'Mrs. Pell: '+LINES[0]);LINES=[];await fin(chat(MP[1]));ok(!LINES.some(l=>/beans/.test(l)),'she only says it the once');
/* 4b. the second page of names */
await fin(go('cel',0,1.6,PI));OPTS=[];WANT=['The woman at the hotel desk','Somebody else','That\\'s all'];{const m1=S.money;await fin(cutTalk());ok(S.sq.sold.rec===1&&S.money===m1+40&&OPTS.length>=2,'"Somebody else" turns the page: '+OPTS.slice(0,2).join(' // '));delete S.sq.sold.rec;S.money=m1}
/* 5. sell the rest: no cutscene, just empty chairs */
for(const[n,k]of[['Abel Finch','abel'],['Mrs. Pell','pell'],['Dolores Vane','dol'],['Tully Crane','tul'],['The woman at the hotel desk','rec']]){await fin(go('cel',0,1.6,PI));WANT=[n,'Somebody else','That\\'s all'];await fin(cutTalk());ok(S.sq.sold[k]===1,'sold '+n);const t0=tm;await fin(go('sal',-6.95,-3.75,.9));ok(tm-t0<6&&mode==='play','no cutscene for '+n);ok(k==='rec'||SLYP[k].p().hide,n+' is gone')}
ok(S.money===m0+240,'six sales, $240');LINES=[];await fin(table());ok(LINES.some(l=>/nobody left to deal/.test(l))&&mode==='play','the card table knows there\\'s nobody left');
await fin(go('lob',0,4.2,PI));ok(rec.hide,'the hotel desk is empty');
/* 6. it survives saving and loading */
save();const keep=JSON.stringify(run2);run2=JSON.parse(keep);resume();await ad(1);await fin(go('sal',0,5.6,PI));ok([MP[0],MP[1],MP[2],PE.dol,PE.tul].every(p=>p.hide),'they\\'re still gone after a reload');
/* 7. the way out: the doctor's window */
S.pk=1;S.el=3;await fin(go('cel',0,1.6,PI));LINES=[];WANT=['What about the doctor?','What I saw at the doctor\\'s window','That\\'s all'];await fin(cutTalk());ok(S.sq.done===1&&S.ev===1,'selling the doctor ends it and starts his visit');ok(LINES.some(l=>/always busy/.test(l))&&LINES.some(l=>/done doing business/.test(l)),'he says his line, and that he\\'s done');
LINES=[];OPTS=[];await fin(cutTalk());ok(!OPTS.some(o=>/Not yet|doctor/.test(o)),'nothing more to sell him');
/* 8. without his offer, asking about the doctor is how it always was */
await jump({...BASE,bs:0,badge:0,pk:1,el:3},()=>go('cel',0,1.6,PI));S.wall=1;LINES=[];WANT=['What about the doctor?','Never mind'];await fin(cutTalk());ok(S.ev===1&&!LINES.some(l=>/window/.test(l))&&LINES.some(l=>/always busy/.test(l)),'no offer, no sale: he just says the doctor\\'s busy');
/* 8b. the hotel woman sold first: she's just gone, and the first one from the saloon gets the scene */
await jump({...BASE,lmp:3,bs:1,sq:{on:1,sec:{rec:1,abel:1},sold:{}}},()=>go('cel',0,1.6,PI));S.wall=1;WANT=['The woman at the hotel desk','That\\'s all'];await fin(cutTalk());ok(S.sq.sold.rec===1&&!S.sq.take&&!S.sq.seen,'sold first, nobody comes for her on screen');
{const t0=tm;await fin(go('lob',0,4.2,PI));ok(tm-t0<6&&mode==='play'&&rec.hide,'her desk is just empty')}
await fin(go('cel',0,1.6,PI));WANT=['Abel Finch','That\\'s all'];await fin(cutTalk());ok(S.sq.take==='abel','the first one from the saloon is the one he comes for');LINES=[];{const d=await fin(go('sal',-6.95,-3.75,.9),90);ok(d&&mode==='play'&&MP[0].hide&&S.sq.seen===1&&LINES.some(l=>/looked up/.test(l)),'and that one you watch')}
/* 9. the proud ending only for the worst of it */
await jump({...BASE,rump:2,jn:1,board:1,cab:1,conf:1,rip:2,pk:1,el:3,ev:7,fin:1,fc:1,sq:{on:1,done:1,seen:1,sec:{},sold:{abel:1,pell:1,cobb:1,dol:1,tul:1}}});ok(!proud(),'one person left unsold: not proud');S.sq.sold.rec=1;ok(proud(),'all six sold, everybody dead, Jack loose: proud');S.ros=1;ok(!proud(),'Oscar alive: not proud');
return JSON.stringify({LOG,bad})}"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=await (await b.new_context(viewport={'width':300,'height':200})).new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)[:400]))
    await g.goto('file://'+(sys.argv[1] if len(sys.argv)>1 else '/home/claude/game/index.html'),wait_until='domcontentloaded');await g.wait_for_timeout(1200);await g.click('#skip')
    o=json.loads(await g.evaluate(JS));print('\n'.join(o['LOG']));print('BAD',len(o['bad']),'ERR',E);await b.close()
asyncio.run(main())

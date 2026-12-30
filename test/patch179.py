# TONIGHT batch B/C part 1. Items 8, 16, 21, 22, 23 (shake), 24, 29, 32, 33 of /home/claude/refs/TONIGHT.md
p='/home/claude/game/index.html';s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
# ---- 8: Mr. Sly loses the questions about people who are dead ----
rep("if(!S.aq.rou)L.push(['What\\'s a rougarou?','rou']);","if(!S.aq.rou&&S.ros!==2&&!hush)L.push(['What\\'s a rougarou?','rou']);")
rep("if((S.board||S.cab||CABN&&S.hp===1)&&!S.vq&&!S.pot)L.push([","if((S.board||S.cab||CABN&&S.hp===1)&&!S.vq&&!S.pot&&!S.conf)L.push([")
# ---- 16: after you have had it out with him he does not talk any more (the bottle is the one thing left open) ----
rep("const MQn=SLYB?[]:MQ,DQn=SLYB?[]:DQ2,BQn=SLYB?[]:BQ;",
    "/* once you've had it out with him (the doctor's window, or that name) he's through talking. The bottle is the one thing still on the table */\nconst hush=!!(S.aq.good||S.aq.mal);if(hush&&!(S.badge&&!S.pot&&!S.conf&&(S.vq||S.board||S.cab||CABN&&S.hp===1))){p.stare=0;p.look=lk||[0,.8,-10];tween(.5,t=>p.hp=lerp(.02,.3,t));await wait(1.3);return done('He\\'s done talking to me.')}\nconst MQn=SLYB||hush?[]:MQ,DQn=SLYB||hush?[]:DQ2,BQn=SLYB||hush?[]:BQ;")
rep("if(await slySell(p,q,good))first=0;","if(!hush&&await slySell(p,q,good))first=0;")
rep("while(1){const L=[];if(BQ.length&&!S.bsl)L.push([BQ[0],'but']);if(MQ.length)L.push([MQ[0],'mal']);if(DQ2.length&&!S.aq.good)L.push([DQ2[0],'good']);if(S.rip&&!S.aq.rip)L.push(",
    "while(1){const L=[];if(BQ.length&&!S.bsl&&!hush)L.push([BQ[0],'but']);if(MQ.length&&!hush)L.push([MQ[0],'mal']);if(DQ2.length&&!S.aq.good&&!hush)L.push([DQ2[0],'good']);if(S.rip&&!S.aq.rip&&!hush)L.push(")
rep("if(S.slept&&S.rump<2&&!S.aq.lit)L.push(['Who\\'s the little man in the saloon?','lit']);if(!S.aq.jud)L.push(","if(S.slept&&S.rump<2&&!S.aq.lit&&!hush)L.push(['Who\\'s the little man in the saloon?','lit']);if(!S.aq.jud&&!hush)L.push(")
rep("if(S.bs&&!S.ev&&!(S.sq&&S.sq.on)){await slyPitch(p,q);","if(S.bs&&!S.ev&&!hush&&!(S.sq&&S.sq.on)){await slyPitch(p,q);")
# ---- 21: a Skip button in the endings that jumps to the dragging ----
rep("const tween=(d,f=()=>{},e=ease)=>new Promise(r=>tw.push({t:0,d,f,e,r})),wait=d=>tween(d);",
    "/* skipping ahead inside an ending: nothing waits until the dragging starts */let FFW=0,FFN=0;\nconst tween=(d,f=()=>{},e=ease)=>{if(FFW&&++FFN<1500){try{f(1)}catch(e){}return Promise.resolve()}return new Promise(r=>tw.push({t:0,d,f,e,r}))},wait=d=>tween(d);")
rep("function say(who,text,opts){return new Promise(r=>{el('#dlg',1);","function say(who,text,opts){if(FFW)return Promise.resolve(0);return new Promise(r=>{el('#dlg',1);")
rep("const YST=document.createElement('div');YST.id='yst';",
    "const FFB=document.createElement('button');FFB.id='ffb';FFB.hidden=true;FFB.textContent='Skip';$('#g').appendChild(FFB);{const st=document.createElement('style');st.textContent='#ffb{position:absolute;right:14px;top:14px;z-index:6;font:inherit;font-size:17px;letter-spacing:.04em;padding:6px 16px 8px;background:#0b0506d0;color:#e9dcc3;border:1px solid #e9dcc3;cursor:pointer}#ffb:hover{background:#2a1414}';document.head.appendChild(st)}\nconst ffOn=()=>{FFB.hidden=false},ffEnd=()=>{FFB.hidden=true;if(FFW){FFW=0;if(A.c)A.o.gain.value=A.on?.7:0}};FFB.onclick=e=>{e.stopPropagation();if(FFB.hidden)return;FFB.hidden=true;FFW=1;FFN=0;if(A.c)A.o.gain.value=0;for(const w of tw.splice(0)){try{w.f(1)}catch(e){}w.r()}if(dl){dlgFull();dlgEnd(0)}};\nconst YST=document.createElement('div');YST.id='yst';")
rep("S.quiet=1;A.drone(0,.05);const s0=p.smile;await tween(1.3,t=>{p.smile=lerp(s0,0,t);track(p,.15)()});await wait(1.2);await q('You quit?');","S.quiet=1;A.drone(0,.05);ffOn();const s0=p.smile;await tween(1.3,t=>{p.smile=lerp(s0,0,t);track(p,.15)()});await wait(1.2);await q('You quit?');")
rep("/* down the street, by the ankle */\nscn='town';S.te=1;S.dg=1;","/* down the street, by the ankle */\nffEnd();scn='town';S.te=1;S.dg=1;")
rep("if(proud())return proudEnd();await q('Then your usefulness has run its course.');await grab();await buried('end')}","if(proud())return proudEnd();ffOn();await q('Then your usefulness has run its course.');await grab();ffEnd();await buried('end')}")
rep("function over(f){if(S.demo){","function over(f){ffEnd();if(S.demo){")
# ---- 22: opening a group in the skip menu no longer throws the list to the top ----
rep("const g=+h.dataset.g;JO=JO===g?-1:g;$('#mjump').innerHTML=jList(mT);const n=$('#mjump').querySelector(`[data-g=\"${g}\"]`);n.focus({preventScroll:true});const y=n.getBoundingClientRect().top;if(y<0||y>innerHeight*.6)n.scrollIntoView({block:'start'});return}",
    "const g=+h.dataset.g,P=$('#pause'),y0=h.getBoundingClientRect().top;JO=JO===g?-1:g;$('#mjump').innerHTML=jList(mT);const n=$('#mjump').querySelector(`[data-g=\"${g}\"]`);n.focus({preventScroll:true});/* the one you picked stays under your finger */P.scrollTop+=n.getBoundingClientRect().top-y0;const L=n.nextElementSibling;if(JO===g&&L&&L.classList.contains('jl')){const b=L.getBoundingClientRect().bottom-innerHeight+14,t=n.getBoundingClientRect().top-10;if(b>0&&t>0)P.scrollBy({top:min(b,t),behavior:'smooth'})}if(PAD.on){PAD.f=null;padFocus(n)}return}")
# ---- 23: less camera shake while you are dragged ----
rep("z:p.z+.1+sin(tm*1.7)*.05,y:.6+sin(tm*3.1)*.025,roll:sin(tm*1.3)*.07,yaw:PI/2+sin(tm*.9)*.06","z:p.z+.1+(calm?0:sin(tm*1.7)*.02),y:.6+(calm?0:sin(tm*3.1)*.01),roll:calm?0:sin(tm*1.3)*.025,yaw:PI/2+(calm?0:sin(tm*.9)*.025)",2)
rep("cam.y=.42+.03*sin(t*17);cam.roll=.12+.05*sin(t*15);","cam.y=.42+(calm?0:.012*sin(t*17));cam.roll=.12+(calm?0:.02*sin(t*15));")
# ---- 24: endings from the skip menu start in front of him, and he throws you again ----
n1=s.count("go('room',-2,2.2,PI-.5).then(()=>{cut(1);return quitting()})");n2=s.count("go('room',-2,2.2,PI-.5).then(()=>report())");print('ending jumps moved in front of him:',n1,n2)
rep("go('room',-2,2.2,PI-.5).then(()=>{cut(1);return quitting()})","go('room',1.1,-.6,2.4).then(()=>{cut(1);return quitting()})",n1)
rep("go('room',-2,2.2,PI-.5).then(()=>report())","go('room',1.1,-.6,2.4).then(()=>report())",n2)
rep("p.aL=[lerp(1.62,2.35,e),.12,-.12,0,.2,0,1];p.lean=lerp(.34,.1,e);shake=calm?0:.008});await wait(.7);\n/* he doesn't throw you. He just doesn't put you down, and the room goes */await tween(1.5,t=>{$('#fade').style.opacity=t;cam.roll=calm?0:.03*sin(tm*9)*(1-t);p.aL=[2.35,.12,-.12,0,.2,0,1]});cam.roll=0}",
    "p.aL=[lerp(1.62,2.35,e),.12,-.12,0,.2,0,1];p.lean=lerp(.34,.1,e);shake=calm?0:.008});await wait(.6);\n/* and then the wall */{const dx=cam.x-p.x,dz=cam.z-p.z,d=hypot(dx,dz)||1,ux=dx/d,uz=dz/d,x0=cam.x,z0=cam.z,y1=cam.y,C_=SC[scn]?SC[scn].col:[];let L=.2;while(L<3.4&&!C_.some(([a,b,c,e])=>x0+ux*(L+.4)>a&&x0+ux*(L+.4)<b&&z0+uz*(L+.4)>c&&z0+uz*(L+.4)<e))L+=.1;shake=0;\nawait tween(.16,t=>{p.aL=[lerp(2.35,2.6,t),.12,-.12,0,.2,0,1];p.lean=lerp(.1,-.08,t);cam.y=y1+.06*t},t=>t);A.n(.16,.5,1200,300);\nawait tween(.2,t=>{p.aL=[lerp(2.6,1.35,t),lerp(.12,.05,t),-.12,0,.2,0,1-t];p.lean=lerp(-.08,.42,t);cam.x=x0+ux*L*t;cam.z=z0+uz*L*t;cam.y=y1+.06-.3*t;cam.roll=(calm?.15:.5)*t;cam.fov=lerp(58,72,t)},t=>t*t);\nA.hit('fall',1.5);A.n(.35,1.3,260,45);A.t(48,.6,1,'sine',26);A.s('wood2',1.3,.6);rumble(650,1,1);shake=calm?0:.06;$('#fade').style.opacity=1;await tween(.3,t=>shake=calm?0:.06*(1-t));shake=0;cam.roll=0;p.aL=null}}")
# ---- 29: no static while they drag him ----
rep("if((st+=dtNow)>.6){st=0;A.n(.5,.35,520,140);A.step(.4);if(random()<.4)A.t(R(70,95),.5,.2,'sawtooth',50)}","if((st+=dtNow)>.6){st=0;A.n(.13,.14,240,80);A.step(.4);if(random()<.3)A.t(R(70,95),.3,.08,'sine',50)}")
# ---- 32: Emmett clinks his claws together ----
rep("await wait(.35);await clawsOut(n);await wait(.75);await say(n.name,'A funeral.');",
    "await wait(.35);await clawsOut(n);await wait(.3);{/* tip to tip, like a man checking a razor */const K_=[.98,1.42,.16,0,0,-.5,0];for(let i=0;i<3;i++){let hit=0;await tween(.2,t=>{const u=sin(t*PI);n.aR=K_.map((v,j)=>j===2?v-.17*u:j===1?v+.06*u:v);n.aL=K_.map((v,j)=>j===2?v-.17*u:j===1?v+.06*u:v);if(t>.45&&!hit){hit=1;A.t(3300+i*240+R(-60,60),.09,.2,'triangle',2800);A.t(5700,.05,.08,'sine',5200);A.n(.02,.2,7000,3500,'highpass')}},t=>t);await wait(i<2?.1:.3)}n.aR=[...K_];n.aL=[...K_]}await wait(.45);await say(n.name,'A funeral.');")
# ---- 33: the lamp post is out of the middle of the graveyard (it stands against the undertaker's back wall now) ----
rep("at(T(19.3,0,14.85),()=>{w.box(0,0,0,.09,2.1,.09,[.26,.18,.15]);","at(T(19.3,0,12.8),()=>{w.box(0,0,0,.09,2.1,.09,[.26,.18,.15]);")
rep("col(19.22,19.38,14.77,14.93);","col(19.22,19.38,12.72,12.88);")
rep("li.push([19.1,1.8,14.85,7.5,1.35*fl,1.05*fl,.6*fl])","li.push([19.1,1.8,13.0,9,1.4*fl,1.1*fl,.62*fl])")
open(p,'w').write(s);print('p179 ok',len(s))

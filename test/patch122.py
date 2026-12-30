p='/home/claude/game/index.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:200]);s=s.replace(a,b)
# --- the skip list: grouped, short names, endings that go straight there
r("let mWas='play';","""/* [group, [which jump, what to call it]] */
const JG=[['The start',[['sal','The first walk in'],['cash','Get $100'],[0,'He\\'s waiting at the hotel']]],
['Oscar',[[1,'The haircut'],[2,'The night at the hotel'],[3,'The morning after'],[4,'The graveyard'],[5,'Report back about Oscar']]],
['The doctor and Mr. Sly',[[6,'The doctor\\'s office opens'],[7,'Meet Mr. Sly'],[8,'The doctor\\'s errand'],[10,'The undertaker\\'s cellar'],[11,'The doctor\\'s back window'],[12,'Mr. Sly at your door'],[13,'Show the doctor the label'],[14,'The shootout']]],
['The deputy and Nobody',[[15,'The deputy\\'s room'],[16,'Hide in the graveyard'],[17,'Follow Nobody'],[20,'Buy the badge'],[21,'Play Mr. Sly for the bottle'],[22,'Choose who gets the bottle'],[28,'Offer Nobody the bottle in the saloon'],[27,'Walk to the cabin when you owe Nobody'],[29,'Ask Nobody about his stitches']]],
['Hezekiah',[[24,'Guess his name'],[25,'He took your name'],[26,'Get your name back']]],
['The swamp and the woods',[[18,'The siren'],[19,'The firefly'],[23,'Ask Mr. Sly about Crimson Jack']]],
['The lantern secret',[[35,'Buy the lantern'],[36,'Burn the undertaker'],[37,'Give it to the siren']]],
['Endings',[[31,'The good ending'],[32,'Good ending, but you don\\'t know his name'],[30,'The normal ending'],[33,'Only Nobody shows up'],[38,'Only Nobody shows up, and you bought the lantern'],[34,'Only Oscar shows up'],[39,'Say his name to his face']]]];
let JO=-1;const jList=t=>JG.map(([n,L],g)=>`<button class="jh" data-g="${g}">${JO===g?'\\u2212':'+'} ${n}</button>`+(JO===g?`<div class="g jl">${L.filter(q=>!(t&&q[0]==='cash')).map(q=>`<button data-j="${q[0]}">${q[1]}</button>`).join('')}</div>`:'')).join('');
let mWas='play',mT=0;""")
i=s.index("$('#mjump').innerHTML=(t?''");j=s.index(".join('');",i)+len(".join('');")
s=s[:i]+"mT=t;JO=-1;$('#mjump').innerHTML=jList(t);"+s[j:]
r("$('#mnote').textContent='Skipping ahead leaves your saved game and your endings alone.';","$('#mnote').textContent='Your saved game stays how it is.';")
r("$('#mjump').onclick=e=>{const b=","$('#mjump').onclick=e=>{const h=e.target.closest('[data-g]');if(h){const g=+h.dataset.g;JO=JO===g?-1:g;$('#mjump').innerHTML=jList(mT);const n=$('#mjump').querySelector(`[data-g=\"${g}\"]`);n.focus({preventScroll:true});const y=n.getBoundingClientRect().top;if(y<0||y>innerHeight*.6)n.scrollIntoView({block:'start'});return}const b=")
r('<h2>For testing</h2><p id="mnote"></p><div class="g" id="mjump"></div>','<h2>Skip to a scene</h2><p id="mnote"></p><div id="mjump"></div>')
r("#kmsg{margin","#pause .jh{display:block;width:100%;margin:7px 0 0;text-align:left;font-size:23px;padding:10px 14px;background:#3a1311}#pause .jl{margin:7px 0 12px 14px}#kmsg{margin")
# endings go straight into it
for t in ["Tell him you quit","Quit without his name","Quit, but Oscar\\'s dead","Quit, but Nobody\\'s burned","Quit, Oscar\\'s dead, and you bought the lantern"]:
    i=s.index("['"+t+"'");j=s.index("()=>go('room',-2,2.2,PI-.5)]",i);assert j-i<700,t
    s=s[:j]+"()=>go('room',-2,2.2,PI-.5).then(()=>{cut(1);return quitting()})]"+s[j+len("()=>go('room',-2,2.2,PI-.5)]"):]
r("conf:1},()=>go('town',10.6,-3,-PI/2).then(lastNight)]","conf:1,fin:1},()=>go('room',-2,2.2,PI-.5).then(()=>report())]")
open(p,'w').write(s)

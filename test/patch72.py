p='/home/claude/game/index.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:130]);s=s.replace(a,b)
r("await say(osc.name,'I\\'m going to go sit with my dog a while.');","await say(osc.name,'I\\'m closing early. I\\'m going to go sit with Beau tonight.');await say(osc.name,'That\\'s my dog. I buried him out in the graveyard.');")
# ================= the journal goes by who it's about
r("if(t&&!big&&d>=2.6&&S.lg&&mode!=='title'&&!/^(Tap|Locked)|Space to run|stick/.test(t)){S.lg=S.lg.filter(x=>x!==t);S.lg.push(t);if(S.lg.length>6)S.lg.shift()}}","if(t&&!big&&d>=2.6&&S.lg&&mode!=='title'&&!/^(Tap|Locked)|Space to run|stick|remember that|that's everything/.test(t)){S.lg=S.lg.filter(x=>x[1]!==t);S.lg.push([about(t),t]);if(S.lg.length>30)S.lg.shift()}}\n/* who you were thinking about */\nconst about=t=>/Sly|cellar|fewer scruples/.test(t)?'sly':/doctor|undertaker|jar|bottles|spoonful|hat\\b/i.test(t)?'doc':/Oscar|button|haircut|penn(y|ies)|graveyard|one shoe|count them|counter/.test(t)&&!/what Oscar is/.test(t)?'osc':/Nobody|visage|face|scars|scratching|cabin|the gate|He went inside/.test(t)?'nob':/deputy|badge|key|hotel I've never/i.test(t)?'dep':/little (man|boot)|tracks|murmuring|my name/i.test(t)?'hez':/judge|upstairs|send for me|what Oscar is/.test(t)?'judge':S.jl==='end'?'judge':S.jl==='vis'?'nob':S.jl||'';")
r("S.lg:[...S.lg]","S.lg:[...S.lg]") if 0 else None
r("lg:[...(d.lg||[])]","lg:(d.lg||[]).filter(Array.isArray)")
i=s.index("function openJour(){");j=s.index("let gW='',gN=0,jq=0;")
s=s[:i]+r"""/* everybody in town: [id, what you call them, whether you know of them, something they'd tell you if you went and talked to them, what you know] */
const told1=(k,t)=>{const n=min(S.said[k]||0,t.length);return t.slice(1,n)},more=(k,t,h)=>{const n=S.said[k]||0;return n>=t.length?'':n?`${h} knows more than that. Talk to ${h==='She'?'her':'him'} again.`:`I haven't talked to ${h==='She'?'her':'him'} yet.`},
JW=[['judge',()=>'The judge',()=>S.ch2,()=>S.hc&&!S.key&&!S.fin?'He sells things people left behind. Ask him what he\'s got.':'',()=>S.jn===1?['His name is '+JNAME+'.']:[]],
['osc',()=>'Oscar Laboux',()=>S.met,()=>S.met&&!S.hc?'He might talk while he cuts my hair.':'',()=>[S.clue.dig&&'He was out in the graveyard one night, digging with his bare hands.',S.clue.hand&&'Something bit his hand. It wasn\'t the razor.']],
['desk',()=>'The lady at the hotel',()=>S.hc,()=>S.btn&&!S.rul?'She might know whose button this is.':'',()=>S.rul?['You don\'t say who a rougarou is. Not for a year and a day. It comes for whoever says it.']:[]],
['doc',()=>'Doctor Abrams',()=>S.od,()=>S.od&&!S.doc?'I haven\'t talked to him yet.':S.cutr&&!S.el&&S.ev<5?'He\'ll want to know about his bottles.':'',()=>[]],
['sly',()=>'Mr. Sly',()=>S.cutr,()=>S.ev>4?'':S.pk&&!S.ev?'Ask him about the doctor.':S.badge&&!S.bs?'I wonder what he\'d do if he saw this badge.':S.badge&&!S.vq&&(S.board||S.cab)?'Ask him what a visage is.':'',()=>S.said.tul>2&&S.ev<7?['He takes a long pull on his cigar when he\'s lying.']:[]],
['dep',()=>S.tr||S.sk||S.badge?'Deputy Hale':'The locked room',()=>S.od||S.key,()=>S.ev>=7||S.badge||!S.tr&&!S.sk?'':S.tr===4&&!S.ros?'He won\'t say any more till the counting stops at night.':'He knows more than that. Tell him the truth.',()=>S.tr>5||S.badge?['Sheriff Dunn rode out to meet the judge. Only the horse came back.']:[]],
['nob',()=>S.sv>1?EN:'Nobody',()=>S.said.name||S.cab||S.debt||S.sct,()=>S.debt||S.cab||S.sv||S.conf?'':more('name',MP[4].t,'He'),()=>S.sv||S.conf?[]:told1('name',MP[4].t)],
['hez',()=>S.nameK||S.rump===2||S.nm?'Hezekiah Nettlebone':'The little man in the saloon',()=>S.ch2,()=>S.rump<2&&!S.nameK&&S.nm!==1?'He talks in his sleep. Get close and listen.':'',()=>S.jn===2?['He said a name. '+JNAME+'. I don\'t know who that is.']:[]],
['jack',()=>S.ps&&S.rip?RIPN:'The man in the cabin',()=>S.board||S.cab,()=>S.board&&!S.cab?'He\'s pointing at something. Go see what he wants.':'',()=>[]],
['pell',()=>S.said.count||S.jk?'Mrs. Pell':'The old lady in the saloon',()=>S.ch2||S.said.count,()=>more('count',MP[1].t,'She'),()=>[...told1('count',MP[1].t),S.jk&&'"Lock your door at night." Something called '+RIPN+' knocks first.']],
['abel',()=>S.said.dig?'Abel Finch':'The young fella at the bar',()=>S.ch2||S.said.dig,()=>more('dig',MP[0].t,'He'),()=>told1('dig',MP[0].t)],
['cobb',()=>S.said.hand?'Cobb':'The railroad man',()=>S.ch2||S.said.hand,()=>more('hand',MP[2].t,'He'),()=>told1('hand',MP[2].t)],
['dol',()=>S.said.dol?'Dolores Vane':'The lady in red',()=>S.sat||S.ch2||S.said.dol,()=>more('dol',DOLT,'She'),()=>told1('dol',DOLT)],
['tul',()=>S.said.tul?'Tully Crane':'The man in the bowler hat',()=>S.sat||S.ch2||S.said.tul,()=>more('tul',TULT,'He'),()=>told1('tul',TULT)]];
/* who each thing you've got open belongs to right now */
const jWho=k=>k==='osc'?!S.met||S.ros&&!S.od?'judge':'osc':k==='doc'?S.ev===5&&(S.tr||S.sk)?'dep':S.pk&&S.ev!==4&&S.ev!==5?'sly':S.cutr||S.door<2?'doc':'doc':k==='vis'?'nob':k==='end'?'judge':k;
function openJour(){if(mode!=='play'||S.demo)return;jTick();mWas=mode;for(const k in K)K[k]=0;joy=lk=null;for(const q of['#stick','#act','#menu','#jbtn'])el(q,0);mOn=0;mode='menu';S.jn2=0;$('#jbtn').classList.remove('new');
const E=(t,x,c)=>{const e=document.createElement(t);e.textContent=x;if(c)e.className=c;return e},B=$('#jin'),by={};B.textContent='';let rule='';for(const[k,,f]of JR){const v=f();if(!v)continue;if(k==='rule'){rule=v[0];continue}const w=jWho(k),o=by[w]=by[w]||{todo:[],done:[]};if(v.d)o.done.push(v.d);else o.todo.push([v[0],k===S.jl])}
if(!S.ch2){B.append(E('h2','Money'),E('p',S.money>=100?'I\'ve got my hundred dollars. The man at the bar wants a word with me.':'I need a hundred dollars to get out of here. There\'s an empty chair at the card table in the saloon.','do'))}
const L=[];JW.forEach(([id,nm,met,ask,know],i)=>{const o=by[id]||{todo:[],done:[]};if(!met()&&!o.todo.length&&!o.done.length)return;let q=S.fin||o.todo.length&&id!=='judge'?'':ask()||'';const know2=know().filter(Boolean),th=S.lg.filter(x=>x[0]===id).slice(-2).map(x=>x[1]).filter(t=>!o.todo.some(z=>z[0].includes(t))).reverse();if(id==='doc'&&S.ev>=7||id==='sly'&&S.ev>=7)o.done=['The doctor and Mr. Sly were the same man. The deputy got him.'];if(id==='dep'&&S.ev>=7)o.done=['He came down to the cellar anyway. He\'s dead.'],o.todo=[];
L.push({n:nm(),o,q,k:know2,th,r:(o.todo.some(z=>z[1])?0:o.todo.length?10:q?20:30)+i*.1})});L.sort((a,b)=>a.r-b.r);let sec='';
for(const c of L){const g=c.o.todo.length?'Things to do':c.q?'People to talk to':'Everybody else';if(g!==sec){sec=g;B.append(E('h3',g))}
const h=E('h2',c.n);h.append(E('b',c.o.todo.length?'!':c.q?'? ? ?':'',c.o.todo.length?'go':'qq'));B.append(h);for(const z of c.o.todo)B.append(E('p',z[0],'do'));if(c.q)B.append(E('p',c.q,'ask'));for(const d of c.o.done)B.append(E('p',d,'dn'));for(const d of c.k)B.append(E('p',d,'dn'));if(c.o.todo.length||c.q)for(const t of c.th)B.append(E('p',t,'th'))}
if(rule)B.append(E('h3','Don\'t forget'),E('p',rule,'do'));
el('#jour',1);B.scrollTop=0;A.card()}
"""+s[j:]
r("#jour p{margin:0 0 4px;","#jour h3{margin:20px 0 0;font-weight:400;font-size:17px;color:#5d432c;border-bottom:1px solid #23130c44}#jour h3:first-child{margin-top:6px}#jour h2{display:flex;justify-content:space-between;align-items:baseline;gap:12px}#jour h2 b{font-weight:400;flex:none}#jour h2 .go{font-size:26px;line-height:1}#jour p.do::before{content:'\\25B8\\00a0'}#jour p.ask::before{content:'?\\00a0\\00a0'}\n#jour p{margin:0 0 4px;")
r("#jour p.dn{color:#5d432c}","#jour p.dn{color:#5d432c;font-size:19px}")
r("#jour h2{margin:16px 0 2px;font-weight:400;font-size:19px;","#jour h2{margin:14px 0 2px;font-weight:400;font-size:24px;")
open(p,'w').write(s)

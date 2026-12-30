# held 1.21: ROOMS FROM THE SKETCHES, 2 of 7: Oscar's barber shop (Noah 29 Dec 20:00: "These look really, really good, and I want you to start building these out.")
# Every anchor the cutscenes use stays (mirror, chair, door, bench, marks, cabinet). New: a way through the east wall, behind a tied-back curtain,
# to where he lives: cot, rows of twelve cut over it, table with the same four books, church calendar + rosary, bolted back door clawed high up, Beau's lead.
# In the shop: his other white coat on a peg over the bench. All new notes are MY stand-ins.
p='/home/claude/game/index.html';s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
rep("wl(-1.7,-4,1.7,-4,2.5,3.1);wl(4,-4,4,4);wl(4,4,-4,4);wl(-4,4,-4,-4);","wl(-1.7,-4,1.7,-4,2.5,3.1);wl(4,-4,4,.5);wl(4,2.1,4,4);wl(4,.5,4,2.1,2.25,3.1);wl(4,4,-4,4);wl(-4,4,-4,-4);")
BACK=r"""
/* ---- where he lives. Through the east wall, behind a curtain he keeps tied back ---- */
{const C=G('linen'),bw=(x0,z0,x1,z1,y0=0,y1=2.7)=>w.quad([x0,y0,z0],[x1,y0,z1],[x1,y1,z1],[x0,y1,z0],[.42,.33,.27],hypot(x1-x0,z1-z0)*.55,(y1-y0)*.55);
bw(4.14,-1.2,8.4,-1.2);bw(8.4,-1.2,8.4,3.6);bw(8.4,3.6,4.14,3.6);bw(4.14,3.6,4.14,2.1);bw(4.14,.5,4.14,-1.2);bw(4.14,2.1,4.14,.5,2.25,2.7);
w.quad([4,0,3.6],[8.4,0,3.6],[8.4,0,-1.2],[4,0,-1.2],[.34,.26,.2],2.6,2.8);w.quad([4,2.7,-1.2],[8.4,2.7,-1.2],[8.4,2.7,3.6],[4,2.7,3.6],[.26,.21,.18],2.6,2.8);
for(const z of[.46,2.14])w.box(4.07,0,z,.2,2.25,.08,d,1);w.box(4.07,2.21,1.3,.2,.1,1.76,d,1);
/* the curtain: a rod, and the cloth pulled to one side */
W.box(4.2,2.14,1.3,.02,.02,1.84,[.3,.26,.2]);{const k=[.4,.13,.11];C.box(4.22,.14,1.96,.09,2,.24,k,2);C.box(4.22,1.86,1.62,.05,.28,.5,k,1);C.box(4.22,2.0,1.1,.035,.14,.62,k,1);W.box(4.22,1.02,1.96,.11,.04,.27,[.62,.52,.3])}
/* the cot, and what he counts when he wakes up */
for(const[x,z]of[[5.98,-1.08],[5.98,-.36],[7.86,-1.08],[7.86,-.36]])w.box(x,0,z,.07,.36,.07,d);w.box(6.92,.3,-.72,2,.07,.84,d,1);C.box(6.92,.37,-.72,1.94,.11,.8,[.6,.56,.48],1);C.box(6.62,.475,-.72,1.3,.035,.84,[.27,.3,.34],2);at(mul(T(7.2,.5,-.5),RY(.3)),()=>C.box(0,0,0,.6,.05,.5,[.27,.3,.34],1));W.box(7.68,.48,-.72,.38,.09,.58,[.74,.71,.64]);col(5.88,7.96,-1.2,-.28);
for(let i=0;i<79;i++){const a=i%12,b=floor(i/12);at(mul(T(6.1+a*.056,1.72-b*.11,-1.186),RZ(((i*7)%5-2)*.06)),()=>W.box(0,-.04,0,.012,.08,.012,[.66,.58,.46]))}
/* a table, a stool, a candle, the same four books */
for(const[x,z]of[[5.52,1.7],[5.52,2.3],[6.28,1.7],[6.28,2.3]])w.box(x,0,z,.06,.7,.06,d);w.box(5.9,.7,2,.92,.05,.74,[.36,.25,.17],1);col(5.44,6.36,1.63,2.37);
[[.42,.14,.12],[.2,.24,.3],[.3,.26,.16],[.16,.2,.15]].forEach((k,i)=>at(mul(T(5.7,.75+i*.047,2.06),RY(.2+i*.35-(i>1?.5:0))),()=>{W.box(0,0,0,.19,.042,.27,k);W.box(.005,.004,0,.17,.034,.25,[.78,.74,.62])}));
at(T(6.14,.75,1.86),()=>{W.lathe([[.05,0],[.055,.012],[.022,.02],[.022,.13],[.001,.13]],7,[.8,.78,.68]);W.lathe([[.001,.135],[.013,.15],[.001,.185]],5,[1.9,1.45,.7])});
w.box(5.9,0,2.82,.32,.42,.32,[.33,.23,.16],1);col(5.74,6.06,2.66,2.98);
/* the church calendar. Seven Lents and nothing crossed off. His maw-maw's rosary on the nail */
W.box(6.7,1.3,3.588,.42,.5,.012,[.8,.76,.64]);W.box(6.7,1.8,3.586,.42,.13,.014,[.45,.1,.09]);for(let r=0;r<5;r++)for(let c=0;c<7;c++)W.box(6.55+c*.05,1.34+r*.088,3.578,.034,.06,.004,(r*7+c)%7===0?[.62,.3,.26]:[.7,.66,.55]);
W.box(7.1,1.93,3.57,.018,.018,.06,[.3,.28,.26]);for(let i=0;i<16;i++){const a=i/16*2*PI;W.box(7.1+sin(a)*.07,1.74+cos(a)*.17,3.585,.02,.02,.016,[.2,.12,.1])}W.box(7.1,1.42,3.585,.022,.13,.012,[.22,.14,.1]);W.box(7.1,1.5,3.585,.07,.022,.012,[.22,.14,.1]);
/* the back way out. Bolted from the inside, and clawed higher than a man can reach */
w.box(8.37,0,1.2,.06,2.08,.94,[.3,.2,.15],1.2);for(const z of[.7,1.7])w.box(8.36,0,z,.08,2.14,.07,d);w.box(8.36,2.08,1.2,.08,.08,1.08,d);W.box(8.32,1.05,.86,.03,.05,.2,[.36,.34,.31]);W.box(8.32,1.03,.98,.035,.09,.04,[.36,.34,.31]);
for(const[z,y,a,l]of[[.98,1.62,.28,.5],[1.42,1.72,-.2,.62],[1.2,2.16,.12,.42]])at(mul(T(y>2.1?8.39:8.336,y,z),RX(a)),()=>{for(let j=0;j<4;j++)W.box(0,-j*.02,j*.05,.008,l-j*.05,.014,[.72,.62,.48])});
/* Beau's lead, where it always hung */
W.box(8.38,1.62,2.22,.03,.018,.018,[.3,.28,.26]);W.box(8.37,1.0,2.22,.012,.62,.028,[.26,.16,.11]);at(T(8.33,.94,2.22),()=>W.lathe([[.055,0],[.062,.028],[.05,.028],[.045,0]],8,[.26,.16,.11]));
/* in the shop: his other white coat, on a peg over the bench. A button short */
W.box(-3.93,1.96,-.1,.1,.03,.03,[.5,.36,.2]);{const k=[.9,.9,.84],k2=[.7,.7,.65];C.box(-3.9,1.02,-.1,.06,.8,.34,k,1);for(const e of[-1,1]){at(mul(T(-3.9,1.8,-.1+e*.17),RX(e*.5)),()=>C.box(0,0,0,.06,.07,.2,k,1));at(mul(T(-3.895,1.74,-.1+e*.25),RX(e*.07)),()=>C.box(0,-.74,0,.07,.74,.1,k2,1));at(mul(T(-3.862,1.6,-.1+e*.055),RX(-e*.32)),()=>W.box(0,0,0,.012,.24,.05,k2))}W.box(-3.866,1.04,-.1,.008,.6,.014,[.5,.5,.46]);C.box(-3.9,1.84,-.1,.05,.1,.1,k,1);for(const i of[0,1,3])W.box(-3.858,1.14+i*.13,-.07,.012,.028,.028,[.14,.12,.12])}
col(4,8.7,-1.5,-1.2);col(4,8.7,3.6,3.9);col(8.4,8.7,-1.5,3.9)}"""
rep("col(-5,-4,-5,5);col(4,5,-5,5);col(-5,5,-5,-4);col(-5,5,4,5)});","col(-5,-4,-5,5);col(4,4.14,-5,.5);col(4,4.14,2.1,5);col(-5,5,-5,-4);col(-5,5,4,5);"+BACK+"});")
rep("[0,1.6,-1.2,2.6,.45*k,.5*k,.45*k])}","[0,1.6,-1.2,2.6,.45*k,.5*k,.45*k],[6.2,1.35,1.75,4.2,.95*k,.58*k,.28*k])}")
rep("f:()=>note('A dog bowl under the bench. It says Beau. It\\'s clean and empty.')}]};",
    "f:()=>note('A dog bowl under the bench. It says Beau. It\\'s clean and empty.')},"
    "{x:6.9,z:-1.05,y:1.3,r:1.5,l:()=>'Look at the wall',f:()=>note('More rows of twelve, over the cot. He cut these deeper.')},"
    "{x:6.8,z:3.5,y:1.5,r:1.5,l:()=>'Look at the calendar',f:()=>note('A church calendar. Seven Lents on it, and not one day crossed off. There\\'s a rosary on the nail.')},"
    "{x:8.3,z:1.3,y:1.4,r:1.5,l:()=>'Look at the back door',f:()=>note('Bolted from the inside. Something clawed it, higher up than a man can reach. A dog\\'s lead hangs beside it.')},"
    "{x:5.8,z:2.05,y:.8,r:1.2,l:()=>'Look at the books',f:()=>note('Four books. He\\'s read the spines white.')}]};")
open(p,'w').write(s);print('p177 ok',len(s))

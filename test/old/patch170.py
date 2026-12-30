# v1.21 (Noah, 29 Dec 20:08, with simple-wood-planks-debris-pack.zip): "I wanna up grade our wood textures based off
# this as inspiration to be toned down". Nothing from the pack is in the game: this is our own painted wood, same four
# boards as before, twice as fine, with the pack's look in mind: dense grain, dark streaks, worn tan and grey patches.
p='/home/claude/game/index.html';s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
a="tex('wood',64,64,(x,w,h)=>{fill(x,'#c9c2b8',w,h);for(let i=0;i<4;i++){const y=i*16;x.fillStyle=`rgba(0,0,0,${R(.02,.24)})`;x.fillRect(0,y,64,16);for(let k=0;k<9;k++){x.fillStyle=`rgba(0,0,0,${R(.08,.3)})`;x.fillRect(R(0,60),y+floor(R(2,15)),R(8,50),1)}x.fillStyle='#181008';x.fillRect(0,y,64,1);x.fillRect(floor(R(4,60)),y,1,16)}spk(x,w,h,160,.2)});"
b="""tex('wood',128,128,(x,w,h)=>{/* old weathered boards. The same boards every time you load */
let sd=WSEED;const r=()=>{sd=sd+0x6D2B79F5|0;let t=Math.imul(sd^sd>>>15,1|sd);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296},Q=(a,b)=>a+r()*(b-a),hl=(c,u,v,l)=>{x.fillStyle=c;x.fillRect(u,v,l,1);if(u+l>w)x.fillRect(u-w,v,l,1);if(u<0)x.fillRect(u+w,v,l,1)};
fill(x,'#c9c2b8',w,h);for(let i=0;i<4;i++){const y=i*32;x.save();x.beginPath();x.rect(0,y,w,32);x.clip();
x.fillStyle=`rgba(0,0,0,${Q(.03,.2)})`;x.fillRect(0,y,w,32);x.fillStyle=r()<.5?`rgba(150,105,55,${Q(.04,.1)})`:`rgba(95,105,120,${Q(.03,.08)})`;x.fillRect(0,y,w,32);
/* worn patches: pale where hands and boots go, grey where the weather got in */
for(let k=0;k<2;k++){const u=Q(0,w),v=y+Q(7,25),c=r()<.5?'118,126,140':'244,222,186';for(let j=0;j<11;j++)hl(`rgba(${c},${Q(.03,.075)})`,floor(u+Q(-14,14)),floor(v+Q(-5,5)),floor(Q(10,40)))}
/* the grain */
for(let k=0;k<58;k++)hl(`rgba(20,10,4,${Q(.04,.15)})`,floor(Q(0,w)),y+2+floor(Q(0,30)),floor(Q(5,52)));for(let k=0;k<15;k++)hl(`rgba(255,238,205,${Q(.05,.13)})`,floor(Q(0,w)),y+2+floor(Q(0,30)),floor(Q(5,40)));
/* dark streaks that run a few lines deep */
for(let k=0;k<3;k++){const u=floor(Q(0,w)),v=y+3+floor(Q(0,24)),n=2+floor(r()*3);for(let j=0;j<n;j++)hl(`rgba(14,7,3,${Q(.14,.28)})`,u+floor(Q(-6,6)),v+j,floor(Q(14,50)))}
if(i%2===0){const u=floor(Q(14,w-14)),v=y+floor(Q(10,22));x.fillStyle='rgba(20,10,4,.22)';x.beginPath();x.ellipse(u,v,6,3,0,0,7);x.fill();x.fillStyle='rgba(12,6,2,.5)';x.beginPath();x.ellipse(u,v,2.5,1.5,0,0,7);x.fill()}
x.restore();x.fillStyle='#181008';x.fillRect(0,y,w,2);x.fillStyle='rgba(255,240,210,.06)';x.fillRect(0,y+2,w,1);const bj=floor(Q(8,118));x.fillStyle='#181008';x.fillRect(bj,y,2,32);x.fillStyle='rgba(10,6,4,.55)';for(const e of[-5,6])for(const v of[9,23])x.fillRect(bj+e,y+v,2,2)}spk(x,w,h,420,.13)});"""
rep(a,b)
rep("tex('white',2,2,(x,w,h)=>fill(x,'#fff',w,h));","const WSEED=7321;\ntex('white',2,2,(x,w,h)=>fill(x,'#fff',w,h));")
open(p,'w').write(s);print('p170 ok',len(s))

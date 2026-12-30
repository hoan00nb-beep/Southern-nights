import re
p='/home/claude/game/index.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100]); s=s.replace(a,b)
i=s.index("function face(o){");j=s.index("return o}",i)
old=s[i:j]
tail=old[old.index("if(o.hairc&&!o.bald){x.fillStyle=o.hairc;for(const[a,c]"):]
new=r"""function face(o){const name='face'+faceN++,Q=(a,b)=>[256+atan2(a,sqrt(max(.001,1-a*a-b*b)))/(2*PI)*512,acos(clamp(b,-1,1))/PI*256];
o.cv=tex(name,512,256,(x,w,h)=>{const G=o.gaunt,O=o.old??1,dk=parseInt(o.skin.slice(1,3),16)<150?'12,4,3':'30,16,13',b=o.brow||0;fill(x,o.skin,w,h);
/* grime, in big soft patches */
for(let i=0;i<230;i++){x.fillStyle=`rgba(${random()<.68?'54,34,24':'225,215,190'},${R(.03,.1)})`;x.beginPath();x.ellipse(R(0,w),R(20,h),R(4,26),R(3,12),R(-.6,.6),0,7);x.fill()}
const soft=(a,c,r,al,sy=1,rot=0)=>{const[X,Y]=Q(a,c);x.save();x.translate(X,Y);x.rotate(rot);x.scale(1,sy);const g=x.createRadialGradient(0,0,0,0,0,r);g.addColorStop(0,`rgba(${dk},${al})`);g.addColorStop(1,`rgba(${dk},0)`);x.fillStyle=g;x.fillRect(-r,-r,2*r,2*r);x.restore()};
/* scratches instead of a clean line: several thin ones that don't quite agree */
const scr=(pts,n=6,a=.6,sp=.022,l=1.5)=>{for(let k=0;k<n;k++){const u0=R(0,.22),u1=R(.72,1),dx=R(-sp,sp),dy=R(-sp,sp),m=9;x.strokeStyle=`rgba(${dk},${a*R(.45,1)})`;x.lineWidth=l*R(.6,1.3);x.lineCap='round';x.beginPath();for(let i=0;i<=m;i++){const u=lerp(u0,u1,i/m)*(pts.length-1),q=min(pts.length-2,floor(u)),f=u-q,P=Q(lerp(pts[q][0],pts[q+1][0],f)+dx+R(-.004,.004),lerp(pts[q][1],pts[q+1][1],f)+dy+R(-.004,.004));x[i?'lineTo':'moveTo'](...P)}x.stroke()}};
if(o.blank){spk(x,w,h,1400,.14);return}
/* where eyes would be there's only skin going into shadow */
soft(0,.14,74,.3+.16*G,.3);for(const s of[-1,1]){soft(s*.34,.2,34,.34+.16*G,.42,s*.12);
/* brow */
scr([[s*.1,.24-b*.05],[s*.34,.285],[s*.66,.24+b*.05]],8,.7,.02,1.9);
/* cheekbone: a hard edge, and a hollow under it */
soft(s*.6,-.3,32,.3+.22*G,.62,s*-.75);scr([[s*.9,.06],[s*.72,-.13],[s*.47,-.3]],6,.42+.22*min(1,G),.022,1.6);
/* jaw */
scr([[s*.8,-.42],[s*.6,-.68],[s*.3,-.88]],4,.26,.025,1.5);
if(O>1)scr([[s*.18,-.2],[s*.29,-.38]],3,.4,.015,1.3);if(O>3)scr([[s*.62,.3],[s*.78,.1]],3,.3,.02,1.2)}
/* a nose is just the dark underneath it */
soft(0,-.21,13,.6,.45);soft((faceN%2?1:-1)*.11,.0,10,.24,2.4);
for(let i=0;i<min(4,O);i++)scr([[-.36,.5+i*.09],[0,.52+i*.09],[.36,.5+i*.09]],2,.26,.014,1.2);
const hs=(X,Y,dx,dy,l=1.6)=>{x.lineWidth=l;x.lineCap='round';x.beginPath();x.moveTo(X,Y);x.lineTo(X+dx,Y+dy);x.stroke()};
if(o.beard)for(let i=0;i<720;i++){const a=R(-.95,.95),c=R(-.97,-.24);if(c>-.32+abs(a)*.3||(abs(a)<.2&&abs(c+.45)<.04))continue;x.strokeStyle=random()<.7?o.hairc:'rgba(0,0,0,.5)';hs(...Q(a*sqrt(1-c*c),c),R(-2,2),R(6,14))}
if(o.stub){soft(0,-.7,70,.26,.5);for(let i=0;i<260;i++){const a=R(-.9,.9),c=R(-.96,-.34);x.strokeStyle=`rgba(${dk},.4)`;hs(...Q(a*sqrt(1-c*c),c),R(-1,1),R(2,4),1)}}
if(!o.mouth){const c=o.frown||0;soft(0,-.52,26,.2,.4);scr([[-.24,-.45-c*.06],[0,-.46],[.24,-.45-c*.06]],5,.62,.011,1.5);if(o.stash)for(let i=0;i<150;i++){const a=R(-.32,.32);x.strokeStyle=random()<.75?o.hairc:'rgba(0,0,0,.5)';const A0=Q(a,-.29-abs(a)*.25),B0=Q(a*1.15,-.43-abs(a)*.35);hs(...A0,B0[0]-A0[0],B0[1]-A0[1])}}
else soft(0,-.72,40,.2,.4);
"""
# finish: grain, then crush it to a small texture like the old hardware did
tail=tail.replace("spk(x,w,h,1500,.1);x.fillStyle='#fff';x.fillRect(0,0,12,8)});","spk(x,w,h,2600,.2,3);const lo=document.createElement('canvas');lo.width=192;lo.height=96;const y=lo.getContext('2d');y.drawImage(x.canvas,0,0,192,96);x.imageSmoothingEnabled=false;x.drawImage(lo,0,0,w,h);x.fillStyle='#fff';x.fillRect(0,0,12,8)});")
assert "lo.width=192" in tail
s=s[:i]+new+tail+s[j:]
# ---- the little man: his own name, and out of the table
r("const MUM=[","/* his name. One place to change it */\nconst LNAME='Thrimble Skein';\nconst MUM=[")
r("""'"...Rumpelstiltskin. That\\'s what they call me..."'""","""'"...'+LNAME+'. That\\'s what they call me..."'""")
r("(S.nameK?['Rumpelstiltskin']:[])","(S.nameK?[LNAME]:[])");r("o[k]==='Rumpelstiltskin'","o[k]===LNAME")
i=s.index("const DECOY=[");j=s.index("];",i);s=s[:i]+"const DECOY=['Rumpelstiltskin','Corky Threadgill','Pim Buckram','Nibs Wattle','Dobbin Crook','Hobb Nettle','Jasper Twill','Sheepshanks','Bandy Legs','Old Nick','Wicket Barley','Ezekiel Moss'"+s[j:]
open(p,'w').write(s)

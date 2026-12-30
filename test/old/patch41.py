p='/home/claude/game/index.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:120]); s=s.replace(a,b)
r("tex('board',512,256,(x,w,h)=>{fill(x,'#6d4c2f',w,h);",r"""/* everybody it ever was. Seven people who don't look a thing alike, painted into a 42 by 50 frame */
const FOLK=[
{bg:'#6b5a42',sk:'#d2ab8c',w:9.4,h:13,hair:'#a9a196',st:'bun',old:1,spec:1,top:'#26222a',col:'lace',mo:'thin'},
{bg:'#54483a',sk:'#a8724e',w:13,h:13,hair:'#2a1a10',st:'bald',beard:'full',top:'#5a2c22',col:'strap',brow:1.6},
{bg:'#76664a',sk:'#dcb08a',w:9,h:11.6,hair:'#b5642a',st:'curl',top:'#8a7a5a',col:'kerch',frk:1,mo:'smile'},
{bg:'#4e4436',sk:'#6e4630',w:9.6,h:12,hair:'#120c0a',st:'long',top:'#7a3230',col:'lace',mo:'full'},
{bg:'#625846',sk:'#c4946e',w:9.8,h:12.4,hair:'#3a2618',st:'kepi',beard:'stache',top:'#2c3a50',col:'coat',brow:1.3},
{bg:'#4a4034',sk:'#8c6a50',w:11,h:14,hair:'#4a4038',st:'miner',beard:'stub',top:'#4a4a44',col:'strap',old:1,scar:1},
{bg:'#70604a',sk:'#e0b498',w:14,h:12.6,hair:'#6a5a4a',st:'top',beard:'chops',top:'#1c181a',col:'bow',mo:'thin'}];
function folk(x,o,i){const el=(a,b,c,d,k,r=0)=>{x.fillStyle=k;x.beginPath();x.ellipse(a,b,c,d,r,0,7);x.fill()},bx=(a,b,c,d,k)=>{x.fillStyle=k;x.fillRect(a,b,c,d)},dk=a=>`rgba(24,12,8,${a})`,ln=(P,k,l)=>{x.strokeStyle=k;x.lineWidth=l;x.lineCap='round';x.beginPath();P.forEach((p,j)=>x[j?'lineTo':'moveTo'](...p));x.stroke()},{w,h}=o;
bx(-21,-28,42,50,o.bg);const g=x.createRadialGradient(0,-4,4,0,-4,30);g.addColorStop(0,'rgba(255,240,200,.22)');g.addColorStop(1,'rgba(0,0,0,.5)');x.fillStyle=g;x.fillRect(-21,-28,42,50);
if(o.st==='long'){el(0,-3,w+4.5,h+6,o.hair);bx(-w-4.5,-3,2*w+9,20,o.hair)}if(o.st==='bun'){el(0,-18.5,5,4,o.hair);el(0,-6,w+1.6,h+.6,o.hair)}if(o.st==='curl')for(let k=0;k<15;k++){const a=PI+k/14*PI;el(cos(a)*(w+.6),-5+sin(a)*(h-1.5),3.6,3.4,k%2?o.hair:'#9a5220')}
el(0,21,o.w>12?19:16,11,o.top);bx(-3.8-(w>12?1.5:0),5,7.6+(w>12?3:0),8,o.sk);bx(-4,8,8,3,dk(.35));el(0,-3,w,h,o.sk);el(0,3,w*.82,h*.66,o.sk);for(const q of[-1,1])el(q*w,-2,1.8,3,o.sk);
el(w*.5,-1,w*.55,h*.85,dk(.2));el(0,-5.6,w*.86,3.4,dk(.3));for(const q of[-1,1]){el(q*w*.42,-4.6,w*.27,2.7,dk(.42));ln([[q*w*.16,-8.1],[q*w*.44,-8.9],[q*w*.72,-7.8]],o.old?'rgba(150,140,130,.9)':o.hair,o.brow||1);if(o.old){ln([[q*w*.3,1],[q*w*.5,5.6]],dk(.5),.7);ln([[q*w*.6,-3],[q*w*.85,-1.4]],dk(.35),.6)}}
ln([[-.6,-4],[-1.5,.6],[1.3,1.1]],dk(.5),1);const my=5.4;if(o.mo==='full'){el(0,my,3.4,1.5,'#6a2a22');ln([[-3.2,my],[3.2,my]],dk(.7),.6)}else if(o.mo==='smile')ln([[-3.6,my-.8],[0,my+.7],[3.8,my-1.2]],dk(.7),.9);else ln([[-3,my],[3,my+.2]],dk(.7),.9);
if(o.frk)for(let k=0;k<12;k++)el(-5+((k*37)%11),-1+((k*23)%5)*.8,.45,.45,'rgba(140,70,30,.7)');if(o.scar)ln([[-w*.7,-9],[-w*.3,-3],[-w*.42,4]],'rgba(120,40,30,.8)',1);
const hs=(a,b)=>ln([[a,b],[a+R(-.8,.8),b+R(1.5,3.4)]],random()<.75?o.hair:dk(.6),.8);
if(o.beard==='full'){for(let k=0;k<190;k++){const a=R(-1,1);hs(a*w*.96,R(3+(1-abs(a))*3.4-(abs(a)>.7?5:0),12+(1-a*a)*5))}for(let k=0;k<30;k++)hs(R(-4.4,4.4),R(2.4,3.6))}if(o.beard==='stache')for(let k=0;k<44;k++){const a=R(-1,1);ln([[a*4.6,3+abs(a)*1.2],[a*7,4.8+abs(a)*2.6]],o.hair,.9)}if(o.beard==='stub')for(let k=0;k<110;k++){const a=R(-1,1);bx(a*w*.86,R(3.2,10.5-abs(a)*4),.7,.9,dk(.45))}if(o.beard==='chops')for(let k=0;k<110;k++){const q=k%2?1:-1;hs(q*R(w*.62,w*1.08),R(-3,8.6))}
if(o.st==='bun')bx(-w,-15,2*w,3.4,o.hair),el(0,-13.2,w*.9,3,o.hair);if(o.st==='long'){el(-w*.52,-12,w*.62,4.6,o.hair,-.45);el(w*.52,-12,w*.62,4.6,o.hair,.45)}if(o.st==='curl')for(let k=0;k<9;k++)el(-w+k*w/4,-13.6+((k*5)%3)*.7,3,2.6,k%2?o.hair:'#a65a26');if(o.st==='bald')el(-3,-12,4,2,'rgba(255,230,200,.35)');
if(o.st==='kepi'){x.fillStyle='#2c3a50';x.beginPath();x.moveTo(-w-.4,-10.5);x.lineTo(-w+2.6,-21);x.lineTo(w-1.4,-22.5);x.lineTo(w+.4,-10.5);x.fill();bx(-w-.4,-12.4,2*w+.8,2,'#b8923c');el(0,-10,w+.8,1.9,'#14100e')}if(o.st==='miner'){el(0,-13.5,w+1.8,7.5,'#3a332a');bx(-w-3,-13.5,2*w+6,2.6,'#2a241d');bx(-2.6,-20,5.2,5.6,'#8a7a5a');el(0,-17.4,2,2,'#fff0b0')}if(o.st==='top'){bx(-w*.76,-29,w*1.52,17.4,'#171315');bx(-w*.76,-15,w*1.52,2.6,'#5a1a1a');el(0,-12,w+3.4,2.1,'#171315')}
if(o.spec)for(const q of[-1,1]){x.strokeStyle='#c8b070';x.lineWidth=.9;x.beginPath();x.ellipse(q*3.9,-4.5,2.9,2.7,0,0,7);x.stroke()}
if(o.col==='lace')for(let k=-4;k<=4;k++)el(k*1.9,12.4+abs(k)*.4,1.5,1.6,'#e8e0cc');if(o.col==='strap')for(const q of[-1,1])bx(q*8-1.5,12,3,12,'#241a12');if(o.col==='kerch'){x.fillStyle='#35607a';x.beginPath();x.moveTo(-6.5,10.5);x.lineTo(6.5,10.5);x.lineTo(0,19);x.fill()}if(o.col==='coat'){for(let k=0;k<3;k++)el(0,14+k*3,.9,.9,'#d8b04a');bx(-7,10.6,14,2.4,'#1c2636')}if(o.col==='bow'){x.fillStyle='#e8e0cc';x.fillRect(-4,11,8,11);x.fillStyle='#7a1c1c';x.beginPath();x.moveTo(-5.5,10);x.lineTo(5.5,14.4);x.lineTo(5.5,10);x.lineTo(-5.5,14.4);x.fill()}}
tex('board',1024,512,(x,w,h)=>{x.scale(2,2);w=512;h=256;fill(x,'#6d4c2f',w,h);""")
i=s.index("const G=['#b98a68',");j=s.index("/* what he calls it, written over",i);s=s[:i]+s[j:]
i=s.index("if(i<8)x.drawImage(i<7?G[i]:FC.nob.cv");j=s.index("x.fillStyle='rgba(120,84,40,.3)'",i)
s=s[:i]+"if(i<7)folk(x,FOLK[i],i);else if(i===7)x.drawImage(FC.nob.cv,190,38,132,166,-19,-26,38,48);else{/* you. Just the shape of somebody */\nx.fillStyle='#7a6246';x.fillRect(-21,-28,42,50);x.fillStyle='#0e0a08';x.beginPath();x.ellipse(0,-6,9.2,11.6,0,0,7);x.fill();x.fillRect(-4.2,2,8.4,9);x.beginPath();x.moveTo(-20,23);x.bezierCurveTo(-19,10,-10,10,-4,8);x.lineTo(4,8);x.bezierCurveTo(10,10,19,10,20,23);x.fill()}"+s[j:]
s=s.replace("x.fillStyle='rgba(120,84,40,.3)';x.fillRect(-21,-28,42,50);x.restore();if(i<7){x.strokeStyle='#a01812';x.lineWidth=5;","x.fillStyle='rgba(120,84,40,.2)';x.fillRect(-21,-28,42,50);x.restore();if(i<7){x.strokeStyle='rgba(160,24,18,.82)';x.lineWidth=2.6;")
open(p,'w').write(s)

const t=T[15];await load(t.start,1);const s=t.steps[0];LOSE=s.lose;SLYW=s.sw;POL=(o)=>0;
const OUT=[scn,mode,+pl.x.toFixed(2),+pl.z.toFixed(2),s.a,s.seed];seedG(s.seed);
const nm=s.a.slice(s.a.indexOf('|')+1);const L=USE.town.filter(u=>uid(u)===nm);OUT.push('matches',L.length,L.map(u=>[u.x,u.z,!!(!u.on||u.on())]));
const r=await doAct(s.a,s.seed);OUT.push('r',r,scn,mode,+pl.x.toFixed(2),+pl.z.toFixed(2),'stone',S.stone,CUR.ln.slice(0,3));
return JSON.stringify(OUT)

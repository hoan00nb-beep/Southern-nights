window.SAID=[];const s0=say;say=(w,t,o)=>{SAID.push((w||'(you)')+': '+t+(o?' ['+o.join(' / ')+']':''));return s0(w,t,o)};nx=0;
await loop(200,1);ERR.push(JSON.stringify(SAID));

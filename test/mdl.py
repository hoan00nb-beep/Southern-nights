# turns the models copied out of Blender into a block of script for the game
import json,base64,numpy as np
D=json.load(open('/home/claude/mdl/game_models.json'))
def arr(k):
    o=D[k];return np.array(o['v'],np.float64).reshape(-1,3),np.array(o['t'],np.int64).reshape(-1,3),np.array(o['c'],np.float64).reshape(-1,3)
def enc(v,t,c):
    s=float(np.abs(v).max())/32000;P=np.round(v/s).astype('<i2');I=t.astype('<u2');C=np.round(np.clip(c,0,1)**(1/2.2)*255).astype(np.uint8)
    return '{nv:%d,nt:%d,s:%r,d:"%s"}'%(len(v),len(t),s,base64.b64encode(P.tobytes()+I.tobytes()+C.tobytes()).decode())
S=1.08;EY=(-.10,.09)          # wolf: Blender (x, y forward is -y, z up) -> head space (x, y up, z forward), eyes land where the old ones were
def wolf(v,piv=(0,0,0)):
    return np.stack([v[:,0]*S,(v[:,2]-EY[1])*S+.064,-(v[:,1]-EY[0])*S+.105],1)-np.array(piv)
PIV=wolf(np.array([[0,.05,-.012]]))[0]
out={}
v,t,c=arr('wf_head');out['wh']=enc(wolf(v),t,c)
v,t,c=arr('wf_jaw');out['wj']=enc(wolf(v,PIV),t,c)
v,t,c=arr('wf_eyes');out['we']=enc(wolf(v),t,c)
SF=.77
v,t,c=arr('nb_face');out['nf']=enc(np.stack([v[:,0]*SF,(v[:,2]-1.524)*SF,-v[:,1]*SF],1),t,c)
SH=.62
v,t,c=arr('nb_handL');w=v-np.array([.243,-.031,1.077]);out['hl']=enc(np.stack([w[:,1],-w[:,2],-w[:,0]],1)*SH,t,c)
v,t,c=arr('nb_handR');w=v-np.array([-.243,-.031,1.077]);out['hr']=enc(np.stack([-w[:,1],-w[:,2],w[:,0]],1)*SH,t,c)
js='const BMD=(()=>{const D={'+','.join('%s:%s'%kv for kv in out.items())+'},o={};for(const k in D){const q=D[k],b=Uint8Array.from(atob(q.d),c=>c.charCodeAt(0)),P=new Int16Array(b.buffer,0,q.nv*3),I=new Uint16Array(b.buffer,q.nv*6,q.nt*3),C=b.subarray(q.nv*6+q.nt*6);o[k]=mk(g=>{for(let t=0;t<q.nt;t++){const ix=[I[3*t],I[3*t+1],I[3*t+2]],p=ix.map(i=>[P[3*i]*q.s,P[3*i+1]*q.s,P[3*i+2]*q.s]),n=norm(cross(sub(p[1],p[0]),sub(p[2],p[0])));ix.forEach((i,j)=>g.v.push(p[j][0],p[j][1],p[j][2],n[0],n[1],n[2],0,0,C[3*i]/255,C[3*i+1]/255,C[3*i+2]/255))}})}o.piv=[%r,%r,%r];return o})();\n'%tuple(float(x) for x in PIV)
open('/home/claude/mdl/mdl.js','w').write(js);print(len(js),PIV)

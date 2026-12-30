import re,sys
# mkst.py [game.html] [folder to write studio.html and audit.html into]. With no folder they go in /home/claude/bp, as before.
OUT=sys.argv[2] if len(sys.argv)>2 else '/home/claude/bp'
s=open(sys.argv[1] if len(sys.argv)>1 else '/home/claude/game/index.html').read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:70]);s=s.replace(a,b)
rep("vec2 f=gl_FragCoord.xy;vec2 v=f/rs-.5;c*=1.-dot(v,v)*.75;","vec2 f=gl_FragCoord.xy;")
rep("c+=(g-.5)*.05;","c+=(g-.5)*.008;")
rep("c=floor(c*22.+b)/22.;","c=floor(c*110.+b)/110.;")
rep("return{b,n:this.v.length/11}}}","const o_={b,n:this.v.length/11,v:new Float32Array(this.v)};return o_}}")
s=s.replace("antialias:false","antialias:true,preserveDrawingBuffer:true")
open(OUT+'/studio.html','w').write(s)
# the same, but every flat board in a room remembers where it is (for the clipping check)
rep("box(x,y,z,w,h,d,k,s=1){","box(x,y,z,w,h,d,k,s=1){(this.bx=this.bx||[]).push([bm.slice(),x-w/2,y,z-d/2,x+w/2,y+h,z+d/2]);")
rep("v:new Float32Array(this.v)}","v:new Float32Array(this.v),bx:this.bx}")
rep('<.12)return}','<-9)return}')
open(OUT+'/audit.html','w').write(s)

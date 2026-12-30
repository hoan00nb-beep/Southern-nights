s=open('/home/claude/test/tl.py').read().split("\nT1=")[0]
s=s.replace("c.width=1500;c.height=846","c.width=1500;c.height=1170").replace("x.drawImage(cv,(n%3)*500,(n/3|0)*282,500,282)","x.drawImage(cv,(n%5)*300,(n/5|0)*585,300,585)").replace("(n%3)*500+6,(n/3|0)*282+14","(n%5)*300+6,(n/5|0)*585+14").replace("n>=9","n>=10").replace("n=9;","n=10;")
d=open('/home/claude/test/doc.py').read().replace("exec(open('/home/claude/test/tl.py').read().split(\"\\nT1=\")[0].replace('import asyncio,base64,sys','import asyncio,base64,sys'))","").replace("{'width':1000,'height':564}","{'width':390,'height':760}").replace("test/dc{nm}","test/pp{nm}")
exec(compile(s+"\n"+d,'p','exec'))

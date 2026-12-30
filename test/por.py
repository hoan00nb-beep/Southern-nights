import re
s=open('tl.py').read()
s=s.replace("{'width':1000,'height':564}","{'width':390,'height':760}").replace("c.width=1500;c.height=846","c.width=1500;c.height=1200").replace("x.drawImage(cv,(n%3)*500,(n/3|0)*282,500,282)","x.drawImage(cv,(n%5)*300,(n/5|0)*585,300,585)").replace("(n%3)*500+6,(n/3|0)*282+14","(n%5)*300+6,(n/5|0)*585+14").replace("n>=9","n>=10").replace("n=9;","n=10;").replace("f'tl{nm}","f'po{nm}")
exec(compile(s,'por','exec'))

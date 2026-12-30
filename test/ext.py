import re
s=open('/home/claude/game/index.html').read()
fn=[(m.start(),m.group(1) or m.group(2) or m.group(3)) for m in re.finditer(r"(?:async )?function (\w+)\(|\bconst (\w+)=|,(\w+)=(?=[\[{(])",s)]
P=re.compile(r"(say|cap|chat|tellNext|whoAre|pick|report)\(|'((?:[^'\\\n]|\\.)*)'|`((?:[^`\\]|\\.)*)`|\bif\(((?:[^()]|\([^()]*\)){1,70})\)|(else)\b|(?:async )?function (\w+)\(|\bconst (\w+)=(?=[\[{])|\bname:|(\w+)\.name,")
def un(x): return x.replace("\\'","'")
def prose(x): return (re.search(r"[A-Za-z]{2,}.* .*[a-z]",x) or re.search(r"^[A-Z\"(.][A-Za-z' ]+[.?!\"]+$",x)) and not re.search(r"\d+px|rgba|sans|gl_|vec\d|=>|<|\.style|Georgia",x)
cur='';buf=[];st=False
import sys
a,b=int(sys.argv[1]),int(sys.argv[2])
off=0
for n,l in enumerate(s.split('\n'),1):
    if a<=n<=b:
        o='';any_=False
        for m in P.finditer(l):
            g=m.groups()
            if g[0]: o+=' '+{'say':'§','cap':'CAP'}.get(g[0],g[0])
            elif g[1] is not None or g[2] is not None:
                x=un(g[1] if g[1] is not None else g[2])
                if prose(x): o+=' «'+x+'»';any_=True
                elif re.match(r'^[A-Z][a-z]+( [a-zA-Z]+)*$',x): o+=' '+x
                elif len(x)>1 and '.' in x[-1:]: o+=' «'+x+'»'
            elif g[3]: o+=' if('+g[3]+')'
            elif g[4]: o+=' else'
            elif g[5]: o+='\n  == '+g[5]+':'
            elif g[6]: o+='\n  == '+g[6]+':'
            elif g[7]: o+=' '+g[7]+':'
        if any_:
            # drop ifs with nothing
            o=re.sub(r"( if\([^«\n]*?\))+(?= if\(|\n|$)",'',o)
            print(n,o)

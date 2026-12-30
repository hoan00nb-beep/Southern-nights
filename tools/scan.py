#!/usr/bin/env python3
"""Check before anything goes to GitHub (Noah's security rule 1).
Usage: python3 scan.py <folder that is a git clone>   -> prints what it found; exit 1 if anything needs a look.
Looks at every tracked file, and every new file that is not ignored, for: keys/tokens/passwords, private keys, emails, phone numbers,
home-folder paths with a user name in them, web addresses, and lines that download or install things."""
import re,subprocess,sys,collections
root=sys.argv[1]
files=[f for f in subprocess.run(['git','-C',root,'ls-files','-z','--cached','--others','--exclude-standard'],capture_output=True).stdout.decode().split('\0') if f]
B64=set(b'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/=_-')
def blob(d,a,b):
    w=d[max(0,a-48):a]+d[b:b+48]
    return len(w)>=64 and all(c in B64 for c in w)
P={
 'key or token':rb'(sk-[A-Za-z0-9_-]{24,}|ghp_[A-Za-z0-9]{30,}|gho_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{30,}|AKIA[0-9A-Z]{16}|AIza[0-9A-Za-z_-]{35}|xox[baprs]-[A-Za-z0-9-]{10,}|msy_[A-Za-z0-9]{20,}|Bearer\s+[A-Za-z0-9._-]{24,})',
 'private key':rb'-----BEGIN [A-Z ]*PRIVATE KEY-----',
 'password or secret written in':rb'(?i)\b(password|passwd|pwd|secret|api[_-]?key|apikey|access[_-]?token|auth[_-]?token)\b\s*[:=]\s*["\'][^"\'\s]{6,}["\']',
 'email address':rb'[A-Za-z0-9._%+-]{2,}@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,10}\b',
 'phone number':rb'(?<![\d.-])(?:\(\d{3}\)\s?|\d{3}[-.\s])\d{3}[-.\s]\d{4}(?![\d.-])',
 'home folder with a user name':rb'(?:[A-Za-z]:\\\\?Users\\\\?(?!YOU\b)[^\\/\s"\']{1,40}|/Users/[^/\s"\']{1,40}|/home/(?!claude\b)[^/\s"\']{1,40})',
 'downloads or installs something':rb'(?m)^.*\b(?:pip3? install|npm (?:i|install)\b|npx |curl |wget |apt(?:-get)? install|brew install|git clone)\b.*$',
}
C={k:re.compile(v) for k,v in P.items()}
URL=re.compile(rb'https?://[A-Za-z0-9.-]+\.[A-Za-z]{2,}[^\s"\'<>)\\\]]*')
hits=collections.defaultdict(list);blobs=collections.Counter();dom=collections.defaultdict(set)
SELF={'tools/scan.py'}   # the checker itself: its search patterns look like hits
for f in files:
    if f in SELF:continue
    try:d=open(root+'/'+f,'rb').read()
    except Exception as e:print('cannot read',f,e);continue
    for k,rx in C.items():
        for m in rx.finditer(d):
            if blob(d,m.start(),m.end()):blobs[k]+=1;continue
            hits[k].append((f,m.group(0)[:110].decode('utf-8','replace')))
    for m in URL.finditer(d):
        if blob(d,m.start(),m.end()):continue
        h=re.match(rb'https?://([^/:?#]+)',m.group(0)).group(1).decode().lower();dom[h].add(f)
print('files looked at:',len(files))
for k in P:
    L=hits[k];u=collections.Counter((f,t) for f,t in L)
    print(f'\n## {k}: {len(L)} hit(s) in {len(set(f for f,_ in L))} file(s)'+(f'   [{blobs[k]} more were inside packed model/sound data, not real]' if blobs[k] else ''))
    for (f,t),n in list(u.items())[:int(sys.argv[2]) if len(sys.argv)>2 else 12]:print(f'   {f}: {t!r}'+(f' x{n}' if n>1 else ''))
print('\n## web addresses written in the files, by site:')
for h,fs in sorted(dom.items(),key=lambda x:-len(x[1])):print(f'   {h}: {len(fs)} file(s), e.g. {sorted(fs)[0]}')
bad=sum(len(hits[k]) for k in ('key or token','private key','password or secret written in'))
sys.exit(1 if bad else 0)

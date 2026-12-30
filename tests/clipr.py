import json,glob,sys
o={}
for f in glob.glob('/tmp/clip_*.json'):
  for k,v in json.load(open(f)).items():
    if k not in o or o[k]['d']<v['d']: o[k]=v
L=sorted(o.items(),key=lambda q:-q[1]['d'])
print(len(L))
for k,v in L[:int(sys.argv[1])]: print(round(v['d'],3),round(v['n'],2),v['f'],k,'|',v['at'])

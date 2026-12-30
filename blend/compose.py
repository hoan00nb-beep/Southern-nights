import sys,json;sys.path.insert(0,'/home/claude/blend')
import mksheet2 as m
from PIL import Image
SH='/home/claude/blend/sheets/';inch=m.inch;ft=m.ft
names={'emmett':'Emmett Rowe','nobody':'Nobody','abel':'Abel Finch','cobb':'Cobb','tully':'Tully Crane','oscar':'Oscar Laboux'}
cm=json.load(open(m.SRC+'counts_men.json'));info={}
for k,nm in names.items():
    D,dm=m.man_dims(k);dm=dm[:4];c=cm[k]
    m.sheet(k+'M',nm+', middle version (%d parts, %s triangles)'%(c['mid'][0],format(c['mid'][2],',')),dm,SH+k+'_mid.jpg',D['top']*1.1,D['top']/2)
    info[k]={'name':nm,'top':D['top'],'HIP':D['HIP'],'S':D['S'],'RY':D['RY'],'RX':D['RX'],'H':D['H'],'counts':{lv:c[lv] for lv in('hi','mid','low')},'parts':sorted(D['dims'].keys())}
    tor=[v for n,v in D['dims'].items() if any(x in n for x in(' shirt',' coat',' jacket',' vest')) and 'button' not in n]
    info[k]['body_w']=max(v[1] for v in tor)-min(v[0] for v in tor);info[k]['body_d']=max(v[3] for v in tor)-min(v[2] for v in tor)
    sl=[v for n,v in D['dims'].items() if 'upper sleeve L' in n][0];info[k]['sleeve']=None
D=json.load(open(m.SRC+'dims_pell_mid.json'));top=D['top']
dm=[('v',0,top,-.56,inch(top),-1),('v',0,.774,.5,inch(.774)+' hip',1),('h',-.1935,.1935,1.2015,inch(.387)+' shoulders',1),('v',1.292,1.638,.42,inch(.346)+' head',1)]
m.sheet('pellM','Mrs. Pell, middle version (49 parts, 6,976 triangles)',dm,SH+'pell_mid.jpg',top*1.1,top/2)
for k,nm in(('siren','The woman in the water'),('cat','The cat'),('piano','The saloon piano'),('saloon','The Swallow, from the street')):
    D=json.load(open(m.SRC+'dims_%s_mid.json'%k));b=D['box'];lo,hi=b['lo'],b['hi'];c=D['counts']
    w=hi[0]-lo[0];h=hi[2]-lo[2];dp=hi[1]-lo[1]
    dm=[('v',lo[2],hi[2],lo[0]-w*.05,ft(h)+' tall',-1),('h',lo[0],hi[0],lo[2]-h*.03,ft(w)+' wide',1)]
    m.propsheet(k+'M',nm+', middle version (%d parts, %s triangles)'%(c['mid']['parts'],format(c['mid']['tris'],',')),dm,SH+k+'_mid.jpg',b,b['scale'],face=k in('siren','cat'))
    info[k]={'name':nm,'w':w,'h':h,'d':dp,'counts':{lv:[c[lv]['parts'],c[lv]['verts'],c[lv]['tris']] for lv in c},'parts':sorted(D['dims'].keys()),'dims':D['dims']}
json.dump(info,open('/home/claude/blend/out/info_all.json','w'))
for k in info:print(k,{a:(round(v,3) if isinstance(v,float) else v) for a,v in info[k].items() if a not in('parts','dims','name')})
def stack(ns,out):
    ims=[Image.open(SH+n+'_mid.jpg').resize((1600,600)) for n in ns];W=Image.new('RGB',(1600,600*len(ims)))
    for i,im in enumerate(ims):W.paste(im,(0,600*i))
    W.save(out,quality=80)
stack(['cobb','tully','oscar'],'/tmp/s2.jpg');stack(['siren','piano','saloon'],'/tmp/s4.jpg')

import json
ex=json.load(open('/home/claude/bp/j_ex.json'))
G=39.3701
def coat(h,rows,skirt=None,**o):
    K=G*h;i=lambda v:round(v*K,2)
    d=dict(set=i(.006),cols=30,rows=[[i(r[0]),i(r[1]),i(r[2]),i(r[3]),r[4]] for r in rows])
    if skirt:d['skirt']=[[i(v) for v in r] for r in skirt];d['waistGive']=i(.13)
    d['lapel']=[[i(y),i(w)] for y,w in o['lapel']];d['lapelTone']=o.get('tone',1.55)
    d['collar']=[i(v) for v in o['collar']];d['vest']=[i(o['vest'][0]),i(o['vest'][1]),o['vest'][2]]
    d['buttons']=[[i(y),i(o.get('bx',.008))] for y in o['buttons']];d['button']=i(o.get('bs',.0206))
    if 'btone' in o:d['btone']=o['btone']
    if o.get('tie'):t=o['tie'];d['tie']=dict(y=i(t['y']),out=i(t['out']),knot=i(t['knot']),len=i(t['len']),w=i(t['w']),loop=i(t['loop']),c_=t['c'])
    return d
rows=[(.587,.074,.066,.07,72),(.572,.118,.078,.092,64),(.55,.198,.092,.106,53),(.515,.243,.106,.118,42),(.468,.255,.118,.124,32),(.40,.243,.126,.126,23),(.32,.225,.126,.121,13),(.25,.205,.12,.114,4),(.21,.196,.117,.111,0),(.13,.183,.111,.106,0),(.05,.177,.109,.105,0),(0,.177,.11,.106,0)]
sk=[(0,.177,.11,.106),(-.05,.186,.116,.112),(-.13,.2,.124,.121),(-.25,.216,.133,.132),(-.38,.23,.141,.142),(-.5,.24,.148,.15),(-.61,.247,.152,.155),(-.72,.251,.155,.158)]
lap=[(.5,.034),(.482,.04),(.4815,.082),(.44,.076),(.38,.066),(.32,.05),(.26,.026),(.212,.004)]
J=ex['judge'];J['name']='The man upstairs';J['frame']='broad'
J['coat']=coat(1.42,rows,sk,lapel=lap,collar=[.488,.583,.014,.052],vest=[.562,.17,.955],buttons=[.165,.1,.035],tie=dict(y=.535,out=.0055,knot=.0233,len=.14,w=.0206,loop=.0465,c=[.2,.17,.18]))
J['hatCut']=dict(sides=32,dip=1.3,bandTone=[2.1,1.95,1.7],brim=[[.05,.8],[9.5,.8],[15.9,1.15],[19.7,1.9],[20.2,1.4],[15.9,.25],[.05,0]],crown=[[8.65,.3],[8.5,4.4],[8.8,8.7],[8.6,9.35],[8.1,9.6],[.05,9.25]],band=[[8.85,.75],[8.78,2.8]])
# waist-length: the doctor's gray coat and Sly's plum one. narrower across, and the hem comes down over the hip
def short(wd,op=1,hem=-.115):
    r=[(.587,.076,.066,.07,70*op),(.572,.105,.076,.088,62*op),(.55,.15,.088,.1,52*op),(.515,.182,.1,.111,42*op),(.468,.196,.112,.118,33*op),(.40,.198,.122,.121,25*op),(.32,.188,.124,.117,15*op),(.25,.175,.119,.111,5*op),(.21,.169,.115,.108,0),(.13,.162,.11,.104,0),(.05,.172,.112,.108,0),(-.03,.187,.118,.114,2),(hem,.195,.122,.12,9)]
    return [(a,b*wd,c*(1+(wd-1)*.6),d*(1+(wd-1)*.6),e) for a,b,c,d,e in r]
D=ex['doctor'];D['frame']='slim';D['coat']=coat(.95,short(.9),lapel=[(y,w*.72) for y,w in lap],collar=[.488,.583,.012,.042],vest=[.562,.17,.955],buttons=[.17,.1,.03],bs=.017,tone=1.12,btone=[.2,.18,.17],tie=dict(y=.535,out=.006,knot=.021,len=.1,w=.016,loop=.032,c=[.17,.14,.16]))
B=json.loads(json.dumps(D));B['id']='doctor2';B['name']='Doctor Abrams, after a dose'
for k,(h,w,l,hs) in {'doctor2':(1.01,1.03,1.04,1.1)}.items():
    B['joints']=dict(hip=round(.86*h*G,2),shoulders=round(2*.192*w*h*G,2),head=round(D['joints']['head']/(.95*1.13)*h*hs,2),sleeve=round(.112*l*h*G,2))
B['coat']=coat(1.01,short(1.03),lapel=[(y,w*.72) for y,w in lap],collar=[.488,.583,.012,.042],vest=[.562,.17,.955],buttons=[.17,.1,.03],bs=.017,tone=1.12,btone=[.2,.18,.17],tie=dict(y=.535,out=.006,knot=.021,len=.1,w=.016,loop=.032,c=[.17,.14,.16]))
ex['doctor2']=B
S=ex['sly'];S['frame']='slim';S['coat']=coat(1.19,short(1.24),lapel=[(y,w*.95) for y,w in lap],collar=[.488,.583,.013,.05],vest=[.562,.17,.955],buttons=[.17,.1,.03],bs=.02,tone=1.4,btone=[.86,.66,.3])
# Crimson Jack: his own red frock coat, cut like the one upstairs
h=1.06;k=ex['cabin']
JR=[(a,b*(.86 if a>.2 else 1.02),c*(.95 if a>.2 else 1.03),d*(.95 if a>.2 else 1.03),e) for a,b,c,d,e in rows]
JS=[(a,b*(1.02-.1*min(1,-a/.4)),c*1.03,d*1.03) for a,b,c,d in sk]
ex['jack']=dict(id='jack',name='Crimson Jack',face='#d6ad8e',frame='square',fat=0,joints=dict(hip=round(.86*h*G,2),shoulders=round(2*.215*h*G,2),head=round(k['joints']['head'],2),sleeve=round(.112*h*G,2)),paint=dict(coat='#800b0d',pants='#131111',shirt='#dbd4c2',shoes='#0f0d0d',cuff='#e0d9c7',hatc='#800b0d'),wear=[['hicol','#66090a'],['bowt','#0f0d0d']],hat='topper',coat=coat(h,JR,JS,lapel=lap,collar=[.488,.583,.014,.05],vest=[.562,.17,.955],buttons=[.165,.1,.035],bs=.02,tone=1.25,btone=[.8,.62,.3]))
FR=dict(pell='square',cobb='square')
for v in ex.values():v.setdefault('frame','square')
ex['cabin']['name']='The bandaged man';ex['nobody']['name']='Nobody';ex['hezekiah']['name']='Hezekiah Nettlebone';ex['corner']['name']='The man in the corner';ex['desk']['name']='The lady at the hotel';ex['emmett']['name']='Emmett Rowe'
# the coroner, drawn fresh: tall, thin, stooped, dressed for the table
u=ex['undertaker'];u['name']='The undertaker'
u['joints']=dict(hip=37.6,shoulders=17.2,head=13.4,sleeve=4.3);u['fat']=0;u['face']='#9c9a86'
u['paint']=dict(coat='#211d1c',slv='#8a8472',pants='#1d1a19',shirt='#8a8472',glove='#2a1512',garter='#141010',shoes='#17110f')
u['wear']=[['rapron','#3d2c22'],['mask','#a29a80'],['cap','#8f8974']]
json.dump(ex,open('/home/claude/bp/blue.json','w'),indent=1)

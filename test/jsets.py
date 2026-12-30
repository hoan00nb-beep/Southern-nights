B=dict(x=.3,z=-.2,yaw=0,y=0)
def S_(n,**k):
    p=dict(B);p.update(k.pop('p',{}));return dict(n=n,p=p,**k)
SETS['body']=[S_('front',d=2.9,y=1.35,cy=1.5,fov=72),S_('3/4',a=.7,d=2.9,y=1.35,cy=1.5,fov=72),S_('side',a=1.57,d=2.9,y=1.35,cy=1.5,fov=72),S_('back',a=3.14,d=2.6,y=1.35,cy=1.5,fov=75),
 S_('walk',a=.9,d=2.9,y=1.35,cy=1.5,fov=72,p=dict(walk=1),t=1.3),S_('walk side',a=1.57,d=2.9,y=1.35,cy=1.5,fov=72,p=dict(walk=1),t=.45),S_('no lantern',a=.4,d=2.9,y=1.35,cy=1.5,fov=72,p=dict(hold=None)),S_('hands',a=.5,d=1.3,y=1.0,cy=1.2,fov=60,p=dict(hold=None))]
FA=dict(d=1.0,y=2.42,cy=2.25,fov=45)
SETS['face']=[S_('smile .1',**FA,p=dict(smile=.1)),S_('smile .5',**FA,p=dict(smile=.5)),S_('smile 1 mo 0',**FA),S_('smile 1 mo .5',**FA,p=dict(mo=.5)),S_('smile 1 mo 1',**FA,p=dict(mo=1)),S_('smile 1.7 mo 1',**FA,p=dict(mo=1,smile=1.7)),S_('smile 2.1 mo1 gape .2',**FA,p=dict(mo=1,smile=2.1,gape=.2)),S_('gape 1.45',**FA,p=dict(mo=1,gape=1.45)),
 S_('smile .1 gape .5',**FA,p=dict(smile=.1,gape=.5)),S_('blink',**FA,p=dict(blink=1)),S_('look left',**FA,p=dict(stare=0,look=[5,2.4,3])),S_('3/4 face',a=.8,**FA,p=dict(mo=1)),S_('side face',a=1.57,**FA,p=dict(mo=1)),S_('hat tilt, eb',**FA,p=dict(htilt=.2,eb=1)),S_('no hat',**FA,p=dict(hat=None,smile=.1)),S_('low angle',d=.9,y=2.42,cy=1.6,fov=50,p=dict(mo=1))]

SETS['b1']=[S_('front',d=2.5,y=1.4,cy=1.5,fov=66),S_('3/4',a=.7,d=2.5,y=1.4,cy=1.5,fov=66),S_('side',a=-1.57,d=2.5,y=1.4,cy=1.5,fov=66),S_('back 3/4',a=2.5,d=2.5,y=1.4,cy=1.5,fov=66),S_('walk',a=.9,d=2.5,y=1.4,cy=1.5,fov=66,p=dict(walk=1),t=1.3),S_('walk side',a=-1.57,d=2.5,y=1.4,cy=1.5,fov=66,p=dict(walk=1),t=.45)]
SETS['b2']=[S_('hands',a=.4,d=1.2,y=1.0,cy=1.2,fov=60,p=dict(hold=None)),S_('lantern hand',a=-.5,d=1.1,y=1.0,cy=1.2,fov=60),S_('feet',a=.5,d=1.2,y=.25,cy=.6,fov=55),S_('chest',a=.3,d=1.3,y=1.9,cy=1.8,fov=55),S_('arm up',a=.5,d=2.3,y=1.6,cy=1.5,fov=66,p=dict(aR=[1.4,.3,.1,0,0,0,.2,0],aL=[.8,1.5,.2,0,0,0,.9,0])),S_('point',a=.5,d=2.3,y=1.6,cy=1.5,fov=66,p=dict(hold=None,aR=[1.3,.2,.1,0,0,0,1,1]))]

SETS['f2']=[S_('smile 1 mo 0',**FA),S_('gape .5',**FA,p=dict(gape=.5)),S_('gape 1.45 (yell)',**FA,p=dict(mo=1,gape=1.45)),S_('look his left (+x)',**FA,p=dict(stare=0,look=[5,2.4,3])),S_('look up',**FA,p=dict(stare=0,look=[.3,6,2])),S_('smile 2.1 mo 1',**FA,p=dict(mo=1,smile=2.1)),S_('chuckle jo .8',**FA,p=dict(jo=.8)),S_('hs 1.6',**FA,p=dict(hs=1.6,mo=1)),S_('bleed',**FA,p=dict(mo=1,eb=1),js='bleed(1)')]

SETS['op']=[S_('open 1',**FA,p=dict(jo=1)),S_('open 1.8',**FA,p=dict(jo=1.8)),S_('open 2.6',**FA,p=dict(jo=2.6)),S_('open 3.4',**FA,p=dict(jo=3.4)),S_('open 2.6 side',a=1.2,**FA,p=dict(jo=2.6)),S_('open 3.4 3/4',a=.7,**FA,p=dict(jo=3.4))]

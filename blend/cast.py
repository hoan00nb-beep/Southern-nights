# The men of Mercy: one sheet of numbers each, from the blueprints page and the game's current cast. Run man.py with WHO=one of these.
IN=1/39.3701
def who(tag,hip_in,sh_in,head_in,**k):
    h=hip_in*IN/.86;d=dict(tag=tag,h=h,sw=sh_in*IN,hs=head_in/12.085/h,f=(.12305,.15345,.13));d.update(k);return d
EK=1.083      # Noah, 29 Dec: Emmett stands a little taller than Nobody, since Nobody fits inside him. Every Emmett number grows by this much: 72.0 in becomes 78.0 (Nobody is 76.8)
CAST={
'emmett':who('Emmett',34.54*EK,17.27*EK,13.8*EK,skin='#c08a62',hair='#3a2616',facial='stash',glove='#3d261a',td=1.3,tw=1.12,seed=3,
    face=dict(age=1.5,gaunt=.5,brow=.5,nose=1.05,chin=.6,taper=.28),
    out=dict(top='jacket',coat='#704d33',shirt='#b8a88a',pants='#404557',weave=.14,acc=dict(susp='#3d261a',kerch='#853324'))),
'nobody':who('Nobody',37.24,15.27,13.96,skin='#d6cfc0',hair='#c9c2b0',hairstyle='balding',eyes=0,lids=1,brows=0,limb=.839,seed=5,
    face=dict(age=2,gaunt=1.2,hollow=1,brow=0,nose=1,chin=.3,taper=.22),
    out=dict(top='coat',coat='#787369',shirt='#787369',pants='#666159',boot='tall',bootc='#6b4526',mud=.3,buttons=5,acc=dict(standcollar='#8c877a'))),
'abel':who('Abel',36.23,16.3,13.7,skin='#cf9c78',hair='#7a4a20',facial='stub',limb=.901,td=1.15,seed=7,f=(.1284,.15345,.13),
    face=dict(age=.3,gaunt=.4,brow=.1,nose=1,chin=.45,taper=.3),
    out=dict(top='jacket',coat='#9e8c6b',shirt='#998c73',pants='#33405c',hat='stet',hatc='#8f6e42',acc=dict(susp='#4d2e1a',kerch='#2e4d80',band='#0f0d0d'))),
'cobb':who('Cobb',31.49,17.95,13.37,skin='#9c6a4c',hair='#20140e',facial='beard',fat=1,limb=1.239,seed=9,f=(.1391,.15345,.14),
    face=dict(age=2,gaunt=.2,brow=.8,nose=1.3,chin=.5,taper=.24,jowl=.5,beardv=1),
    out=dict(top='smock',coat='#802921',shirt='#998c73',pants='#334561',pstripe=6,hat='cap',hatc='#6b758f',hatband='#4a5266',belly=.92,acc=dict(bib='#334561',kerch='#ccbd99'))),
'tully':who('Tully',37.92,16.31,13.94,skin='#b98a68',hair='#8a8276',facial='stash',hairstyle='balding',limb=.861,seed=11,
    face=dict(age=4,gaunt=.8,brow=.8,nose=1.4,chin=.5,taper=.3,jowl=.35,nd=.11,md=.09),
    out=dict(top='vest',coat='#4d5c33',shirt='#d6ccb3',pants='#42382e',hat='bowl',hatc='#3d332b',acc=dict(bowtie='#9e1f1a',chain='#f2bd52',garter='#991f1a'))),
'oscar':who('Oscar',31.15,16.51,13.34,skin='#d9ac8c',hair='#4a3322',facial='stash',fat=1,limb=1.161,seed=13,f=(.13268,.15345,.14),
    face=dict(age=1.2,gaunt=.05,brow=-.2,nose=1.1,chin=.25,taper=.12,jowl=.8,red=.6),
    out=dict(top='coat',coat='#d1d1c4',shirt='#b8b8ad',pants='#383333',buttons=4,btn='#8a8a80',btna=.0,belly=1.06,acc=dict(bowtie='#1f1c21',towel='#e3dcc0',comb='#140f0f',bandage='#d9c38a'))),
}

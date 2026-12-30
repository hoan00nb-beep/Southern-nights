# Spread every model out in the Blender file so they can be looked at. Nothing is rebuilt: each model's collection gets a "Stand" (an empty) and rides on it.
# Rows, front to back: PS1, middle, detailed. The judge stays where he was (lanky at the middle, his low version beside him).
import bpy,math
R=bpy.data.texts['snrun'].as_module()
COLS=[('Pell','Mrs. Pell',3.2),('Emmett','Emmett Rowe',4.7),('Nobody','Nobody',6.2),('Abel','Abel',7.7),('Cobb','Cobb',9.2),('Tully','Tully',10.7),('Oscar','Oscar',12.2),('Siren','The woman in the water',13.9),('Cat','The cat',15.3),('Piano','The piano',17.0)]
ROWS=[('low','PS1',-3.5),('mid','Middle',0.0),('hi','Detailed',3.5)]
n=0
for tag,nm,x in COLS:
    for lv,rn,y in ROWS:
        if R.place(tag+' '+lv,(x,y,0)):
            n+=1;c=bpy.data.collections[tag+' '+lv];c.hide_viewport=False;c.hide_render=False
    R.label(nm,(x,-4.7,.02),.15)
for lv,rn,y in ROWS:R.label(rn,(-1.9,y,.02),.26)
for lv in('hi','mid','low'):
    R.place('Saloon '+lv,(6.0,13.0,0));R.place('Saloon two-storey '+lv,(-11.5,13.0,0))
for cn in('Saloon mid','Saloon two-storey mid'):
    c=bpy.data.collections[cn];c.hide_viewport=False;c.hide_render=False
R.label('The Swallow, one storey (middle)',(6.0,7.4,.02),.4);R.label('The Swallow, two storeys, set aside (middle)',(-11.5,7.4,.02),.4)
R.label('The judge, and his PS1 version',(.7,-1.2,.02),.15)
result={'placed':n}

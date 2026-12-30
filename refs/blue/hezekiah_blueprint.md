# Hezekiah Nettlebone: blueprint (written before the build, 30 Dec, held, not in the live game)

Source: concept take A, pass four ("a hat with boots"), picture refs/hez_takeA.png. His words: "use your new concept for him ... a new model using the
models that we have ... His beard goes through his mouth right now, but that shouldn't be the case in the new model. And he just needs more detail."
Built on the same kit as the other men of Mercy (man.py), so he hangs on the game's own bones. NO BEARD: the concept he picked has none (stubble only),
and with no beard nothing can go through the mouth. (Question logged: does he want a beard back?)

## Size (metres, z up, at game scale; body unit H = 0.720)
- Hip joint 0.619 above the ground. Shoulder joints 0.979 up, 0.173 either side of centre (13.65 in across).
- Head: centre 1.207 up; half sizes 0.139 wide, 0.166 tall, 0.143 deep (head scale 1.55, the biggest head in town for the smallest body).
- Top of skull 1.373. Top of hat crown 1.52 (about 5 ft with the hat on). Hat brim 0.68 across, 0.62 front to back, drooping 4 cm at the rim.
- Coat hem 0.50 up (down to the knee: knee joint is 0.324). Ankle 0.036. Shoe 0.16 long.
- Elbow 0.763 up, wrist 0.561 up (arms hang straight in the export; 17 degrees out on the sheet).

## Parts (target: about 85 on the sheet model, 5,500 to 6,500 triangles at the middle level; export drops hands and the bottle)
Kit parts (man.py), 34: head, 2 ears, neck, shirt, coat, collar, 2 shoulders, 2 upper sleeves, 2 forearm sleeves, 2 cuffs, 2 palms, 8 fingers, 2 thumbs,
seat, belt, 2 thighs, 2 shins, 2 boot shafts, 2 shoes, 2 heels, scarf roll, scarf, hat crown, hat brim, hat band. (No eyes: you never see them.)
His own parts, about 50:
- hat: 1 hole patch, 1 crow feather (2 strips: quill + vane), 3 straws in the band
- coat: 3 patches (left chest low, right hip, back), 12 stitches (4 per patch), 1 name tag, 2 crossed scratches, 3 buttons that do not match
- rope belt: rope ring, knot, 2 hanging ends
- straw: 4 at each cuff (8), ONE of them gold (right cuff), 3 out of the right coat pocket, 1 pocket flap
- legs: 2 turned-up trouser cuffs
- right boot: 1 split in the toe, 3 toes
- right hand: bottle (body, neck, cork, label), sheet only for now

## Colours
skin #b39a78 · stubble/hair #8a7a5a · coat mustard #96701c (patches #6c5114, stitches #2a1e12) · shirt/scarf dull red #421714 / #6e2a22 · trousers #2b3021 (turn-ups #be a0 46 -> #bea046)
boots #1c1410, dried mud to 35% · hat #261a16, band #3a2a1c, hole #46322a · feather #1e1e24 · straw #ceb45a, the gold straw #f0c83c (it glows a little)
buttons: brass #bea046 (16 mm), black #281e1a (12 mm), red #aa2822 (18 mm) · name tag #785a16 with scratches #1e140e · rope #96825a
bottle green glass #466446, label #d6ceb4, cork #8a6a44 · teeth #d2b86a, ONE GOLD TOOTH #e6be3c (his left lower)

## Materials
Wool coat (coarse weave .16), linen shirt, twill trousers, leather boots and belt, felt hat, straw, hemp rope, glass, paint on the face (512x256 at the
middle level): brim shadow from the brow up so the eyes never show, a big nose with a dark edge, a wide grin with separate teeth, stubble.

## Moving parts (all on the game's existing bones; nothing new to animate)
- head on the neck (turn, nod, tilt); the hat rides the head and can tilt
- mouth: the game's own talking mouth opens over the painted grin
- shoulders, elbows (straw at the cuffs goes with the forearms), hips, knees, feet (toes and turn-ups go with the feet)
- nothing else moves. The rope ends, feather and straw are rigid.

## What must be true when it's done
- No part crosses the mouth. - Eyes never visible. - Reads as "a hat with boots" from across the saloon. - Sits on his stool/chair like now (y .13, pose sit).

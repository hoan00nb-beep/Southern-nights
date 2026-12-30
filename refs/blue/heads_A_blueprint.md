# Ten head shapes (Set A) - blueprint

Noah, 30 Dec 06:11: "I want to kind of move away from these oval heads ... these oval heads need to be worked on for almost every character." 06:12: "Think about how in Rare every character is different ... make like 10 different head models that I can look at and pick from." 06:15: "everything on the model needs to be like a separate asset."

Built by `blend/heads.py` straight from the numbers in `blend/heads_spec.json` (also on his PC in models\). Nothing is copied from any other game; Rare is only the idea that every head has its own outline.

## What every head is made of (separate assets)

| piece | what it is | material | moves? |
|---|---|---|---|
| skull | closed shell, 26 rows x 40 columns; the mouth area is pulled in 16% so it hides under the jaw | painted face picture 512x256 (skin, eye pits, brow shadow, mouth line, hair, stubble) + teeth strip (#c9bc98) + mouth inside (#190b0b) | no |
| jaw | shell over the mouth, 2.5% proud of the skull, with an inner rim (lower teeth) | same face picture, teeth, mouth inside | yes: hinged at the ears, turns about the side-to-side axis, 0 shut to about 20 degrees open |
| nose | 8-point wedge: bridge, ridge, tip, underside, two wings | flat skin colour | no |
| nose bulb | small ball on the tip (only heads 3, 6, 8, 9) | flat skin colour | no |
| ear L, ear R | flattened balls | flat skin colour | no |
| neck | 3-ring tube, 10 sides | flat skin colour | no |

Eyes: none. Deep dark pits under the brow, as everywhere in Mercy.

## The ten, as measured off the built models (cm)

| # | name | idea | tall | wide at crown | brow | cheek | jaw | chin | front to back | skin | hair | triangles |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Brick | square block, flat top, heavy brow | 23.0 | 16.0 | 16.9 | 17.4 | 17.3 | 14.5 | 20.5 | #a9795c | crop #3b3027 | 2844 |
| 2 | Lightbulb | big round dome, tiny pinched jaw | 26.0 | 13.8 | 18.6 | 15.1 | 8.3 | 4.3 | 20.8 | #c9b8a2 | none | 2844 |
| 3 | Pear | narrow crown, heavy jowls | 24.0 | 8.1 | 12.4 | 15.5 | 19.6 | 13.0 | 20.4 | #b9946f | fringe #6d5b45 | 2924 |
| 4 | Horse | long and narrow, long jaw, big ears | 31.0 | 9.0 | 13.1 | 13.1 | 11.0 | 6.4 | 21.3 | #b3977c | fringe #8d877c | 2844 |
| 5 | Hatchet | thin as a blade, hawk nose, no chin | 25.0 | 6.2 | 10.2 | 10.6 | 7.8 | 3.6 | 24.8 | #bfa58a | crop #1d1a19 | 2844 |
| 6 | Pumpkin | wider than tall, jug ears | 20.0 | 14.2 | 21.5 | 22.9 | 19.4 | 9.7 | 21.9 | #c08f72 | none | 2924 |
| 7 | Coffin | narrow top, wide cheekbones, narrow chin | 27.0 | 10.7 | 16.0 | 17.9 | 12.5 | 8.4 | 19.8 | #b7a58f | peak #15130f | 2844 |
| 8 | Peanut | pinched at the temples | 25.0 | 11.1 | 12.1 | 14.0 | 15.0 | 8.0 | 20.9 | #c39a80 | crop #7a5a3a | 2924 |
| 9 | Anvil | flat wide top, thin middle, jutting jaw | 25.0 | 18.5 | 14.5 | 12.8 | 17.1 | 15.0 | 23.2 | #9d7d68 | none | 2924 |
| 10 | Skull | gaunt, deep sockets, hollow cheeks | 24.0 | 11.9 | 16.0 | 13.9 | 10.6 | 6.4 | 21.2 | #a39c8c | none | 2844 |

## Control numbers

The full control numbers for each head (width, front and back depth at each height, squareness, flatness, brow, sockets, cheekbones, nose, ears, neck) are in `heads_spec.json`; each part's measured box is in `refs/blue/heads_A_dims.json`.

## Reference pictures

`refs/heads/ten_head_shapes.jpg` (front, three-quarter, side, jaw open) and `refs/heads/ten_head_shapes_reference_views.jpg` (hero shot, exploded view, 360 turnaround) for all ten.

## Not decided

- Which heads go on which characters (Noah picks).
- Whether the puppet-style jaw seam stays.
- These are mid detail (about 2,850 triangles a head). The game version gets cut down after he picks.
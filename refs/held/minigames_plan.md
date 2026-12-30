# Mercy: new minigames (HELD, plans) — 30 Dec 2026

Everything here is HELD: built and tested off to the side, not put up until Noah has looked.
His words are quoted. Anything not quoted is my proposal and can be thrown out.

---

## 1. The bottle: what replaces Liar's Dice

"Also, I'm thinking of getting rid of the Liar's Dice game." … "Let's make both and see which ones we like."

Two candidates, built side by side. Both plug in at the same spot in the code (`slyStake` → where
`slyGame` is called now) and both hand back the same three results the dice do:
lose (he keeps the badge), win (the bottle), flawless win (the bottle AND the line where the Judge's
name slips out of him). The "errand for the doctor first" gate (patch207) sits in front of either one.

### 1A. The gator room (a PUZZLE)

His brief: "Sly leads you to another back room where … it's like a sewer with like three lanes, and at
the end of it is the potion, but there's like water and obstacles, and if you touch the water, like
the alligators get you. Or they like swim closer to you. But you do have to touch the water at some
point, so you have to kind of lead the alligators away and then walk around and then touch the water."
"That needs to be … a puzzle. And we need to think about how to make it interesting to solve."
"I feel like there's a classic puzzle that we could draw from. Like, do you know the one about like
the chicken, the fox, and the pig?"

**The room.** A brick vault behind Mr. Sly's den. Three lanes of black water run away from the door,
with two narrow brick walks between them and a couple of planks joining the walks at the near end.

- LEFT lane, "the deep lane": the three gators live here. The bottle stands on a shelf at its far end.
  The left walk is caved in halfway, so the only way to the shelf is to wade the last stretch.
- MIDDLE lane, "the race": fast water. Nothing can stay in it. It is what they have to cross.
- RIGHT lane, "the pen": where he feeds them.

**The three.** The old bull (huge, slow, one eye). The young bull (lean, never still). The little one
(small, pale).

**What you carry.** A lamp off the hook by the door, and his slop bucket on a rope.

**The rules** (he tells you the first two; the third you find out by watching):

1. They follow the bucket, one at a time. Rattle it at one and it swims along beside you.
2. With your lamp on them they hold still and watch the light. Their eyes shine back.
3. In the dark, some of them don't get along:
   - the two bulls alone together: they fight;
   - the young bull alone with the little one: he eats her;
   - the old bull and the little one: fine. All three together: fine. One alone: fine.
4. Don't put a foot in water that has one in it.

To win: empty the deep lane, wade to the shelf, take the bottle, wade back.

**Why it's a puzzle.** It is the fox, the chicken and the grain. The young bull is the chicken: he
can't be left with either of the others. The only way through is the move that feels wrong:
you have to bring him BACK.

    1. young bull over            5. little one over
    2. walk back alone            6. walk back alone
    3. old bull over              7. young bull over
    4. young bull BACK            8. walk back alone, and wade

(3 and 5 can swap.) Eight trips of about five steps each.

**How you learn rule 3 without being told.** When you carry the lamp away from a bad pair, their eyes
turn from you to each other, the water starts to boil, and you have about four seconds to bring the
light back before it turns into a fight. So the room teaches you by nearly going wrong.

**Getting it wrong.** A fight, or a foot in the wrong water, is a strike. Mr. Sly counts them from the
doorway. Three strikes and he keeps the badge. No strikes at all is the flawless win.

**The wade.** "You do have to touch the water at some point." The moment your boot goes in, the three
in the pen feel it. Every step you take, they slide one step closer through the dark. You reach the
shelf, turn round with the bottle, and they are already in the lane. You get out a yard ahead of them.
(Played for fright. It can't be failed unless you stand still.)

**Options to add if it plays too easy** (not built in v1):
- Granddaddy: something far too big under the grate in the race. Every crossing wakes him a little.
  A dozen crossings and he comes up. (Stops the player trying everything.)
- A second room in the same family for later in the game: gators that swim straight at any splash and
  get stuck behind the pillars, so you trap them and go round. (A "space" puzzle instead of an
  "order" puzzle.)

**New models needed (blueprint first, each):** the three gators (one build, three sizes and heads),
the bucket, the lamp, the vault itself.

**Stand-in lines for Mr. Sly (blue in the list when it goes in):**
- "Not at the table. I keep the good stuff where nobody gets ideas."
- "Bottle's on the shelf yonder. All you've got to do is walk over and pick it up."
- "They don't see worth a damn. They feel the water move."
- "Take the bucket. They'll follow the bucket. One at a time, mind. It's a small bucket."
- "And keep that lamp on them. Sweet as lambs with a light on them."
- "In the dark, well. Some of them don't get along."
- strike: "That's one. I'm fond of those animals."  /  "That's two."  /  "That's three. Badge."

### 1B. Mr. Sly's own game (REFLEXES)

"…something kind of like a Cuphead, Undertale style mini game … we have the Undertale cheat games
already. Maybe he has a game like that. Maybe Cuphead can inspire some different takes on what those
can be. But I definitely want to try and do more of those and make those better."
"I've always been good at Galaga."

Proposal: **Thirteen Pennies.** Played on the felt of his table, in the same little window the five
cheating games use.

- You are your badge, sliding along the near rail. It flicks pennies up the table by itself.
  You get thirteen lives' worth of nothing: three hits and you're out.
- His cards and dice come down the felt in rows that peel off and dive at you (the Galaga part).
- Three rounds, each with its own trick (the Cuphead part):
  1. THE DEAL: fans of cards sweep across with one gap in them.
  2. SNAKE EYES: dice tumble down, land, and burst into rings of pips.
  3. THE HOUSE: his two hands come down onto the table themselves and you have to hit the rings.
- In every wave one card is the gold one. Touch it on purpose and you've called his bluff:
  that's the only thing that really hurts him. Three calls and he folds.
- Never touched once = the flawless win.

---

## 2. The siren

### 2A. Her look (DECIDED)

"We need a real knockout. … everybody's like, oh, that was my crush when I played that when I was
younger. Like the siren, I think she needs to be beautiful. you know and then she can maybe like
turn her face into a more fishy demon like face. But I want her to be beautiful, busty."

- Base: Version B, Ultra's Rosie sculpt (the one model whose geometry may be used; credit goes on
  the Credits page).
- A grown woman, the one beauty in the game. Colour, hair, a fuller figure, kept covered.
- A second face: the fish. Wide jaw, needle teeth, dead eyes. Proposal: an anglerfish, because of
  the lantern (below).
- Both start as detailed Blender models and are then toned down for PS1.

### 2B. Her story and her game (HIS IDEAS, STILL OPEN)

"…she brings you down under the water. And then she kisses you, which she tells you will give you
about 3 minutes to breathe … And then you have to go into a scary tunnel. This is supposed to scare
the people who were scared of the unknown, scared of the deep, scared of what could be in the water.
… There's maybe things looking at you. There's maybe things swimming behind you and swimming past
you. … she has to be asking you to do this for a reason, because she could easily go into the cave
and get it herself."

"We have a lot of sympathetic characters in the game. Maybe she's not one of them, and you think she
is. … the [lantern] is another way she lures people in for the kill. And her husband is actually this
man she's been keeping alive, in a cave who asks you to help him."

Liked on the call: the lantern is her anglerfish light. You think you are helping a widow get her
husband's lantern back; you are handing her the bait.

His own open questions: why does she send you down, if she knows you'll find him? What does she need
legs for? What does "helping her" mean now (giving her the lantern counts as a good deed today)?

**What can be built before the story settles** (it is the same in every version of the story):
- the kiss, and air as a clock;
- swimming: slow, heavy, you go where you look;
- the tunnel: almost no light, silt in the water, shapes at the edge of the lamp, eyes that open
  when you look away, something behind you that is closer every time you turn round;
- a dry pocket at the end with a man in it.

---

## 3. Arcade spirit for the other games (PROPOSAL, not confirmed)

"…classic arcade games like Dig Dug or Pac Man or Galaga or any of those classic Centipede…"
"I've always been good at Galaga." / "Pac Man, and Dig Dug."

- Galaga → Mr. Sly's table (1B above).
- Pac-Man → the cellar under the undertaker's: it is already shelves in rows with something hunting
  you. Jars to collect, and one thing that turns the hunt around for a few seconds.
- Dig Dug → the graveyard, underground: dig your own tunnels, drop headstones on what follows you.

Our own games in that spirit. Nothing copied: no characters, mazes, sprites or sounds from them.

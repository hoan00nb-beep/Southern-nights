# Mercy (was Southern Nights)

A first-person PS1-style horror western by Noah Brooks. It plays in a browser, on a phone or a laptop.
This repository holds the game and everything needed to keep building it: the build scripts, the tests,
the model scripts and the blueprints.

First uploaded 30 Dec 2026 from the build chat. Live version now: **1.25** (every version is in `VERSIONS.md`).

This repository is public. Every upload is checked first: see `AI_RULES.md` and `tools/scan.py`.
Other people's work in here is credited in `CREDITS.md`.

## Read these first

1. **The board**: the doc `BOARD` in the claude.ai Project "Mercy PS1". Noah's standing rules, what is decided,
   who is working on what, and what is waiting on him. Every chat reads it first and updates it.
2. The work log (Noah's words, quoted and timed) is kept out of this repository. The build chat has it.
3. `refs/held/minigames_plan.md`, `refs/held/town_rebuild_plan.md`, `refs/blue/*.md`: plans and blueprints.

## What is where

| Folder | What |
|---|---|
| `game/` | `v125.html` is the live game (1.25). `held20.html` is the held build (big things, tested, not live). `v124.html` is the version before. `v117.html` is the older base the archived build scripts start from. `audio/` is the sound. |
| `test/` | Every change to the game is a small Python script here, `patchNNN.py`, that edits the game file in place. `buildL15.sh` builds the live game (1.24 plus the three patches that make 1.25), `buildH20.sh` the held one (1.25 plus the 15 patches still held). Also the film helper `h.py` and the test scripts. `old/` is the archive: the 192 patches already inside 1.24 and the 94 older build scripts. `old/buildL13.sh` and `old/buildH18.sh` still rebuild both games from `v117.html`, and come out identical. |
| `tests/` | `routine.sh` is the whole routine in one command. The full test run on its own: `run_all.sh` (live) and `run_held.sh` (held). `lines.txt` names the build script for each. `traces.json` is the recorded play that gets replayed. |
| `bp/` | `b.sh` runs a build and checks that the code parses. |
| `bm/` | Models packed for the game, one JSON each, made by the Blender scripts. |
| `blend/` | Blender scripts: the kit, the cast, the heads, the gator. `local.py` runs one without a desktop. |
| `blendfile/` | `judge.blend`: every model built so far, and the kit as text blocks. This is the public copy: Ultra's original "Rosie (Mermaid)" is taken out (our reduced siren stays, credited) and PC folder names are cleared. |
| `refs/` | Blueprints (`blue/`), sheets of held work (`held/`), the thirty head options (`heads/`), and the reference-model credits (`CREDITS.txt`). |
| `tools/` | `scan.py`: the safety check that runs before every upload. |
| `up/logo/mercy/` | The title art the rename patch needs. |
| `extra/` | Layout sketches and room drawings. |

## Setting up in a fresh workspace

The scripts expect everything under `/home/claude`. From the clone:

    bash setup.sh

That links the folders into `/home/claude` and puts the live game at `/home/claude/game/index.html`.
It needs Python 3 with Playwright and Pillow, Node, and Google Chrome at `/usr/bin/google-chrome`.
For models: `pip install bpy`.
PC paths in the Blender scripts read `C:\Users\YOU\...`. Put the real Windows user name back before running them on Noah's PC.

## Building and testing

The whole routine, in one command (after every change, and before every upload):

    cd /home/claude/tests && nohup bash routine.sh > /tmp/routine.log 2>&1 &     # about half an hour; the answer is /tmp/routine/report.txt

It builds the live game from its patch scripts, runs the full tests on that very file, does the same for the held build,
runs the safety check, and puts the live game back. The report names each game it tested (version, build script,
fingerprint) and ends with ALL PASS or SOMETHING FAILED. It uploads nothing. When a new build script is made, put its
name in `tests/lines.txt`.

One piece at a time:

    cd /home/claude/bp && B=buildL15.sh bash b.sh      # live game -> /home/claude/game/index.html ("scripts ok 1" means it parses)
    cd /home/claude/tests && nohup bash run_all.sh > /tmp/suite_run.log 2>&1 &     # about twelve minutes, nine PASS lines

- The test runs test whatever is at `game/index.html`. `run_all.sh` is for the live game, `run_held.sh` for the held
  build. The first line of the result says which file it was. Build the right one first, or use `routine.sh`.
- The nine checks: the code parses, every place loads, every skip point, every ending, the saved stretches of story,
  a fresh game played to the good ending (once by a player who listens for the little man's name first, once by one who
  loses his name and wins it back), nobody sinks into furniture, the game stays sealed (`test/seal.py`: Noah's
  rule 6, the running game may ask for nothing outside its own file and audio), and the phone and iPad check
  (`test/phone.py`: real finger taps and drags at four screen sizes, with a picture sheet at `/tmp/suite/phone_sheet.jpg`).
- The phone and iPad check is Chrome set to a phone-sized touch screen. It is not a real iPhone's Safari.
- A build overwrites `game/index.html`. Never build while a test run is going.
- Start the test run with that bare line. The run waits on any process whose command line contains `rt.py`,
  so a shell line that mentions it will stall it.
- Only two CPU cores: don't render in Blender while tests run.
- New work goes in a new `patchNNN.py`, added to the end of a new build script (`buildL16.sh` next, starting from `v125.html`, and its name in `tests/lines.txt`). A new live patch also goes into the next held build script, before the held patches. Little changes go on the live line.
  Big things (a new model, a new layout, a new minigame) go on the held line until Noah has looked.

Every live version, and how to bring one back, is in `VERSIONS.md`.

## Safety check before every upload

    python3 tools/scan.py .

It lists keys, passwords, emails, phone numbers, PC folder names, web addresses and install lines in every tracked file,
and in every new file that is not ignored. It takes about four minutes. `tests/routine.sh` runs it too.
Fix or leave out what it flags, and tell Noah what it found, before anything is pushed. The rules are in `AI_RULES.md`.
The Blender file is compressed, so it is opened and checked on its own.

## Not in this repository

- Other people's models that Noah sent as reference. They are measured from only and never go in the game.
  The one exception is the siren, Version B, adapted from "Rosie (Mermaid)" by Ultra (CC BY). Our reduced version is here,
  credited in `CREDITS.md`. Ultra's original is not. If she goes live the game's Credits page must say so too.
- The work log, and anything the safety check flags.
- Films, sound sources, mock-ups and older versions of the game. The build chat's workspace has them.
- The dialogue list. It is a live doc Noah edits: (private link, on the board)

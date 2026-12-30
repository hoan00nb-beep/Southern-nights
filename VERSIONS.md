# Mercy: every live version, and how to bring one back

Each line below was rebuilt on 30 Dec 2026 from the scripts in this repository, and the version on its title screen was read.
To bring one back, run its command from a set-up workspace (see README). The game lands at `game/index.html`.
The fingerprint is the first 12 letters of the file's sha256. `python3 tests/which.py` prints it for whatever is at `game/index.html`.

| Version | What it was | Bring it back with | Fingerprint |
|---|---|---|---|
| 1.25 (live) | Two rooms came off the held line: the cabin (a chimney and hearth, the cot in a nook, boards over the window) and the barber's back room, through the east wall of his shop. | `cd /home/claude/test && bash buildL15.sh` (comes out identical to `game/v125.html`) | de3bb304cdae |
| 1.24 | The cabin quest: you wait for him, the woods and the swamp, the shut tin. | `game/v124.html`, as it is. `cd /home/claude/test && bash old/buildL13.sh` rebuilds the same file from 1.17. The repository as it stood at 1.24 is commit `6aae700`. | 1938b51897e2 |
| 1.23 | The doubled, flickering eyes fixed. Oscar LeBeaux, and "You can call me Oscar LaRoux." | `cd /home/claude/test && bash old/buildL12.sh` | c0177e2b6cc1 |
| 1.22 | Mr. Sly only goes quiet after the doctor question. | `cd /home/claude/test && bash old/buildL11.sh` | c5952a62899d |
| 1.21 | The last build before 1.22. The version label on the title screen starts here. | `cd /home/claude/test && bash old/buildL10.sh` | 7e445e572cc2 |
| 1.17 | The base the archived builds start from. | `game/v117.html`, as it is | see `sha256sum game/v117.html` |

- 1.25 and 1.24 are checked against the saved files `game/v125.html` and `game/v124.html`: identical. 1.23, 1.22 and 1.21 are rebuilds. The files that
  were actually put up for those versions are not in this repository (the first build chat has them), so the rebuilds
  could not be compared with them.
- Versions before 1.17 cannot be rebuilt from here. Their base files (`v46.html` to `v56.html`) are not in this repository.
- The held build is not a live version. `bash buildH20.sh` builds it (identical to `game/held20.html`, fingerprint ddd5a469d223). It is the old held build with the 1.25 label; nothing else in it changed.

## When a new version goes live

1. Run the whole routine (`tests/routine.sh`). Everything passes.
2. Save the built game as `game/vNNN.html`, add a line to this table, and start the next build script from that file.
3. After the safety check and Noah's word, upload, and write the commit's short id into this table. (The build chat's workspace is not allowed to push GitHub tags. It was tried on 30 Dec and refused. Noah can add a tag or a release in GitHub himself if he wants one.)

# Premium 3D look (style spec)

> **Locked:** `winning-formula.md` wins over this file (50-60 s, one flowing voice paragraph laid as one continuous track, a new shot every 1-2 s, intense sound). Where they disagree, follow the winning formula.

Reference frames are in `references/style-board/` (all rendered with this skill). Use them for lighting, colour, camera and UI. Every new series still needs its own characters, scenes and names.

## Why it looks premium
1. **Real depth.** Every shot is a 3D space with a vanishing point: a long platform, a corridor, a train interior. Never a flat painted background.
2. **One light motivates the shot.** A tube light, a headlight, a screen, a streetlamp. Everything else falls off into darkness.
3. **Wet, glossy floors** that reflect lights and the character.
4. **Haze/fog** so far objects fade into the dark, and **bloom** on every emissive thing.
5. **Props with readable text** that carry the story: a rules sign, an LED clock, a "NEXT TRAIN" board, a payphone, a missing-persons wall, a glowing EXIT sign. Each prop is a clue or a rule.
6. **Colour grade changes with the mood** (below).
7. **Camera:** low angles, long dolly-ins down a corridor, extreme close-ups with shallow depth of field, slow push-ins. A new shot every 1.5-3 s. The camera never stands still.
8. **Film finish:** vignette, light grain, slightly cool shadows.

## Colour grades (one per story beat)
| Mood | Grade | Use for |
|---|---|---|
| Normal / setup | Neutral cool grey and white, soft fog, one green or blue accent stripe | Opening setup |
| Dread | Near black, a single practical light, cold blue | Lights out, waiting |
| Danger / inside the trap | Full monochrome orange-red, strong rim light | The branch where something is wrong |
| Unknown place | Desaturated green | A new, wrong location |
| Safe / relief | Bright cool white and blue | False relief before a twist |

## Props that sell the world
Dot-matrix LED clock and arrival board (orange or red glowing dots), rules paper with a torn edge, tiled walls with a coloured stripe, a posters wall, a red payphone, a green EXIT sign, a dark stairwell, painted yellow platform-edge strip, a glowing screen. Make each prop readable at phone size (big, high contrast).

## Characters
- Keep them simple and original, so they look good with simple 3D shapes: a round head, a capsule body, glossy or clay material, big readable eyes and brows.
- The villain is a silhouette: a black glossy head with only glowing eyes and a wide grin, or a shadow with glowing eyes.
- Give every series its own hero: one signature rim-light colour and one accessory (FLOOR ZERO: glossy figure, green rim light, small dark backpack). The threat stays a dark silhouette with pale glowing eyes. No gore.

## Build with three.js (verified to render in headless Chromium)
- `templates/episode3d.html` is a working scene: tiled walls, wet reflective floor (Reflector), fog, flickering tube lights, LED sign, benches, a simple hero, bloom, vignette and grain.
- Install in the project root: `npm install three@0.160.0`.
- Render: `python3 scripts/render3d.py series-3d/ep01 --w 720 --fps 30`.
- Quick test: add `--max-frames 30`.
- Speed measured: about 0.5-0.9 s per frame at 720x1280 with software rendering. A 55 s episode at 30 fps is about 1,650 frames, so plan about 15-25 minutes for a render, more with heavy scenes. Use `--fps 24` to cut it by 20%. Use 720x1280 (phones show it fine).
- Never build the whole episode first. For each new scene, render ONE frame, look at it, fix it, then move on. Keep the scene light (few lights, few meshes, a half-resolution reflector).
- Every scene function takes `t` and draws only from `t` (no random without a seed), so any frame can be re-rendered.

## Example scenes (FLOOR ZERO, see `examples/floor-zero-part1` in the repo)
Hotel-style lobby with a checkerboard wet floor and an elevator bank; brushed-metal elevator cabin with a button panel (no 7, a new glowing 0), a floor counter and a rules note with a torn edge; a school hallway on floor 0 with lockers, tube lights that die row by row and a green EXIT sign. Props: phone at 4%, chained stair door, LED wall clock stuck at 2:47, a backpack tag "FLOOR -1".

## UI layer (drawn on top, in 2D)
Branch pill, option pills, vote panel and countdown, captions. See `references/branching-structure.md`. Safe zones are unchanged.

## Checklist before STOP 3
- [ ] Every shot has a vanishing point and one motivating light.
- [ ] Mean brightness is not pure black: details stay visible in the shadows.
- [ ] Every shot moves.
- [ ] Props are readable at phone size.
- [ ] Colour grade matches the mood of the beat.
- [ ] check_frames passes.

# Premium 3D look (style spec)

> **Locked:** `winning-formula.md` wins over this file (50-60 s, one flowing voice paragraph laid as one continuous track, a new shot every 1-2 s, intense sound). Where they disagree, follow the winning formula.

The look is described in words below. `references/style-board/` holds two test frames made with this skill (`_my_scenes_tested.jpg`, `_scaffold_test_frame.png`). You can add your own reference frames there; use them for lighting, colour, camera and UI only, and never copy any character, scene layout, name or text from someone else's work.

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
- SEALED: keep our hero distinct from any other series. Use a matte clay figure with a cyan rim light and a small black cap. The infected stay dark silhouettes with pale glowing eyes. No cat. No gore.

## Build with three.js (verified to render in headless Chromium)
- `templates/episode3d.html` is a working scene: tiled walls, wet reflective floor (Reflector), fog, flickering tube lights, LED sign, benches, a simple hero, bloom, vignette and grain.
- Install in the project root: `npm install three@0.160.0`.
- Render: `python3 scripts/render3d.py series-zombie/ep01 --w 720 --fps 30`.
- Quick test: add `--max-frames 30`.
- Speed measured in the test: about 0.9 s per frame at 720x1280 with software rendering. A 100 s episode at 30 fps is about 3,000 frames, so plan about 45 minutes or more for a render, and more with heavy scenes. Use `--fps 24` to cut it by 20%. Use 720x1280 (phones show it fine).
- Never build the whole episode first. For each new scene, render ONE frame, look at it, fix it, then move on. Keep the scene light (few lights, few meshes, a half-resolution reflector).
- Every scene function takes `t` and draws only from `t` (no random without a seed), so any frame can be re-rendered.

## SEALED scenes to build (original designs)
Apartment hallway with a door, chain and a red strip of light under it; living room with a window onto a burning city skyline (emissive windows, orange glow); kitchen with a fridge and a single bulb; building exterior at night with lit windows and a fire escape; street from above with streetlights that all go out at once; stairwell; rooftop with a city view. Props: phone with the red alert, rules written on paper, LED clock showing the story time, peephole fisheye view.

## UI layer (drawn on top, in 2D)
Branch pill, option pills, vote panel and countdown, captions. See `references/branching-structure.md`. Safe zones are unchanged.

## Checklist before STOP 3
- [ ] Every shot has a vanishing point and one motivating light.
- [ ] Mean brightness is not pure black: details stay visible in the shadows.
- [ ] Every shot moves.
- [ ] Props are readable at phone size.
- [ ] Colour grade matches the mood of the beat.
- [ ] check_frames passes.

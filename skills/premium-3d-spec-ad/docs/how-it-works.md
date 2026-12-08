# How Spec Ad Director works

The skill's full instructions are in [`skills/premium-3d-spec-ad/SKILL.md`](../skills/premium-3d-spec-ad/SKILL.md). This page explains the ideas behind them.

## The DNA every film shares

It is distilled from four reference spec ads (streaming, language learning, maps and notes), without copying any of their scenes:

- **One camera, zero cuts.** Scenes connect through camera moves, morphs, rack focus, or by passing through an object.
- **A thread.** One element native to the product travels through every scene and changes job: a route, a light filament, a circle.
- **A twist.** The elements built during the film turn out, from the final camera position, to form the logo or an iconic product shape. The ending is revealed, not added.
- **UI as physical objects.** Buttons with weight, cards with thickness, real strings at readable sizes. No screen recordings.
- **Voice first.** The voice-over is recorded or generated first and never stretched. Picture, type, music and sound all read one `timing.json`.
- **Something moves every 0.5 s,** with three energies alternating: explosive, fluid, contemplative.

## Retention features

These are optional. The example used all of them:

- **Frame 0 is the brand,** and it moves within 0.3 s.
- **A visible counter** counts down with each feature and lands on 0 on the key line.
- **Re-hooks at about 10 s and 20 s:** a big camera move or a surprise landing.
- **A loop ending:** the last frame flows into the first.

## Engines

| Look | Engine | Notes |
|---|---|---|
| Lit 3D (glass, metal, paper, cities) | three.js + EffectComposer | ACES/AgX, selective bloom, DOF, sub-frame motion blur |
| Flat motion design (Buck-style) | Canvas 2D | Elastic morphs, squash and stretch, parallax, grain |
| Hero product shots | Blender/Cycles via Python | Optional |

Every engine follows the same contract: `window.drawFrame(t, seed)` is a pure function of time. There's no `requestAnimationFrame`, no clock and no unseeded randomness, so any frame can be re-rendered on its own and comes out identical. That's what makes the QA-and-patch loop possible.

## QA loop

1. Render a preview, then run `qa_scan.py`. It checks for freezes, measures the longest stretch with no local motion, detects flashes and checks the loop seam.
2. Look at the contact sheet and every transition frame by frame.
3. Check legibility at 640 px wide.
4. Check the encoded MP4 itself: color tags, loudness, A/V offset.
5. Fix, re-render only the affected frames, and scan again.
6. Score each scene 1–10. Anything under 9 on an important criterion gets revised, or listed honestly in the QA report.

## Brand safety

- Official logo only: move, scale, mask, fade, blur.
- Real strings and colors, each with a source. Anything unverifiable is flagged.
- Fictional people and content.
- A disclaimer on the end card, and data credits.
- If the logo can't be obtained, the skill asks for it. It never redraws one.

# Moves

A typed prompt, and the thing on the desk does it: "stretch the plant", "squish the mug", "make the laptop jump", "take it apart".
The code is `kit/moves.js` (four curves, each a pure function of `t` and a start time). The starter film shows them:

```bash
node render.mjs --video --n=4 --move=all --out=out/moves.mp4     # all four, one after another
node render.mjs --stills=2.2,2.6,3.2 --move=stretch              # one move: stretch | squish | jump | apart
```

In the browser: `index.html?play=1&move=all`. `poseMoves(t)` in `kit/film.js` is the whole demo: read it before you write your own.

## The four moves

| Move | What happens | Numbers that read well | Its weight |
|---|---|---|---|
| **stretch** | a small dip, it shoots up, eases back a little and STAYS tall | up in 0.35 s, eases back 1/8, 1.5x to 2.5x the height, 12–15 % thinner | rubber: fast out, a shiver after. The base never moves |
| **squish** | pressed flat, HELD, springs back with one overshoot | down to 60 % in 0.18 s, held 0.2 s, wider by `1 / sqrt(height)` | pressed INTO the surface. One ripple in what it holds (coffee) |
| **jump** | a crouch, real gravity up and down, a hard landing, one rock | 12–15 cm, about a third of a second in the air, crouch 0.1 s before | heavy: it comes down hard, dust puffs, the camera bumps 2–3 mm |
| **apart** | layers lift off one after another, float, drop and LOCK | out in 0.4 s, held 0.5–0.8 s, back in 0.2 s; lags 0, 0.05, 0.10 s | a machine: no bounce on the way back, one knock when it locks |

**Give each move its own weight.** This is the rule that matters most. If every prop gets the same springy bounce, the film looks
like a template. Four moves, four different endings: it stays tall, it springs back, it lands, it locks.

## Putting a curve on an object

A curve returns one number. You put it on a scale or a height:

```js
import { stretchK, squishK, jump, apartK, lockShake } from './moves.js';

const k = stretchK(t, 1.0);                         // stretch: thinner as it gets longer
crown.scale.set(1 - 0.14 * k, 1 + 1.5 * k, 1 - 0.14 * k);

const sy = 1 - 0.4 * squishK(t, 2.2), sx = 1 / Math.sqrt(sy);    // squish: keep the volume
mug.scale.set(sx, sy, sx);

const J = jump(t, 3.3, { h: 0.12 });                // jump: gravity, not an easing curve
pc.position.y = J.y; pc.scale.y = (1 - 0.10 * J.crouch) * (1 - 0.08 * J.hit); pc.rotation.x = -0.05 * J.air;

shell.position.y = rest + 0.20 * apartK(t, 4.3, 5.4, 0);        // apart: (t, start, lock, lag)
keys.position.y = 0.07 * apartK(t, 4.3, 5.4, 0.10);
```

- **The origin decides everything.** A scale grows from the object's origin. For a stretch or a squish the origin must be at the
  base, on the surface it stands on. If the part that moves is not the whole object (the leaves, not the pot), put that part in
  its own group with the origin at the joint and scale the group. The starter's plant has a `crown` group at the rim of the pot.
- **Keep the volume.** Longer means thinner, shorter means wider. A squish that only gets shorter looks like a bad resize.
- **Hold the squish.** Pressed for 0.2 s before it lets go. Without the hold it reads as a twitch.
- **A jump is physics.** Height and time come from gravity (`jump()` does it). An eased up-and-down looks like a lift.
  Tilt it a few degrees in the air, squash it once on the landing, and let one loose part rock (a lid, a screen, the keys).
- **Apart = layers with lags.** Pick 3 or 4 layers you can name (base, shell, keys, carriage). The base stays. Each layer has its
  own lift and leaves a little later than the one above. Hold it long enough to read, then bring everything back fast and shake
  the whole thing a few millimetres with `lockShake`.
- **Nothing is simulated.** Every pose comes from `t` alone, so any frame renders alone and a new voice take only moves the
  start times.

## The beat: prompt, move, hold

1. The prompt is typed and said at the same time (typing may lead the voice by a few frames, never lag it by much).
2. The move fires right after the last key and the last word. The viewer must have read the prompt before the thing obeys.
3. HOLD the result. Stretch and squish need about 0.75 s to settle, a jump with its rock about 1 s, apart about 1.4 s.
4. Then the next prompt.

So the voice needs room after each prompt: 1.2–1.8 s of silence. Put it IN the take (ElevenLabs: `[long pause]` between the
prompts). Never cut silence into a take; the picture follows the uncut voice. A carriage return, a cursor jump or a line break
sits in that gap as the lead-in to the next prompt.

## Camera

- One shallow arc across the set that eases nearly to a stop on each result. It arrives BEFORE the move fires.
- Leave air where the move goes: above the plant, above the laptop, above the machine. Render the tallest pose as a still and
  check that it fits the frame before you render the film.
- Keep the prompt readable in the same shot as the thing it moves.
- End close on the last prompt (the ask), big enough to read on a phone.

## Sound

One clear sound per move, each of a different kind, on the frame of the hit:

- stretch: rubber pulled taut, its loudest point at the top, then a short twang as it eases back;
- squish: a squeak going down, a low knock when it is flat, a small pop when it springs back;
- jump: a short boing at take-off, air, then a HEAVY thud on the landing frame (`jump().land`);
- apart: metal opening as the layers arrive; a hard clack on the lock frame.

Keep a loud hit clear of the next word: a clack that lands on the first consonant of the next line hides it. Lock at least
0.2 s before the voice comes back, then check the finished mix by transcribing it (Whisper): every word must still be heard.
On a phone speaker each move's sound should sit well above the music in the 400 Hz – 6 kHz band (see `references/sound.md`).

## Mistakes already made

- The same bounce on everything. See the rule above.
- The object lifted off instead of growing: its origin was in the middle, not at the base.
- A squish nobody saw: no hold.
- All the layers left together: it read as "the model broke", not "taken apart".
- The move fired while the prompt was still being said: the viewer did not know why it happened.
- The stretched plant and the lifted carriage left the frame: the camera was framed on the rest pose.
- The voice gaps were too short, so each move was cut off by the next line. New take with longer pauses, same words.

## More moves from the same four curves

- inflate = a squish with a negative amount (taller and thinner is a stretch; rounder in every direction is `1 + a * k` on all three);
- bounce in place = `jump()` two or three times with a lower `h` each time;
- pop in = a stretch from scale 0 (the kit's hook does this with `backOut`);
- spin = `backOut` on `rotation.y` for one turn, then `lockShake` when it stops;
- fold, open, unroll = `apartK` on a rotation instead of a height (a lid, a flap, a banner).

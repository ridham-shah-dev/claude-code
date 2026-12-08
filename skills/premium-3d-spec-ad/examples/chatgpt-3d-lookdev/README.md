# Example: ChatGPT, 3D look development (v1)

> Spec ad: unofficial concept work, not affiliated with or endorsed by OpenAI.

This is the first look the skill developed for the same brief, before the user switched to the flat "One Circle" style. It shows what the **3D engine** produces: three.js rendered frame by frame, with ACES tone mapping, a key and rim light, bloom on the blue only, depth of field and 12-sample motion blur.

| Opening (1.2 s) | Lock-up (28.6 s) |
|---|---|
| ![](opening_final.jpg) | ![](lockup_final.jpg) |

- 540p lit preview with voice: [`preview_540p.mp4`](preview_540p.mp4)
- Contact sheet: [`contact_sheet.jpg`](contact_sheet.jpg)
- Scene source: [`look.html`](look.html). It needs three.js r160 served at `/node_modules/three/`, plus the project's `timing.json`, fonts and logo file.

What's in it:
- A glossy composer bar.
- A mechanical two-drum tab counter.
- About 390 instanced papers in a wind vortex that snap into order on the send shockwave.
- Feature stations on raised hex platforms.
- Six glowing loops that become the logo's construction grid, top-down.

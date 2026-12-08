# Contributing

Thanks for helping. Useful contributions:

- **Example runs.** Add `examples/<brand>-<idea>/` with:
  - a README (prompt, idea, what each step produced)
  - a preview under 10 MB
  - 1–3 GIFs under 4 MB each
  - a contact sheet
  - `QA_REPORT.md` and `SOURCES.md`
  Do not commit official logo files or other third-party assets; reference where to get them instead.
- **QA checks.** New detectors in `skills/premium-3d-spec-ad/scripts/qa_scan.py` (for example caption safe areas, or a contrast check at 640 px).
- **Engine recipes.** Blender/Cycles hero shots, 9:16 recomposition, layered ProRes 4444 + `.otio` export.
- **Skill text.** Edits to `SKILL.md` should keep the hard rules (official logo only, real strings, fictional content, disclaimer) intact.

Before opening a PR:

1. Run every script you touched on a real project and paste its summary output into the PR.
2. Keep media small, since GitHub rejects files over 100 MB. Use `ffmpeg -crf 24` previews and 15 fps, 560 px GIFs.
3. Spec ads only: nothing that could pass as an official advertisement.

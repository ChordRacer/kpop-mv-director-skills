# Contributing

Thanks for helping make AI music videos look like they were shot on a real set.

## Ways to contribute

1. **Add a preset** (easiest, most wanted)
2. **Report a test run**: engine, date, block, what worked, what broke (open an issue with the "Test report" label)
3. **Improve the builder rules** in `skills/03-prompt-builder/SKILL.md`
4. **Improve the validator** in `tools/validate.py`

## Adding a preset

1. Copy `presets/_template.json` to `presets/<your-preset-id>.json` (lowercase, hyphens).
2. Fill every field. Rules that reviewers will check:
   - `look_lock` holds optics, texture and grade **only**. No location (that goes in `default_set`).
   - `look_lock` starts with the generation aspect ratio, e.g. `16:9 ...`
   - Every `practical_sfx` entry describes a real practical effect and where it comes from, without naming the machine or tool (engines draw named devices into the shot). Set pieces meant to be seen, like fire braziers, are fine.
   - `insert_ideas` lists 4-8 concept inserts in physical terms: symbolic props, small situations, wardrobe or set details.
   - `generation_rhythm` counts inserts too; most concepts cut hard on the beat (about 7-12 shots per 24 s).
   - `live_action_matching.set_and_props` describes a real, specific location or set build, with wear.
   - `literalize` maps the abstract words your concept invites to physical phrases.
   - `avoid_in_prompt` lists the words that pull your concept toward CG.
   - No hex codes, frame-rate numbers, or words like `hyperrealistic`, `8K`, `masterpiece`, `still` in prompt-facing text.
   - No film burn, light leaks, film-frame borders or letterbox bars; describe the film look as grain, color, contrast, softness or glow.
   - Fill in `image_generation`: the recommended image model and the exact single-pass `example_prompt` behind your example image.
3. Run `python tools/validate.py --presets` until it reports 0 errors.
4. If you can, add a generated example clip or frame (your own original characters only) and the prompt you used.
5. Open a pull request titled `preset: <your-preset-id>`.

## Pull request checklist

- [ ] `python tools/validate.py --presets` passes
- [ ] `python tools/validate.py templates/song-input.yaml` passes
- [ ] No copyrighted audio, MV footage, or real-person likeness without consent in the PR
- [ ] CHANGELOG.md updated under "Unreleased"

## Code of conduct

Be kind, be specific, credit others' work. Harassment or deepfakes of real people are not welcome here.

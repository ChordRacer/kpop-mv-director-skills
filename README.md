# kpop-mv-director-skills

**Turn a song sheet into blockbuster K-pop music video prompts that cut together with real live-action footage.**

A director-of-photography brain for AI video. You describe the song, the members, the concept and your references in one YAML file; the skill compiles shot-by-shot prompts for **Seedance 2.5** (one multi-shot prompt per song section) or short self-contained clips for **Veo, Kling and Higgsfield**.

Created by **AK** ([@allkillmusic](https://www.instagram.com/allkillmusic)) · Maintained by **WAWA Culture&Contents**

[한국어 README](README.ko.md) · Version **0.2** · [Changelog](CHANGELOG.md)

| metallic-cyber | oriental-modern |
|---|---|
| ![metallic-cyber](examples/demo-clips/metallic-cyber-demo.gif) | ![oriental-modern](examples/demo-clips/oriental-modern-demo.gif) |
| **dreamcore-surreal** | **y2k-analog** |
| ![dreamcore-surreal](examples/demo-clips/dreamcore-surreal-demo.gif) | ![y2k-analog](examples/demo-clips/y2k-analog-demo.gif) |

<sub>4-second Seedance 2.5 demo clips, one per preset, each starting from the preset's look-test still (original characters). Stills and prompts: [examples/look-tests](examples/look-tests/README.md) · Clip prompts and lessons: [examples/demo-clips](examples/demo-clips/README.md).</sub>

| More work by AK: Chrome Shot | More work by AK: Girl Crush |
|---|---|
| ![Chrome Shot](assets/more-work/chrome-shot.gif) | ![Girl Crush](assets/more-work/girl-crush.gif) |

<sub>Other AI music video work by AK, made outside this project's prompts. Full versions on Instagram: [@allkillmusic](https://www.instagram.com/allkillmusic).</sub>

---

## Why this exists

Most AI video prompts look AI-generated: plastic skin, game-cinematic lighting, sets that no crew could build. This project encodes how real K-pop MVs are shot (rigs, lenses, practical effects, performance coverage) and the specific failure modes of current video models, so your clips survive next to camera-original footage.

- **Reference binding that the engine actually understands.** You name references (`@member_1`, `@set_flooded_hangar`); the builder turns them into Seedance's upload-order numbering (`Image 1`, `Video 2`, `Audio 1`) with explicit binding sentences.
- **Song-time to block-time conversion.** Lyric timestamps are written in song time; prompts get contiguous block-relative shots, snapped to the bar grid from your BPM.
- **Anti-CG language rules.** Per-preset `literalize` maps turn abstract words ("chrome", "ethereal", "cyber") into things a crew can build and light. Effects are written as real practical effects without naming the machine, which engines would draw into the shot. Banned words never reach the prompt.
- **Cut like a real K-pop MV.** Hard cuts on the beat, inserts between performance shots (symbolic props, small situations, other members' close-ups), no one-takes unless you ask for one.
- **K-pop performance logic.** Killing parts, lip-sync only where you tag it and only in close-ups (wide shots never lip-sync), formations, rap verses, solo artists with backup dancers, bands, large groups with focus members.
- **A validator.** `tools/validate.py` catches broken references, per-request limit overruns, timing gaps and unknown tags before you spend credits.

## Quick start

Requires Python 3.10 or newer for the validator.

```bash
git clone https://github.com/ChordRacer/kpop-mv-director-skills.git
cd kpop-mv-director-skills
pip install -r requirements.txt

# 1. Copy and edit the template
cp templates/song-input.yaml my-song.yaml

# 2. Validate
python tools/validate.py my-song.yaml
```

**3. Build prompts with Claude.** Use `skills/03-prompt-builder/SKILL.md` in one of these ways:
- **As a Claude skill:** add the `skills/03-prompt-builder` folder as a skill in your Claude app or Claude Code, then ask: *"Build Seedance prompts for BLK_03 from my-song.yaml."*
- **Without installing:** attach `SKILL.md`, your YAML and the matching preset JSON to a chat and ask the same.

Run step 2 before step 3: a chat with attached files cannot run the validator, so it can only check your YAML by hand.

See [`examples/BLK_03-seedance-2.5.md`](examples/BLK_03-seedance-2.5.md) for a complete worked block, built in a fresh chat and tested on Seedance 2.5.

## What the skill decides, what you decide

**The skill always handles** the engine-safety and anti-CG rules: reference binding, song-time to block-time conversion, no named rigs or tools, readable face lighting, the exact member count, slow motion never over vocals, and lip-sync only in close-ups.

**You decide, in the YAML:**

| What | Where |
|---|---|
| Members, group size, looks, where accessories sit | `track_info.member_count`, character `notes` |
| Who lip-syncs, and when | Lyric tags `[LIP-SYNC]` / `[RAP]` and the singer in parentheses |
| Inserts | `inserts` per block (the preset's `insert_ideas` fill the rest) |
| Number of cuts and shortest shot | `generation_rhythm` per block, or in `look_overrides` for the whole song |
| Exact cut lengths or order, one-takes | `director_note` (followed first), `long_take: true` |
| Camera moves and lenses | `camera_rig`, `lens_choice` per block |
| The look | `concept_preset`, then `look_overrides` |

**Nobody controls engine randomness.** The same prompt gives a different take every time. Generate each block two or three times and keep the best take.

## Repository layout

```
templates/song-input.yaml          Your song, members, references and timeline
presets/*.json                     Concept looks (optics, texture, grade, rig and tag treatments)
presets/_template.json             Start here to add your own concept
skills/03-prompt-builder/SKILL.md  The prompt builder (Claude skill format)
schemas/*.schema.json              JSON Schemas for inputs and presets
tools/validate.py                  Pre-flight validator
examples/look-tests/               One still per preset with its exact prompt
examples/demo-clips/               4-second demo clip per preset with its exact prompt
examples/                          Worked Seedance block (BLK_03)
assets/more-work/                  Other work by the creator (shown at the top of this page)
refs/                              Your reference media (git-ignored)
```

## Presets

| Preset | Concept | Aspect | Killing part treatment |
|---|---|---|---|
| `metallic-cyber` | 쇠맛 industrial blockbuster | 2.39:1 | Robotic-arm whip, slow-motion gesture |
| `oriental-modern` | Neo-traditional hanok, fire and rain | 2.39:1 | Robotic arm follows a hanbok sleeve arc |
| `dreamcore-surreal` | Real-location liminal pool, pastel film | 16:9 | Slow push-in, near-freeze, highlight bloom |
| `y2k-analog` | Super 8 poolside, 1980s diffusion glow | 16:9 | Handheld snap zoom + jump cut |

## Image models

Look tests, character sheets and keyframes are generated as single-pass stills (builder Mode C). Pick the model with `production_specs.image_model`, or leave it to the preset's recommendation.

| Model | Strength | Used for the examples |
|---|---|---|
| `soul_cinematic` (Soul Cinema) | Strongest native film texture and cinematic color | metallic-cyber, oriental-modern, dreamcore-surreal |
| `nano_banana_3` (Nano Banana 3) | Most consistent members, poses and anatomy across images | y2k-analog |
| `gpt_image_2_6` (GPT Image 2.6) | Optional choice; strict safety filter on low camera angles | Not used |

Each preset ships an `image_generation.example_prompt`: the exact prompt behind its example image, ready to reuse.

## Engine compatibility

| Engine | Mode | Per-request references | Status |
|---|---|---|---|
| Seedance 2.5 | Multi-shot, 4–30 s per block | 30 images / 10 videos / 10 audio | 4 s single-shot demos and a 24 s multi-shot block (BLK_03) tested (Dec 2026) |
| Veo | Self-contained short clips | n/a (text descriptions) | Untested |
| Kling | Self-contained short clips | n/a (text descriptions) | Untested |
| Higgsfield | Self-contained short clips | n/a (text descriptions) | Untested |

Test reports are very welcome. Please open an issue with the engine, date, block and results.

## Responsible use

- **Likeness:** every character reference must be an original character or a performer who has consented (`likeness: original_character | consented_performer`). Do not use this project to imitate real artists without permission.
- **Music:** examples use placeholder file names. Only use audio you own or have licensed. Do not commit copyrighted songs or MV footage to this repository.
- **Disclosure:** when you publish AI-generated footage intercut with live action, follow your platform's AI-content labeling rules.

## Roadmap

- `01 song-analyzer`: derive sections, bars and energy from an audio file
- `02 shot-planner`: propose `timeline` blocks and rig coverage from the song analysis
- More presets (contributions welcome: see below)
- Recorded test runs for every preset and engine

## Contributing

New presets are the easiest way to contribute: copy `presets/_template.json`, run `python tools/validate.py --presets`, and open a pull request. See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

Copyright (c) 2026 WAWA Culture&Contents

- Code (`tools/`, `schemas/`): [MIT](LICENSE)
- Presets, skills, templates and docs: [CC BY 4.0](LICENSE-docs.md)

## Contact

Created by **AK**. Follow new work and test clips on Instagram: [@allkillmusic](https://www.instagram.com/allkillmusic)
Maintained by **WAWA Culture&Contents**.
For licensing, partnerships and other inquiries: **contact@wawacnc.com**
For bugs, test reports and preset ideas, please open a GitHub issue.

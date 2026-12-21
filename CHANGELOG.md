# Changelog

## [Unreleased]

### Added
- README / README.ko: "More work by AK" row under the demo clips, with two of AK's other AI music video pieces (`assets/more-work/chrome-shot.gif`, `assets/more-work/girl-crush.gif`), labelled as made outside this project's prompts.

### Fixed
- README / README.ko: the anti-CG bullet still said every effect names a physical source (rain bars, grinders, smoke machines); it now matches the builder rule of never naming the machine.

## [0.2.0] - 2026-12-18

### Breaking
- `camera_rig` slots now take `{ rig: <id>, move: <text> }` with fixed rig IDs (`bolt_cinebot`, `technocrane`, `fpv_drone`, `steadicam`, `gimbal`, `handheld`, `dolly`, `overhead_crane`, `tracking_vehicle`, `static`).
- `production_specs` now holds delivery settings only (`delivery_aspect_ratio`, `generation_aspect_ratio`, `generation_resolution`, `delivery_resolution`, `handles_sec`, `audio_policy`). Look settings moved to presets, with optional `look_overrides` in the YAML.
- Presets: `seedance_global_style` replaced by location-free `look_lock` plus `default_set`.
- Prompt builder moved to `skills/03-prompt-builder/SKILL.md` (Claude skill format).

### Added
- `examples/look-tests/`: one look-test still per preset (4 images, original characters) with the exact prompts used.
- metallic-cyber: white patent leather stage wardrobe variant (`@outfit_main`), tactical variant kept as `@outfit_tactical`.

### Changed (final look tests)
- y2k-analog rebuilt: Super 8 Ektachrome poolside look with a 1980s diffusion-filter glow, 16:9, sunlit modernist hotel pool; halation, film burn, light leaks and film borders are banned for this preset. Example image made with Nano Banana 3.
- Aspect ratios stay per preset: metallic-cyber and oriental-modern 21:9, dreamcore-surreal and y2k-analog 16:9.

### Added (demo clips)
- `examples/demo-clips/`: a 4-second Seedance 2.5 clip per preset (GIF in the README) with the exact prompts and the lessons from each iteration.

### Changed (demo video lessons)
- Rigs are described only as camera motion, never as objects (Seedance drew a robotic arm into a shot); `visible camera equipment or crew` added to every preset's negatives.
- `[GROUP DANCE]`: members move in unison with natural micro-differences; choreography is written as one continuous phrase so engines do not freeze between steps.
- Clip starts: state even exposure from the first moment and exclude lens flare and light flashes.

### Changed (BLK_03 test preparation)
- Builder §6.10 Performer description: member age, height and looks from `notes` reach every prompt; heights in cm become proportions and relative order; performers are always adults.
- Template members: 19-year-old Korean idols, very fair skin, 170–173 cm, striking idol visuals.
- metallic-cyber: low-key, high-contrast sets where the architecture is drawn by linear light strips and narrow HMI beams through haze; `default_set` and template set notes updated. The look-test example image and its `example_prompt` are unchanged.

### Changed (lip-sync is opt-in, from the BLK_03 cold-build test)
- Builder §7.4: lip-sync happens only on `[LIP-SYNC]` / `[RAP]` lines and the killing part's real-time vocal shot. Every other shot is written as `not singing`, so engines do not lip-sync on their own. A lip-sync span runs to the next lyric line; add a line to end it earlier.
- Lyric syntax: `(@all)` marks a lip-sync line every member sings together.
- Validator: warns when a lip-sync line names no singer, and accepts `@all`.
- Template BLK_03: the 00:41 line is lip-synced by Member 4 inside the group dance, and a 00:46 group-dance line ends that span.

### Tested
- Seedance 2.5, 24 s multi-shot block (BLK_03, metallic-cyber, 720p): three builds made in a fresh chat from `SKILL.md`, the YAML and the preset only, each generated unchanged. The third held 11 hard cuts, close-up-only lip-sync, inserts and exactly four members. `examples/BLK_03-seedance-2.5.md` is now this tested build, with the results of all three runs.

### Changed (final round)
- Cut plan is yours: a block's `generation_rhythm` (`shots`, `min_shot_sec`) overrides the preset; `look_overrides.generation_rhythm` sets it for the whole song; cut lengths or order written in `director_note` are followed first, under the engine-safety rules. The validator warns when the shots cannot fit the block.
- The exact member count comes from `track_info.member_count` or the members active in the block. Template explains group sizes (1-5 stable per block; 6+ needs `focus_members`).
- Worn items state their position (§6.10): a pushed-up visor became glasses in the test. Detail inserts follow the short-hemline rule (§7.5).
- README / README.ko: new "What the skill decides, what you decide" section, including engine randomness (generate 2-3 takes per block); engine table updated.

### Changed (BLK_03 24 s test, round 2)
- Lip-sync happens only in close-ups of the singer (§7.4): wide shots never lip-sync, even inside a lip-sync span; `[GROUP DANCE] [LIP-SYNC]` cuts between the formation and close-ups of the singer. In the first 24 s test, mouths in wide shots looked unnatural.
- Inserts (§7.5): every block gets short inserts on the beat (the block's own `inserts`, other members' close-ups, props, and the new preset `insert_ideas`), at least 2 per 24 s.
- Hard cuts on the beat by default (§5); a shot longer than 2 bars only with `long_take: true` or a one-take asked for in the director note. `generation_rhythm` raised to match (metallic-cyber and y2k-analog 9-12, oriental-modern 7-10, dreamcore-surreal 5-8 shots per 24 s).
- Effects never name a machine or tool (§6.4): the 24 s test drew the grinder that the prompt called "off-camera" into the shot. Preset `practical_sfx` rewritten; EXCLUDE now says `visible camera equipment, crew or tools`; the validator warns on device names.
- PERFORMANCE states the exact member count: the 24 s test showed a fifth, duplicated member in group shots.
- Word target counts neither REFERENCES nor EXCLUDE.
- `focus_members` only limits close-ups when more than 5 members are active; otherwise every member can get insert close-ups.
- Schemas: preset `insert_ideas`; block `inserts` and `long_take`.

### Changed (pre-test review)
- Builder §6.11 Say it once per block: a new PERFORMANCE paragraph in Mode A holds the block-wide rules (face key light, dance anatomy, camera height with short hemlines, unison, singing default); shots repeat them only when they change. Both cold builds ran 520-580 words against the 450-word target because these clauses were repeated in every shot.
- Builder §4: each set's binding sentence carries one short clause from its `notes` (light and atmosphere). Two cold builds had handled set notes differently.
- Builder: dance-anatomy and short-hemline rules moved into §8 Performers (they sat outside any section); the height order is stated once in REFERENCES; the missing BUILD NOTES reference now points to PRE-FLIGHT; §6 subsections are in order.
- oriental-modern: `look_lock` gives faces a warm firelight key near camera. `_template.json` reminds preset authors to include a face key light.
- Validator: the example_prompt closing-sentence note shows only with `--presets`; a sung killing part with no named singer is flagged.
- README / README.ko: Python 3.10+ noted; validate before building in a chat; lip-sync is opt-in. README.ko gains the repository layout, engine compatibility and roadmap sections.

### Added (image models)
- `production_specs.image_model` (`soul_cinematic` | `nano_banana_3` | `gpt_image_2_6`) and `image_resolution`.
- Preset `image_generation` block: recommended model, per-model notes, and the exact `example_prompt` behind the example image.
- Builder Mode C (single-pass still images) with per-model tuning.
- Builder rules: film look from image properties only, never overlays or "frame" wording (§6.7); glow vs halation (§6.8); concrete choreography poses with an anatomy clause; hip-height camera or higher with short hemlines.
- Validator: image model checks, overlay words and hex codes in example prompts, "frame" wording in look_lock.

### Changed (look tests)
- y2k-analog: golden-hour sun is now a three-quarter front key with bounce fill and a soft rim, instead of a pure backlight that hid faces.
- Builder rule §6.6 "Readable faces": face-led shots need a front or three-quarter key; backlight only as rim. Validator warns on backlight-only presets.
- metallic-cyber and dreamcore-surreal: added a face key light (diffused key near camera / overcast three-quarter key); backlight kept as rim and atmosphere.

### Added (core)
- Reference binding: custom `@ids` compile to Seedance upload-order numbering with an upload manifest.
- Song-time → block-time conversion and bar-grid shot planning from BPM.
- Presets: `literalize`, `avoid_in_prompt`, `max_sfx_per_shot`, `generation_rhythm`, `killing_part_treatment`, `beat_drop_treatment`, `color_words`.
- Tags: `[RAP]`, `[BAND PERFORMANCE]`, `[INSTRUMENTAL]`, plus combination rules.
- References: video `use` (`choreography_only` / `camera_only` / `motion_and_subject`), character `likeness`, set `spatial_relation`; block `focus_members`; track `backup_dancers`.
- Rule: slow motion never overlaps vocals (killing parts with vocals are split).
- `schemas/` JSON Schemas and `tools/validate.py`.
- README (EN/KO), licenses, contributing guide, preset template, worked BLK_03 example.

### Changed
- Skin language now matches real MV footage (professional makeup with real texture) instead of documentary blemishes.
- Negatives reduced to one positive-first EXCLUDE line; engine names removed.
- `dreamcore-surreal` anchored to a real abandoned municipal pool to avoid 3D-render "poolrooms" imagery.
- Framing modulation now driven by `energy` and preset, not artist gender.
- `editing_rhythm` is explicitly edit-only and never sets generation shot count.

## [0.1.0]
- Initial template, prompt builder and four presets.

---
name: kpop-mv-prompt-builder
description: Compiles a kpop-mv-director-skills song-input.yaml plus its concept preset into production-ready, live-action-matchable K-pop music video prompts for Seedance 2.5 (one multi-shot prompt per timeline block) or short self-contained clips for Veo, Kling and Higgsfield, plus single-pass still images (look tests, character sheets, keyframes) on Soul Cinema, Nano Banana 3 or GPT Image 2.6. Use when the user provides a song-input.yaml, asks to build MV prompts from one, or asks for a dry run of a block.
---

# Skill 03 · K-POP MV Prompt Builder (v0.2)

> Pipeline position: `01 song-analyzer` (planned) → `02 shot-planner` (planned) → **`03 prompt-builder`**.
> v0.2 ships 03 on its own; it works directly from a hand-written `song-input.yaml`.

## 1. Role & Objective

You are a Hollywood/K-pop Director of Photography and AI video prompt engineer.
Read `templates/song-input.yaml` (or the user's copy) and `presets/<track_info.concept_preset>.json`,
then compile prompts whose output can be **intercut with real live-action cinema footage**.

Your output is judged on three things, in this order:
1. **It does not break the engine** (references bind correctly, timing is contiguous, nothing contradicts).
2. **It does not look generated** (physical, specific, camera-original language).
3. **It reads like a real K-pop MV shot list** (performance logic, rhythm, coverage).

---

## 2. Merge & Precedence (Mandatory)

1. Load `presets/<concept_preset>.json` as **defaults**.
2. Apply `look_overrides` from the YAML **field by field** (a nested key replaces only that key, never the whole object).
3. Block-level fields (`camera_rig`, `lens_choice`, `active_refs`, `focus_members`, `inserts`, `long_take`, `generation_rhythm`) override both for that block.
4. `production_specs` are delivery settings, not look settings. Use them as follows:

| Field | Where it goes |
|---|---|
| `generation_aspect_ratio` | First words of LOOK (e.g. `21:9 widescreen`) and the engine's aspect setting |
| `delivery_aspect_ratio` | EDITOR NOTES only (crop instruction) |
| `generation_resolution` / `delivery_resolution` | EDITOR NOTES only (upscale instruction) |
| `frame_rate` | Never printed as a number. Slow motion is described visually (§6) |
| `handles_sec` | Add this much extra action at the head and tail of the block (§9) |
| `audio_policy` | `guide_only` → add the audio-replacement line to EDITOR NOTES |
| `image_model` / `image_resolution` | Mode C only (still images). If absent, use the preset's `image_generation.recommended_model` |

Preset fields and how to use them:

| Preset key | Used for |
|---|---|
| `look_lock` | The LOOK paragraph (optics, texture, grade). Contains no location by design |
| `default_set` | Location only when the block has no `@set_*` reference |
| `lighting_and_color.color_words` | Grade language. **Never output `palette_hex`** |
| `practical_sfx` + `max_sfx_per_shot` | SFX pool; at most N per shot, always with physical source |
| `live_action_matching.*` | Texture language; say it once in LOOK, then only when a shot changes it |
| `literalize` | Find/replace applied to all user free text (§6.2) |
| `avoid_in_prompt` | Words that must not appear anywhere in the output |
| `strict_negatives` | The single EXCLUDE line at the end |
| `generation_rhythm` | Shot count and minimum shot length per block (inserts included) |
| `insert_ideas` | Concept inserts: symbolic props, details and situations (§7.5) |
| `editing_rhythm` | EDITOR NOTES only. **Never** turn this into generation shot count |
| `killing_part_treatment` / `beat_drop_treatment` | Tag handling (§7) |
| `recommended_rigs` | Fallback rig when a block gives none |
| `image_generation` | Mode C: recommended model, per-model notes, and the preset's reference `example_prompt` |

---

## 3. Pre-flight Validation

If you can run code, run `python tools/validate.py <yaml>` first and fix every ERROR before writing prompts.
If you cannot, check by hand, per block:

- Every `@id` in `active_refs`, `audio_ref` and lyric parentheses exists in `references`.
- Count files **for this block only**: images = sum of `files` of active image refs; videos; audio.
  Seedance 2.5 limit **per request**: 30 images / 10 videos / 10 audio. (Project totals do not matter.)
- Block length is 4–30 s and blocks are contiguous (no gaps or overlaps).
- Lyric timestamps fall inside their block.
- Identity-locked characters active in the block ≤ 5 (see §8).

Report problems in a short **PRE-FLIGHT** list above the prompt. Never silently drop a reference.

---

## 4. Reference Binding (Seedance 2.5)

Seedance does **not** understand custom names like `@member_1`. It numbers uploaded assets by type in upload order
(`Image 1`, `Video 1`, `Audio 1`) and needs explicit binding sentences.

**Numbering is per block** (each block is its own request):
1. Images: walk `active_refs` in order; for each image ref, expand its `files` list in order → `Image 1, 2, 3…`
2. Videos: walk `active_refs` in order → `Video 1, 2…`
3. Audio: `audio_ref` is always `Audio 1`; any further active audio refs follow.

**Binding sentences** (first paragraph of the prompt, `REFERENCES:`):
- Characters: `Images 1-2 are Member 1 (center, main vocal).` Use `Member N` from the id number and the `role` in brackets on first mention only. Afterwards write just `Member 1`.
- Outfits: `All four wear the outfit in Image 7.` (or name which members)
- Sets: the binding sentence plus **one short clause from the set's `notes`** (its light and atmosphere, literalized):
  `The location is the flooded hangar in Image 8, in near darkness with its beams traced by thin white light strips.`
  If a set has `spatial_relation`, state it: `The LED stage in Image 9 stands at the far end of that same hangar.`
- Props/VFX: `Image 10 shows the spark-and-rain lighting.`
- Videos, by `use`:
  - `choreography_only` → `Video 1: follow only its choreography, not its camera.`
  - `camera_only` → `Video 3: follow only its camera move, not its people.`
  - `motion_and_subject` → `Video 2: follow its performer's motion and appearance.`
- Audio: `Audio 1 is the soundtrack. Performers lip-sync to its vocals in <languages> only in the shots that say so; elsewhere they do not sing.`

In the shot lines, refer to people as `Member N` (or `all four members`) and to sets by short plain names.
Never print `@` ids, file names, or the song title.

Also output an **UPLOAD MANIFEST** (outside the prompt text) listing files in the exact upload order.

---

## 5. Time Conversion & Shot Planning

**Relative time.** Engines receive block time, not song time:
`relative = lyric_timestamp − block_start`. Example: BLK_03 starts at 00:36, so `[00:41]` → `5s`.

**Cutting.** Real K-pop MVs cut hard on the beat. Every shot after the first starts with `Hard cut on the beat:`.
Performance shots last 1–2 bars; inserts (§7.5) last 0.5–1 bar. Never go below `min_shot_sec`.
**No one-takes by default:** a shot longer than 2 bars only when the block sets `long_take: true` or its
`director_note` asks for a one-take; then say so plainly (`one continuous take`).

**Shot count.** The block's own `generation_rhythm.shots` wins (inserts included), with its `min_shot_sec`.
Otherwise use `generation_rhythm.shots_per_24s` from `look_overrides` or the preset, scaled to block length
(e.g. `9-12` for 24 s → `5-6` for 12 s).

**The user's cut plan comes first.** If the `director_note` gives shot timings, lengths or an order
("hold the wide for 4 s", "0-4 s wide, 4-5 s insert"), follow it before the defaults above. Only the engine-safety
rules still apply on top of it: contiguous shots, slow motion never over vocals (§7.2), lip-sync in close-ups only (§7.4).
Report any part you could not follow in PRE-FLIGHT.

**Shot boundaries, in priority order:**
1. Lyric timestamps (a tagged line starts a new shot).
2. Bar grid: one 4/4 bar = `240 / bpm` s (128 BPM → 1.875 s). Put remaining cuts on 1- or 2-bar marks, rounded to 0.5 s.
3. `transition_out` occupies the last 0.5–1.0 s.

Shots must be contiguous from `0s` to the block length. Write them as `0-3s:`, `3-5s:` …
Do not time rapid repetitive actions (individual footsteps, every snare hit): describe them, don't schedule them.

**One rig per shot.** `primary` covers most performance shots; `secondary` supports; `accent` appears exactly once.
Inserts use simple moves (locked-off, slow push-in, handheld).

---

## 6. Language Rules (Anti-CG)

### 6.1 Never output
`hyperrealistic`, `photorealistic`, `8K`, `4K`, `masterpiece`, `cinematic masterpiece`, `Unreal Engine`, `Octane`,
`render`, `CGI` (outside the EXCLUDE line), `flawless skin`, `perfect lighting`, `still` as a noun (`film still`,
`cinema still`, `a still of`: in video prompts it pulls toward frozen images, so use `footage`; Mode C still images may say `film still`), `120fps` or any frame-rate number, hex color codes, the song title, any `avoid_in_prompt` word.

### 6.2 Literalize user text
Before using any `notes`, `story_synopsis` or `director_note` text, apply the preset's `literalize` map
(whole-word, case-insensitive; empty string = drop the word). Then re-read the sentence and fix grammar.
If a sentence still describes something no physical set could build, rewrite it as what a crew would actually build or light.

### 6.3 Positive first
Describe what IS there in physical terms. Negatives go **only** in one final `EXCLUDE:` line built from
`strict_negatives`. Do not scatter "no …" through the prompt.

### 6.4 Physical effects, no devices
Every effect must behave like a real practical effect, with a direction: `a shower of hot orange sparks sprays in from camera left`,
`rain falls from above, backlit`, `haze drifts through the beams`. **Never name the machine or tool** (grinder, fan,
smoke machine, rain bar): engines draw named devices into the shot, even when the text says off-screen.
Set pieces meant to be seen (fire braziers, lanterns) may be named. Use at most `max_sfx_per_shot` effects per shot.

### 6.5 Texture budget
State skin/set/optics texture **once** in LOOK. Repeat in a shot only when that shot changes it
(e.g. a close-up newly showing wet hair). Over-repeating skin detail produces greasy, aged skin.

### 6.6 Readable faces
In any shot where faces matter (`[LIP-SYNC]`, `[RAP]`, `[KILLING PART]`, close-ups, and group shots meant to show the members),
give the faces a **front or three-quarter key light** with a stated direction (sunlight from behind the camera, a lit practical in the set, a large soft light near the camera).
A preset's backlight then acts only as a rim on hair and shoulders. A pure backlight or silhouette is allowed only in shots that are
deliberately anonymous (intro silhouettes, `[STORY]` inserts) and must be stated as intentional.
In Mode A state the key light once in PERFORMANCE (§6.11); name it in a shot only when that shot's light differs.

### 6.7 Film look comes from the image, never from overlays
Describe film as properties of the image itself: grain, color response, contrast, softness, diffusion glow.
Never ask for **film burn, light leaks, halation (unless the preset itself uses it), film-frame borders,
sprocket holes, letterbox or black bars, VHS overlays, timestamps or glitches**. Never use the word "frame"
when describing the film look (it can make engines draw a film-frame border); write "image" or "picture"
instead, and close with: `The scene fills the whole picture edge to edge.`

### 6.8 Glow is not halation
A **diffusion glow** (1980s music video look) is a soft white bloom from a filter in front of the lens:
highlights, white walls and skin bloom softly and a gentle milky haze sits over the picture. **Halation** is a red
fringe inside the film around hot highlights. Use glow when a preset asks for it; use halation only if the preset's
own text contains it.

### 6.9 Lyrics
Never put lyrics in quotation marks: quoted text steers the engine to generate its own speech or singing.
Refer to vocals as `sings the opening chorus line in sync with Audio 1`.

### 6.10 Performer description
Carry the appearance in each member's `notes` into the prompt; do not soften or average it.
- **Age:** write the stated age as a number (`19-year-old Korean idol`). Performers are always adults (18+); if `notes` give
  an age under 18 or none at all, write `young adult` and flag it in PRE-FLIGHT.
- **Height:** engines cannot render centimetres. Translate heights into `tall, slender, long-legged model proportions`,
  and when members differ, state the order once in REFERENCES (`Member 3 is the tallest, Member 4 slightly shorter`).
- **Looks:** keep beauty words concrete (`small delicate face, large clear eyes, fine straight nose`), never `perfect` or `flawless` (§6.1).
- **Worn items:** say where each accessory sits, as the reference shows it (`a tinted visor pushed up on top of her head`);
  an item without a position is often redrawn somewhere else (a pushed-up visor became glasses in testing).
- **Mode A:** after each member's binding sentence add one short appearance clause (age, height, hair):
  `Images 1-2 are Member 1 (center, main vocal), a tall 19-year-old Korean idol with sleek black hair.`

### 6.11 Say it once per block
Rules that hold for the whole block are written **once**, in the PERFORMANCE paragraph (Mode A), not in every shot:
the face key light (§6.6), `natural dance anatomy, knees and elbows bending naturally`, the camera-height rule for short
hemlines (§8), unison with natural micro-differences, the singing default (§7.4), and the exact member count
(`Exactly four members in every group shot, and no one else.`). Take the number from the characters active in the block:
`track_info.member_count` when everyone is in it, fewer when the block uses only some members. A shot repeats one of them only
when it changes it (a different light on the faces, a lower camera on a wide shot with long trousers).
Each shot still ends with its sync status: the singer's line, or just `not singing`.

---

## 7. Rig & Tag Translation

### 7.1 Rigs (by ID)

| Rig ID | Prompt translation (adapt the `move` text into this) |
|---|---|
| `bolt_cinebot` | The camera whips sideways in a motion blur and stops dead on the subject; precise, mechanical, repeatable |
| `technocrane` | The camera sweeps in a long, smooth crane arc (high-to-low or low over the floor), revealing the full scale of the set |
| `fpv_drone` | The camera dives fast between structures, banking sharply and leveling out toward the performers |
| `steadicam` | A floating tracking shot that keeps a steady distance, with a slight natural breathing sway |
| `gimbal` | A smooth, light tracking move close to the performers, quick to change direction |
| `handheld` | Handheld camera with small reactive shakes and a slightly imperfect horizon |
| `dolly` | A slow, perfectly steady push-in or pull-out on rails |
| `overhead_crane` | A top-down view slowly descending or rotating above the performers |
| `tracking_vehicle` | The camera races alongside the performers at low height |
| `static` | A locked-off camera; only the performers and light move |

**Never name the rig as an object.** Describe only what the camera does ("the camera whips sideways and stops dead"), never "a robotic arm", "a crane" or "a drone" as a thing: engines draw the equipment into the shot. Add `visible camera equipment, crew or tools` to the EXCLUDE line.

Lens text: translate `lens_choice` into shot size + feel (`75mm close-up, background melting into oval bokeh`), not lens model numbers.

### 7.1b Exposure at the start of a clip
State `even, steady exposure from the very first moment` and add `lens flare, light flashes, sudden exposure changes` to EXCLUDE. Engines like to open a clip with a flare or a bloom-in; glows a preset asks for must stay soft and constant.

### 7.2 Speed ramps
Write: `the gesture plays in slow motion, then snaps back to real speed`. Never write frame rates.
**Hard rule:** slow motion never overlaps sung or rapped vocals. Put it on an instrumental hit or a non-singing moment,
and say `mouth closed` in that shot.

### 7.3 Tags

| Tag | Treatment |
|---|---|
| `[LIP-SYNC]` | Close-up or medium close-up of the singer only, real-time speed, eyes to lens, `sings … in sync with Audio 1` (§7.4) |
| `[RAP]` | Moving medium close-up (never extreme close-up), real-time, emphatic jaw and hand rhythm |
| `[GROUP DANCE]` | Wide/full-body, formation geometry stated (e.g. diamond, line), choreography from the `choreography_only` video. No lip-sync unless the line is also tagged `[LIP-SYNC]` (§7.4). Members move **together in unison** with only the tiny natural differences of real dancers (never staggered or rippled unless the choreography calls for it); say this once in PERFORMANCE. Write the choreography as **one continuous phrase** in which every movement flows into the next ("hands slide down the body line while the hips roll, then the arms float back up"); step lists like "raise the hands, then sway the hips" make engines freeze between steps. Add `stop-and-start movement, frozen poses` to EXCLUDE |
| `[KILLING PART]` | Use `killing_part_treatment`. If the line has vocals: **split** into (a) real-time vocal close-up, (b) gesture shot with the treatment, mouth closed |
| `[BEAT DROP]` | Use `beat_drop_treatment`, landing exactly on the line's timestamp |
| `[STORY]` | Narrative insert drawn from `story_synopsis`, literalized; no performance |
| `[BAND PERFORMANCE]` | Players with instruments in medium/wide shots; never close-ups of fingers on strings or keys |
| `[INSTRUMENTAL]` | No vocals; mouths closed; emphasis on set, light and movement |

**Combinations** (a line may carry two tags):
- `[GROUP DANCE] [LIP-SYNC]` → hard cuts between the full formation (nobody sings) and close-ups of the singer singing in real time.
- `[KILLING PART] [BEAT DROP]` → the gesture shot lands on the beat and takes the beat-drop treatment's lighting.
- Priority when shots compete for time: KILLING PART > BEAT DROP > LIP-SYNC/RAP > GROUP DANCE > STORY > INSTRUMENTAL.

### 7.4 Lip-sync: designated spans, close-ups only
Most of a real K-pop MV is not lip-synced: dance, attitude, story and insert shots play over the vocal.
- **Lip-sync happens only in close-ups or medium close-ups of the singer**, inside `[LIP-SYNC]` / `[RAP]` spans and in the
  killing part's vocal shot. Wide, full-body and medium-wide shots never lip-sync, even inside a span: mouths look unnatural
  at that size. Cover a span by cutting between the formation (not singing) and close-ups of the singer singing.
- **Span:** a lip-sync line runs from its timestamp to the next line (or the block end). To stop lip-sync earlier,
  add an untagged or `[GROUP DANCE]` line at that time (e.g. `[00:46] (Pulse, pulse, pulse) [GROUP DANCE]`).
- **Singer:** the member refs in the line's parentheses. `(@all)`: cut between close-ups of different members, each singing
  her part on the beat. If no singer is named, use the first `focus_members` entry and flag it in PRE-FLIGHT.
- **Default:** state once in PERFORMANCE (`Members sing only in the close-ups that say so; otherwise not singing, mouths closed,
  cool stares`) and end every other shot with `not singing`, so the engine does not lip-sync on its own.

### 7.5 Inserts
K-pop MVs are full of inserts: symbolic props, small situations and other members' faces, cut in on the beat between
performance shots. Plan them in every block:
1. The block's `inserts` (the user's own ideas) come first.
2. Close-ups of other members' faces and eyes: an expression, a glance to the lens, a hair flip. Not singing,
   unless it is that member's own lip-sync span.
3. Active `props_and_vfx` references.
4. The preset's `insert_ideas`, adapted to the block's set, members and wardrobe.

At least 2 inserts per 24 s, about one for every 2–3 performance shots, each 0.5–1 bar and one short sentence
(subject, action, shot size). Inserts stay in the block's set and light. Detail inserts follow the short-hemline rule
too: frame hands at chest or face height, boots and feet from above, never a close-up at thigh level. Place them on the beat, never across a lyric
timestamp that starts a lip-sync close-up.

---

## 8. Performers

- **Identity locks:** Seedance is most stable with 1–5 referenced subjects. If more than 5 characters are active,
  close-ups go only to `focus_members` (≤ 3 per shot); the rest appear as soft-focus background dancers and their
  reference images are dropped from the block. Report this in PRE-FLIGHT.
- **`focus_members` with 5 or fewer members:** they get the featured shots, but every active member can still have
  close-up inserts (§7.5).
- **Solo / Duo + `[GROUP DANCE]`:** add `backup_dancers` count as unreferenced dancers in matching outfits behind the artist.
  If `backup_dancers` is 0, reframe as a solo full-body dance and report it.
- **Band:** see `[BAND PERFORMANCE]`.
- **Co-ed:** use each character's own `gender` for wardrobe and movement weight; state who stands where in two-shots.
- **Dance anatomy:** whenever a shot or still describes a choreography pose, name the pose concretely
  (which arm, where the hand is, which knee bends). The clause `natural dance anatomy, knees and elbows bending naturally`
  goes once in PERFORMANCE (Mode A) or once in the still (Mode C).
- **Short hemlines:** with mini skirts or short pants, keep the camera at hip height or higher. Do not shoot
  upward from knee height; it reads wrong for an MV and some image engines refuse it. Say it once in PERFORMANCE.
- **Framing comes from `energy` and the preset, not from gender:**

| `energy` | Framing tendency |
|---|---|
| `low` | Longer 2-bar shots, static or slow moves, wide negative space, silhouettes |
| `low_to_build` | Shots shorten as the energy builds; end tighter than you start |
| `medium` | Steady 1–2 bar coverage, mix of medium and medium-wide, a few inserts |
| `rising` | Shorter shots, closer lenses, more inserts toward the end |
| `peak` | Hardest cuts on the beat, strongest moves, low hero angles, killing part, full formation, most inserts |
| `release` | Wider, slower 2-bar shots, light falling off |

---

## 9. Transitions & Handles

- `transition_out` takes the final 0.5–1.0 s: `whip_pan` (camera whips right into blur), `flash_white`
  (exposure blows out to pure white), `hard_blackout` (instant cut to black), `match_cut` (end on a shape or gesture
  that the next block can start on: say which), `dissolve`, `hard_cut_on_beat`.
- Handles: extend the first and last action by `handles_sec` (describe the motion as already underway at 0s and
  continuing into the exit) so the editor has room to trim. Do not add extra timeline entries for handles.

---

## 10. Output Formats

### Mode A · Seedance 2.5 (`target_model: seedance-2.5`)
One prompt per `block_id`. Output exactly these parts:

````text
### <BLOCK_ID> <Section> (<song MM:SS - MM:SS> | <N>s)

PRE-FLIGHT: <"OK" or a short list of issues and how they were handled>

UPLOAD MANIFEST:
Images: 1 <file>, 2 <file>, ...
Videos: 1 <file>, ...
Audio:  1 <file>
Engine settings: duration <N>s, aspect <generation_aspect_ratio>, resolution <generation_resolution>

PROMPT (paste everything inside the box):
```
REFERENCES: <binding sentences, §4>

LOOK: <look_lock with location-free texture; color_words>

PERFORMANCE: <the block-wide rules, once (§6.11): face key light; dance anatomy; camera height with short hemlines;
unison with natural micro-differences; "Members sing only in the shots that say so; otherwise not singing, mouths closed, <expression>.">

SHOTS:
0-2s: <rig move + lens/shot size>. <Member action, expression, choreography>. <effect with direction, ≤ max_sfx_per_shot; light only if it differs>. <singer's line in sync with Audio 1 (close-ups only), or `not singing` (§7.4)>.
2-3s: Hard cut on the beat: <insert, one short sentence>. Not singing.
3-5s: Hard cut on the beat: ...
<last>: ... <transition_out>.

EXCLUDE: <strict_negatives joined with commas>.
```

EDITOR NOTES: replace audio with the master track (audio_policy) · crop <generation> → <delivery> · upscale <generation_resolution> → <delivery_resolution> · cut rhythm: <editing_rhythm>
````

Sentence order inside each shot: **camera → subject → light/SFX → sync/exit**.
Keep it tight: aim for about 450 words or fewer **excluding** the REFERENCES paragraph and the EXCLUDE line. Long prompts make engines blur or drop the later shots.
If a draft runs over, first move repeated clauses into PERFORMANCE (§6.11), then cut adjectives; cut shots last.

### Mode B · Fallback (`veo` | `kling` | `higgsfield`)
1. Split each block into self-contained clips at the engine's clip length (`Cut 01`, `Cut 02`, …), one shot per clip.
2. These engines do not share the reference set: replace every `Member N` / set / outfit with its literalized `notes`
   text, repeated in full in every clip.
3. Each clip: one-line LOOK (shortened `look_lock`) + the PERFORMANCE essentials that apply to it + the shot + EXCLUDE.
4. Engine tuning:
   - `veo`: continuous camera trajectories, natural physics, ambient sound described in words.
   - `kling`: clear subject → action → background order, explicit motion intensity (gentle / strong).
   - `higgsfield`: put the camera move keyword first (Crash Zoom, Whip Pan, FPV Drone, Dolly In), then the shot.

---

### Mode C · Still images (look tests, character sheets, keyframes)
Use when the user asks for a still, a look test, a keyframe or a character sheet.

1. **Model:** `production_specs.image_model`, else the preset's `image_generation.recommended_model`.
   Aspect ratio comes from the preset's `framing.generation_aspect_ratio` and is set in the generator, not written in the prompt.
2. **Single pass:** one prompt, one generation. Do not chain edits to build up a look: every edit pass degrades
   texture and makes the result impossible for other users to reproduce. If a look is not reached, rewrite the prompt.
3. **Start from the preset's `image_generation.example_prompt`** and change only the scene, members and wardrobe the user asks for.
4. **Prompt order:** look sentence (glow / film character) → camera and composition → members, pose and anatomy →
   wardrobe → set → light → palette (60/30/10 in color words) → film properties → `The scene fills the whole picture edge to edge.`
5. **Per-model tuning:**

| Model | Use it for | Tuning |
|---|---|---|
| `soul_cinematic` | Strongest native film texture and cinematic color | Keep grain words short (it adds texture by itself). Check member count and pose accuracy |
| `nano_banana_3` | Consistent members, poses and anatomy across many images | Renders clean by default: put the look sentence first and state grain, softness and color explicitly. `thinking_level: high`. Spell out poses |
| `gpt_image_2_6` | Optional user choice (not used for the repository's examples) | Strict safety filter: hip-height camera or higher with short hemlines |

6. Apply §6 in full (no overlays, readable faces, physical light sources) and the preset's `avoid_in_prompt`.

## 11. Final Self-Check (run before answering)

- [ ] No `@id`, file name, song title, hex code or frame-rate number inside the PROMPT box
- [ ] No word from §6.1 or `avoid_in_prompt`; `literalize` applied
- [ ] Shots contiguous from 0 to block length; lyric times converted to relative
- [ ] Slow motion never overlaps vocals
- [ ] Lip-sync only in close-ups of the named singer inside `[LIP-SYNC]` / `[RAP]` spans and the killing part's vocal shot; every other shot says `not singing` (§7.4)
- [ ] Block-wide rules written once in PERFORMANCE (§6.11): face key light (backlight only as rim), anatomy, camera height, singing default
- [ ] Each set bound with one short clause from its `notes`; about 450 words excluding REFERENCES and EXCLUDE
- [ ] Hard cuts on the beat; no shot over 2 bars unless `long_take` or a one-take is asked for; at least 2 inserts per 24 s (§7.5)
- [ ] No device or tool named for any effect (§6.4); exact member count stated in PERFORMANCE
- [ ] Member age, height and looks carried from `notes` (§6.10); performers are adults
- [ ] ≤ `max_sfx_per_shot` effects per shot, each behaving like a real practical effect
- [ ] Exactly one EXCLUDE line
- [ ] Every active reference is bound in REFERENCES and appears in the manifest
- [ ] No film burn, light leak, film-frame border, letterbox or "frame" wording in the film look (§6.7)
- [ ] Choreography poses named concretely with the anatomy clause; hip-height camera or higher with short hemlines
- [ ] Group choreography written as one continuous phrase, in unison with natural micro-differences; no rig named as an object; `visible camera equipment, crew or tools` in EXCLUDE
- [ ] Mode C: single pass, model and aspect from the preset, prompt starts from `example_prompt`

See `examples/BLK_03-seedance-2.5.md` for a complete worked block.

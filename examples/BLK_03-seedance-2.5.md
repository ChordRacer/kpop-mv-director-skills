# Worked example · BLK_03 Chorus 1 → Seedance 2.5 (tested)

A complete Mode A build that was generated and checked on Seedance 2.5 (720p, 21:9, 24 s) on 18 December 2026.

**How it was made, the way a new user would:**
1. `templates/song-input.yaml` copied to `my-song.yaml`, with only BLK_03 kept and the user's own references filled in
   (four original member sheets and two set stills made with Nano Banana 3, and a 24 s original chorus made for this test).
2. `python tools/validate.py my-song.yaml` → 0 errors, 0 warnings.
3. A fresh Claude chat, with no other context, was given `SKILL.md`, `my-song.yaml` and `presets/metallic-cyber.json`
   and asked: *"Build Seedance prompts for BLK_03 from my-song.yaml."*
4. The prompt below was pasted into Seedance 2.5 **unchanged**, with the files uploaded in manifest order.

---

## Input (BLK_03 in `my-song.yaml`)

```yaml
track_info:
  member_count: 4
  bpm: 129
  concept_preset: "metallic-cyber"
references:
  images:
    characters:   # one sheet per member: full body + close-up, stage outfit included
      - { id: "@member_1", files: ["refs/m1_sheet.png"], notes: "19-year-old Korean idol, striking idol visual, very fair porcelain skin, 172 cm, ... sleek wet black hair" }
      - { id: "@member_2", files: ["refs/m2_sheet.png"], notes: "... 171 cm, ... platinum bob cut, smoky eye makeup" }
      - { id: "@member_3", files: ["refs/m3_sheet.png"], notes: "... 173 cm, ... high ponytail, dark metallic lip accent" }
      - { id: "@member_4", files: ["refs/m4_sheet.png"], notes: "... 170 cm, ... long dark wavy hair, scratched tinted acrylic visor" }
    sets_and_locations:
      - { id: "@set_flooded_hangar", files: ["refs/set_flooded_hangar.png"] }
      - { id: "@set_led_stage", files: ["refs/set_main_led_stage.png"], spatial_relation: "Stands at the far end of @set_flooded_hangar" }
  audio:
    - { id: "@audio_chorus1", file: "refs/03_chorus1_0036_0100.mp3", duration_sec: 24 }
timeline:
  - block_id: "BLK_03"
    time: "00:36 - 01:00"
    energy: "peak"
    transition_out: "hard_blackout"
    camera_rig:
      primary:   { rig: "technocrane",  move: "low sweeping arc over the water" }
      secondary: { rig: "bolt_cinebot", move: "whip-pan snap stop on the eyes" }
      accent:    { rig: "fpv_drone",    move: "dive through overhead trusses" }
    focus_members: ["@member_1"]
    inserts:
      - "Member 3's eyes snapping open to the lens, wet lashes"
      - "a boot heel slamming into the flooded floor, water bursting upward"
    long_take: false
    lyrics: |
      [00:36] Shatter the chrome, 한계를 부숴 [KILLING PART] (@member_1)
      [00:41] 빛보다 빠르게 번져가는 Pulse [GROUP DANCE] [LIP-SYNC] (@member_4)
      [00:46] (Pulse, pulse, pulse) [GROUP DANCE]
      [00:53] We own the night, 멈추지 마 [GROUP DANCE] [LIP-SYNC] (@member_1)
    director_note: "Killing part: @member_1 sings the line in real time, then the robotic arm whips in and the hand snap plays in slow motion with sparks bursting through the rain. FPV dive into the full group dance, crane wide with the LED stage at the far end, hard blackout at 01:00."
```

The director note deliberately uses the words a real user would write ("robotic arm", "FPV", "crane"); the builder turns them into camera motion only.

---

### BLK_03 Chorus 1 (00:36 - 01:00 | 24s)

PRE-FLIGHT (summary of the builder's notes):
- Checked by hand (the chat could not run the validator): 6 images / 0 videos / 1 audio; lyric times → 0 s / 5 s / 10 s / 17 s.
- Rigs from the director note written as camera motion only; "rain bars" from the set notes written as rain falling from above.
- Killing part split: real-time vocal close-up 0-3.5 s, slow-motion hand snap 3.5-5 s with the mouth closed.
- The preset's faint cyan flare kept constant; EXCLUDE bans only flare bursts at the start.
- Inserts: the two from the YAML plus one from the preset's `insert_ideas`.

UPLOAD MANIFEST:
Images: 1 refs/m1_sheet.png, 2 refs/m2_sheet.png, 3 refs/m3_sheet.png, 4 refs/m4_sheet.png, 5 refs/set_flooded_hangar.png, 6 refs/set_main_led_stage.png
Videos: none
Audio:  1 refs/03_chorus1_0036_0100.mp3
Engine settings: duration 24s, aspect 21:9, resolution 720p

PROMPT (as pasted into Seedance 2.5):
```
REFERENCES: Image 1 is Member 1 (center, main vocal), a tall, slender, long-legged 19-year-old Korean idol with striking idol looks, very fair porcelain skin, a sharp jawline, silver ear cuffs and sleek wet black hair. Image 2 is Member 2 (main dancer), a tall, slender, long-legged 19-year-old Korean idol with striking idol looks, very fair porcelain skin, a platinum bob cut and smoky eye makeup. Image 3 is Member 3 (main rapper), a tall, slender, long-legged 19-year-old Korean idol with striking idol looks, very fair porcelain skin, a high ponytail and a dark metallic lip accent. Image 4 is Member 4 (visual, sub vocal), a tall, slender, long-legged 19-year-old Korean idol with striking idol looks, very fair porcelain skin, long dark wavy hair and a scratched tinted acrylic visor reflecting the lights. Member 3 is the tallest, then Member 1 and Member 2, with Member 4 slightly shorter. Each member wears the stage outfit shown in her own image. The location is the flooded brutalist concrete hangar in Image 5, in near darkness, its columns, beams and trusses traced by thin white light strips and its black water mirroring every light line. The steel truss stage in Image 6, outlined in thin white light with an LED wall of white and icy blue light lines, stands at the far end of that same hangar. Audio 1 is the soundtrack. Performers lip-sync to its vocals in Korean and English only in the shots that say so; elsewhere they do not sing.

LOOK: 21:9 widescreen camera-original cinema footage from a practical K-pop music video shoot. Anamorphic lenses wide open, oval bokeh, faint cyan streaks on bright highlights. Deep black space drawn by thin light strips and overhead HMI beams cutting through haze; hard silver rim light. Inky blue-black shadows, steel-blue midtones, icy cyan highlights, warm natural skin tones. Real skin texture under stage makeup, rain-wet hair, creased glossy wardrobe. Fine film-like grain, natural motion blur. Even, steady exposure from the very first moment. The scene fills the whole picture edge to edge.

PERFORMANCE: Exactly four members in every group shot, and no one else. A large soft key near the camera lights faces from the front; backlight only rims hair. Natural dance anatomy, knees and elbows bending naturally. Camera at hip height or higher. Group dance: a diamond in ankle-deep water, Member 1 in front, in unison with natural micro-differences. Members sing only in the close-ups that say so; otherwise not singing, mouths closed, cool stares.

SHOTS:
0-3.5s: Already mid-arc low over the water, the camera settles into a 75mm close-up of Member 1 turning to the lens. Rain falls, backlit. She sings her line in real time, in sync with Audio 1.
3.5-5s: Hard cut on the beat: the camera whips sideways and stops dead on Member 1's eyes; her right hand snaps up beside her cheek in slow motion, then back to real speed. Orange sparks spray in from the left through the rain. Mouth closed, not singing.
5-7.5s: Hard cut on the beat: the camera dives through the trusses and levels out on all four, 35mm wide, hips rolling as right arms sweep across the body into a fist. Not singing.
7.5-10s: Hard cut on the beat: slow low arc into a 75mm close-up of Member 4, light sliding over her visor. She sings her line in sync with Audio 1.
10-11s: Hard cut on the beat: looking down, a boot heel slams into the water, spray bursting upward. Not singing.
11-13s: Hard cut on the beat: low arc, 35mm medium-wide on Member 2 and Member 3, a chest hit flowing into a deep knee bend and a head whip. Not singing.
13-14s: Hard cut on the beat: extreme close-up, Member 3's eyes snap open to the lens, wet lashes. Not singing.
14-17s: Hard cut on the beat: a high-to-low arc reveals the full diamond, 35mm wide, the lit stage at the far end; the four stamp, turn and roll their shoulders in one flowing phrase. Not singing.
17-19s: Hard cut on the beat: the camera whips sideways and stops dead on Member 1's eyes, 75mm close-up. She sings her line in sync with Audio 1.
19-20.5s: Hard cut on the beat: slow push-in as Member 2's ringed hand closes into a fist. Not singing.
20.5-24s: Hard cut on the beat: a low arc, 35mm wide, the stage glowing behind, as all four drive into the final pose, right arms thrusting forward, knees bent, mid-motion when the picture cuts instantly to black at 23.5s.

EXCLUDE: subtitles, on-screen text, watermark, logos, plastic or waxy CG skin, airbrushed doll face, illustration, animation, game-cinematic look, extra people, duplicated members, morphing faces or hands, visible camera equipment, crew or tools, lens flare bursts, light flashes, sudden exposure changes, stop-and-start movement, frozen poses.
```

EDITOR NOTES: replace the generated audio with the master track (the generated audio is only a sync guide) · crop 21:9 → 2.39:1 · upscale 720p → 4K · 0.5s head handle: the camera arc and Member 1's head turn are already moving at 0s. Tail: the final pose keeps moving into the cut to black at 23.5s, so if you'd rather cut to black on the master at 01:00, trim there · cut rhythm (edit only, not a generation instruction): tighten to 1.0-1.5s cuts, whip-pans and crash zooms on beat drops, speed-ramp climaxes

---

## Test results (Seedance 2.5, 720p, 21:9, 24 s)

The same references and audio were used for three builds while the builder rules were being fixed.
Each row is one generation of a prompt built cold from the files of that day.

| Run | Builder state | What happened | Fix now in the builder |
|---|---|---|---|
| 1 | Lip-sync tied to tags only | 24 s multi-shot structure held: killing part, dive, group dance, blackout. Sung lines in group shots had every mouth closed | Lip-sync is opt-in and named per line (§7.4) |
| 2 | Opt-in lip-sync, long shots | The "off-camera grinder" for the sparks was drawn into the shot; a fifth, duplicated member appeared in group shots; mouths in wide shots looked unnatural; shots felt like one long take | Effects never name a device (§6.4); exact member count in PERFORMANCE (§6.11); lip-sync in close-ups only (§7.4); hard cuts on the beat and inserts (§5, §7.5) |
| 3 | This build | 11 hard cuts; lip-sync only in three close-ups (Member 1, Member 4, Member 1); inserts landed (boot heel splash, Member 3's eyes, Member 2's fist); exactly four members in every group shot; no tools in the shot; blackout at about 23.2 s | Two small fixes below |

**Fixed after run 3:**
- Member 4's visor, pushed up on her head in the reference, was drawn as clear glasses on her face. Notes now say where a worn item sits
  (`visor pushed up on top of her head`), and the builder states positions of accessories (§6.10).
- The fist insert was framed at thigh level next to a mini skirt. Detail inserts now follow the short-hemline rule (§7.5).

**Engines are random.** The same prompt gives a different take every time (run 2's fifth member is a typical failure).
Generate each block two or three times and keep the best take.

## What to check after generating

| Check | Why it matters |
|---|---|
| Lip-sync only in the close-ups that say so | Mouths in wide shots look wrong and break the MV illusion |
| Member count in every group shot | Duplicated or extra members are the most common multi-shot failure |
| No tools or camera equipment in the shot | Engines draw any device the prompt names |
| Faces in the close-ups match the member sheets | Identity drifts first in wide shots and fast cuts |
| 3.5-5 s: slow motion does not run over singing | Slow motion over vocals breaks lip-sync |
| The LED stage reads as the far end of the same hangar | A blended hybrid set is a strong "AI look" tell |

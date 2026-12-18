# Demo clips · 4 seconds per preset

Each clip starts from the preset's look-test image (`../look-tests/images/`) and was generated in a single pass with
**Seedance 2.5** (mode `omni_reference`, the image as `start_image`, 4 s, 720p, audio off).
Prompts follow `skills/03-prompt-builder/SKILL.md`: camera motion only (no rig named as an object), physical light
sources, readable faces, choreography written as one continuous phrase, and an EXCLUDE line.

| Preset | Aspect | Clip |
|---|---|---|
| metallic-cyber | 21:9 | `metallic-cyber-demo` |
| oriental-modern | 21:9 | `oriental-modern-demo` |
| dreamcore-surreal | 16:9 | `dreamcore-surreal-demo` |
| y2k-analog | 21:9 (demo only; the preset's stills are 16:9) | `y2k-analog-demo` |

---

## metallic-cyber

```
21:9 widescreen camera-original cinema footage from a large-scale practical K-pop music video shoot, continuing exactly from the first frame. 0-4s: The camera pushes in fast toward the formation and stops sharply at a medium-wide framing. The members hit their next choreography move on the same beat, arms cutting outward, but each with her own natural, human differences: slightly different arm heights and angles, one a fraction of a beat behind, one flicking her wet hair, different intensities in their stares. Boots splash through the ankle-deep water; the white patent leather jackets crease at the elbows and catch the light. Rain from the overhead rain bars streaks through the hard HMI backlight while a large diffused key near camera keeps every face readable. Natural dance anatomy, knees and elbows bending naturally. Anamorphic lens, shallow depth of field, fine film-like grain, natural motion blur.

EXCLUDE: subtitles, on-screen text, watermark, logos, visible camera equipment or crew, plastic or waxy CG skin, airbrushed doll face, game-cinematic look, extra people, duplicated members, morphing faces or hands.
```

Lesson: an earlier version said "a robotic camera arm pushes in", and Seedance drew the robotic arm into the shot. Rigs are now described only as camera motion.

## oriental-modern

```
21:9 widescreen camera-original cinema footage from a large-scale neo-traditional K-pop music video shoot, continuing exactly from the first frame. 0-4s: A crane moves in a slow, smooth arc around the courtyard as the performers turn into a sweeping choreography phrase, heavy raw-silk hanbok sleeves swinging in wide arcs with natural motion blur and wet hems following a beat behind. The real fire braziers flare and throw drifting embers through the cool blue ground fog; firelight flickers across their faces as the key light. Natural dance anatomy, elbows and knees bending naturally. Anamorphic lens, creamy oval bokeh, warm glow around the flames, fine film-like grain, deep chiaroscuro.

EXCLUDE: subtitles, on-screen text, watermark, logos, plastic or waxy CG skin, airbrushed doll face, fantasy game art look, extra people, duplicated members, morphing faces or hands.
```

Note: this clip predates the "never name the rig" rule. Nothing was drawn into the shot here, but new prompts should write "the camera moves in a slow, smooth crane arc".

## dreamcore-surreal

```
16:9 camera-original 35mm film footage from an arthouse K-pop music video shoot, continuing exactly from the first frame. 0-4s: A slow, perfectly steady dolly push-in toward the performer in front as she slowly turns her head toward the lens with a quiet, melancholic gaze; the three members behind her stay still in the knee-deep water. Low steam drifts across the surface and gentle ripples spread around their legs; her damp hair and the wet linen hem move slightly. Soft overcast skylight from the glass ceiling as a gentle three-quarter key on her face. Gentle slow motion, washed pastel grade, organic film grain, soft focus falloff.

EXCLUDE: subtitles, on-screen text, watermark, logos, plastic or waxy CG skin, airbrushed doll face, painterly look, extra people, duplicated performers, morphing faces or hands.
```

## y2k-analog

```
Super 8 film footage from a Y2K-era K-pop music video with a soft, constant 1980s diffusion-filter glow on the white walls and highlights. Even, steady exposure from the very first moment to the end. Continuing exactly from the first frame. Very slow, dreamy slow motion throughout.

0-4s: Handheld camera with small, soft movement. The four members move together in unison, with only the tiny natural differences of real dancers, in one continuous, flowing phrase with no pauses: their joined hands slide slowly down along the face and body line while their hips roll side to side in a smooth, continuous body wave, knees softly bending and straightening, then their arms float back up overhead, every movement melting into the next. Sultry, confident and relaxed. Their expressions stay soft: gentle closed-lip smiles and calm, confident gazes toward the lens. Sun sparkles softly on the rippling turquoise pool; bright afternoon sun from camera left keeps every face readable. Natural dance anatomy, elbows and knees bending naturally. Clearly visible organic Super 8 grain, rich saturated slide-film color, slightly soft focus. The scene fills the whole picture edge to edge.

EXCLUDE: lens flare, light flashes, sudden exposure changes, big open-mouth smiles, laughing, stop-and-start movement, frozen poses, subtitles, on-screen text, timestamp text, watermark, plastic or waxy CG skin, extra people, duplicated members, morphing faces or hands, visible camera equipment or crew.
```

Lessons from four iterations:
1. "Snap them up in sync" gave identical, cloned movement.
2. A vague "slight differences" line was ignored; assigning staggered, per-member moves made the group look sequential instead of together.
3. Step lists ("raise the hands, then sway the hips") made the engine freeze between steps.
4. What worked: unison with natural micro-differences, the choreography written as one continuous phrase, very slow motion, soft expressions, and even exposure stated from the first moment (an earlier take opened with a flare).

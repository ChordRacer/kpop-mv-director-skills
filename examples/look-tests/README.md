# Look tests · one still per preset

Before generating video, each preset's look is tested as a still image. These frames show what the preset language
(physical light sources, real-location sets, stage makeup with real skin texture, 60/30/10 palettes) produces on its own.

- Models: Higgsfield Soul Cinema 2K (metallic-cyber, oriental-modern, dreamcore-surreal) and Nano Banana 3 2K (y2k-analog). Each preset's recommended image model is in its `image_generation` block.
- Every image is a single-pass generation: one prompt, no edit passes.
- All performers are original characters (no real people)
- Prompts are reproduced exactly as used. Aspect ratio was set in the generator's settings, not in the prompt text.
- Aspect ratios differ by preset on purpose: metallic-cyber and oriental-modern 21:9, dreamcore-surreal and y2k-analog 16:9.

> These are still-image look tests. The 4-second demo clips that start from these stills are in [../demo-clips](../demo-clips/README.md).

---

## metallic-cyber

| | |
|---|---|
| ![metallic-cyber 01](images/metallic-cyber-01.jpg) | **01 · White patent stage styling** · 21:9<br>Full-body formation: white patent leather cropped jackets and tops, short pants and mini skirts, long boots, chrome-plated hardware. |

<details>
<summary>Prompt · 01</summary>

```
Full-body wide shot at waist height, camera centered low over the water: four Korean women in their early twenties with fair skin and slender, long-limbed model figures hit a sharp synchronized pose in a diamond formation inside a flooded brutalist concrete hangar, standing in ankle-deep water. Coordinated stage outfits in glossy white patent leather: cropped jackets with strong structured shoulders or fitted cropped tops, paired with high-waisted short pants or pleated mini skirts in the same patent leather, and glossy white knee-high and thigh-high boots. Custom polished chrome-plated hardware, buckles, studs, zipper pulls and small shoulder plates, catches the light; real creases in the leather at the elbows and water droplets beading on the surface. Rain falls from overhead rain bars, backlit by hard HMI lights on steel trusses; haze drifts through the beams. Hard silver rim light on sleek wet hair; professional stage makeup with real skin texture. Palette of 60% inky blue-black, 30% steel blue, 10% bright white and icy cyan. Anamorphic lens, vertical oval bokeh, faint cyan flare, fine film grain. Cinematic film still from a large-scale K-pop music video set, rule of thirds.
```
</details>

Why it works: K-pop stage styling uses short hemlines and long boots so choreography lines stay readable. Glossy patent leather and chrome are the materials most likely to look CG, so the prompt anchors them with physical evidence: creases at the elbows, water droplets, hardware that reflects the set lights.

---

## oriental-modern

| | |
|---|---|
| ![oriental-modern 01](images/oriental-modern-01.jpg) | **01** · 21:9<br>Rain-soaked hanok palace courtyard at night, fire braziers, raw-silk modern hanbok, sleeve in motion. |

<details>
<summary>Prompt · 01</summary>

```
Wide shot at eye level across a rain-soaked hanok palace courtyard at night: four Korean women in their early twenties in a staggered line mid-choreography, wearing heavy raw-silk modern hanbok in oxblood and midnight blue with metallic-thread embroidery, wet hems swinging, one long sleeve caught mid-arc with natural motion blur. Real fire braziers on both sides throw warm amber key light and drifting embers; cool moonlight-blue fog lies low under the dark aged timber eaves; steady rain on weathered flagstones reflects the firelight. Polished stage makeup with real skin texture, damp strands on their foreheads, firelight on skin. Palette of 60% deep indigo night, 30% warm parchment and amber, 10% oxblood red and antique gold. Anamorphic lens, creamy oval bokeh, warm halation around the flames, fine film grain, deep chiaroscuro. Cinematic film still from a large-scale K-pop music video set, rule of thirds.
```
</details>

---

## dreamcore-surreal

| | |
|---|---|
| ![dreamcore-surreal 01](images/dreamcore-surreal-01.jpg) | **01** · 16:9<br>A real abandoned 1980s municipal pool, chipped pastel tiles, wet linen dresses, mirrors on wires. |

<details>
<summary>Prompt · 01</summary>

```
Medium-wide shot at chest height from the edge of a real abandoned 1980s municipal indoor swimming pool: four Korean women in their early twenties with fair skin and slender, long-limbed model figures standing knee-deep in still water, the one in front turned three-quarters toward camera with a quiet melancholic expression. Raw ivory linen and tulle dresses, wet heavy hems clinging to their legs. Chipped faded pastel cyan and pink tiles with grout lines, mineral stains and water lines, rusted ladder rails, two antique mirrors hanging motionless on thin steel wires. Soft overcast daylight falls through a grimy glass ceiling; low steam hangs over the water; gentle backlight. Light natural makeup with real skin texture, damp hair strands. Palette of 60% pale aqua and soft grey-blue, 30% warm ivory, 10% dusty pink. Vintage soft prime lens, thin focus plane, natural highlight halation, organic 35mm film grain. Cinematic film still from an arthouse K-pop music video, rule of thirds.
```
</details>

Why it works: the location is a real, specific, worn place (grout, mineral stains, water lines) instead of an abstract "liminal pool", which pulls toward 3D-rendered pool imagery.

---

## y2k-analog

| | |
|---|---|
| ![y2k-analog 01](images/y2k-analog-01.jpg) | **01** · 16:9 · Nano Banana 3<br>Sunlit hotel pool, Y2K denim and silver styling, Super 8 Ektachrome color and grain, 1980s diffusion-filter glow. |

<details>
<summary>Preset reference prompt (recommended starting point)</summary>

```
A 1980s-style music video image shot through a heavy diffusion filter: the white walls, the sparkling pool reflections and the brightest parts of skin bloom into soft, wide white glows, and a gentle milky haze softens the whole picture with a dreamy sheen.

Wide three-quarter shot on a 24mm lens from hip height at the corner of a sunlit hotel outdoor swimming pool in the afternoon: four Korean women in their early twenties with fair skin and slender, long-limbed model figures stand in a diagonal line along the pool's edge, receding from the left foreground to the right, all hitting the same choreography pose, right arm raised overhead with the elbow bent and the hand open beside the head, left arm bent across the chest with the hand open, weight on one leg, one knee bent, hip pushed out, all four looking into the lens with playful confidence. Natural dance anatomy, elbows and knees bending naturally. Two wear denim bustier crop tops with denim pleated mini skirts and silver chain belts, one a silver metallic crop top with a silver pleated mini skirt, one a sheer iridescent shirt over a pale blue top with a denim mini skirt; white platform sandals, rimless sunglasses with pink and blue lenses, butterfly clips, long dark hair. Behind them a white modernist hotel with balconies, palm trees, teal-and-white and pink-and-white striped loungers and a pink umbrella; turquoise pool water fills the lower right. Bright sun from camera left as a three-quarter key on their faces, the white pool deck bouncing fill. Palette of 60% turquoise and aqua, 30% sun-bleached white and pastel, 10% hot pink and silver. Super 8 Kodak Ektachrome film: clearly visible organic grain across the whole image, rich saturated slide-film color with deep blues and warm skin, slightly soft focus. The scene fills the whole wide picture edge to edge. A Super 8 film image from a Y2K-era K-pop music video, rule of thirds.
```
</details>

<details>
<summary>Exact prompt behind this example image (earlier variant, generated at 21:9 and cropped to 16:9)</summary>

```
Wide cinemascope shot from a low angle at the edge of a sunlit hotel outdoor swimming pool in the afternoon: four Korean women in their early twenties with fair skin and slender, long-limbed model figures hit a synchronized choreography pose in a diagonal line along the pool's edge, arms snapping up together, hips cocked, one turning her head to the lens with a sly smile. Natural dance anatomy, elbows and knees bending naturally. Coordinated Y2K stage styling in baby blue, silver and white: cropped halter tops, low-rise pleated mini skirts, sheer iridescent cover-up shirts, rhinestone belts, tinted rimless sunglasses, butterfly clips, platform sandals. Turquoise water throws dancing caustic reflections onto their skin; striped loungers, a diving board, pastel tiles, palm shadows and a white modernist hotel behind. Bright sun from camera left as a three-quarter key on their faces, the white pool deck bouncing fill. Palette of 60% turquoise and aqua, 30% sun-bleached white and pastel, 10% hot pink and silver. The image has the emulsion character of Super 8 Kodak Ektachrome reversal film: pronounced organic grain across the whole image, rich saturated slide-film color with deep blues and warm skin, contrasty tones, slightly soft focus. Shot through a heavy diffusion filter like a 1980s music video: bright highlights, skin and the white walls bloom softly into a gentle white glow, giving the whole picture a soft, dreamy sheen. The scene fills the whole wide picture edge to edge. A Super 8 film image from a high-budget Y2K-era K-pop music video, rule of thirds.
```
</details>

Why it works: the vintage feel comes from properties of the image itself, not from overlays. Slide-film color and grain carry the era, and a heavy diffusion filter makes highlights, white walls and skin bloom into a soft 1980s music video glow. The prompt asks for no film burn, light leaks, halation or film borders, and closes by stating that the scene fills the whole picture edge to edge.

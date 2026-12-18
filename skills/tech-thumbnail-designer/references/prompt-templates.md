# Prompt templates for image generators

Replace `{...}`. Always generate assets separately (transparent or plain backgrounds) so they can be composited and edited.

**Glossy 3D icon (hero)**
> A glossy 3D rendered app icon of {subject}, rounded square, soft studio lighting, subtle glass reflections, clean {bg colour} background, centred, high detail, no text, 1:1

**Cracked / destroyed icon**
> {subject} icon with a diagonal shattered glass crack splitting it in two, dramatic lighting, clean light background, no text

**Glass-morphism logos with glow**
> Two translucent glass tiles with {logo A} and {logo B}, neon {colour} and {colour} rim glow, dark blurred bokeh background, 3D render, no text

**Chip / hardware hero**
> Macro product render of a {chip name} chip on a dark grid, {colour} edge lighting, reflective surface, sharp detail, no text

**Glowing data curve**
> Minimal black chart with a thin white exponential curve, one bright {red} glowing data point with lens halo, subtle gridlines, stopwatch icon labels, no real numbers, 16:9

**Staircase of progress**
> Black background, white stair-step growth line with a different futuristic robot or machine standing on each step, studio render, 16:9, serif year labels space left blank

**Cinematic subject**
> Dramatic low-key portrait of {fictional/original character}, rim light, volumetric smoke, dark moody background, cinematic, space on the left for title text

**Collage elements (generate one at a time)**
> Isometric {object: retro handheld laptop / neural network nodes / mech robot / holographic head}, clean render, plain background, strong silhouette

**Shocked cartoon reaction**
> Anime-style character with spiral shocked eyes and sweat drop, white hoodie, clean line art, plain background

Negative guidance (append): `no watermark, no gibberish text, no extra logos, no clutter, no blurry edges`.
Image models often mangle text, so add all headline text in the compositor or an editor, never in the generation.

## Tip for real faces
Use the creator's own photo, remove the background, add a 6-10 px white outline and a rim light on the shadow side. Do not generate or imitate real people.

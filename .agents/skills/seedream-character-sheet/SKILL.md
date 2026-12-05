---
name: seedream-character-sheet
description: Write Seedream static character-sheet prompts in the selected medium and views. Use for model sheets and identity anchors. Not for video turnarounds or generation.
---

# Seedream Character Sheet

Write production-grade prompts for BytePlus Seedream character-sheet generation.
This skill is specifically for **identity reference sheets**, not general
character portraits and not environment/location work.

This leaf writes prompts only. The caller owns generation, inspection, storage
and selection. Video turnarounds and performance cards use
`seedance-character-sheet`; do not add video generation to a static-sheet task.

Use this skill when the user wants:
- a character sheet
- a model sheet
- a turnaround-style identity sheet
- a Seedance-facing identity anchor
- a reusable `elements/<character-id>/char_<character-id>_<sheet-type>_v<NN>.png` asset

This skill is designed to partner with:
- `seedream-prompt` for general Seedream image prompting
- `seedream-character-sheet-cleanup` after generation when a full-body panel
  still shows a readable extra face
- `seedream-edit` for cleanup or local post-generation fixes

Do **not** use this skill for:
- one-off portraits
- posters or key art
- location assets
- product or prop sheets (use `seedream-prop-asset`)
- environment stills

## Default production rule

For project character sheets, default to a **three-panel** layout unless the
user explicitly selects different views or a different layout:

1. **Back full-body**
2. **Front full-body**
3. **Face close-up**

Record the selected view count, order, angles and detail crops before composing
the prompt. Requested profiles, three-quarter views and additional panels
override the default throughout Subject, Composition and Constraints.
Do not append "three panels only" or "no profile" to a custom view plan.

Use a **plain gray** studio background and **neutral, even studio lighting**
by default. Lighting never changes to fit a scene or mood — character sheets
are identity references, not scene stills. The sheet lighting stays neutral
unless the user explicitly asks otherwise.

## Why this layout

This layout is optimized for downstream identity consistency:
- the back view preserves costume, silhouette, hair, and headwear logic
- the front full-body view preserves stance and overall costume read
- the close-up panel acts as the canonical face anchor

This is a compact starting layout, not evidence that three views always work
better than five. Preserve requested coverage and keep identity details readable.

## Flexible prompt structure

Use this order for the sections that apply. Do not add empty boilerplate:

- **References** only when images are provided
- **Task** when the mode needs clarification
- **Subject** and **Composition** for every character sheet
- **Setting**, **Style**, and **Lighting** when they add relevant direction
- **Text in image** only when labels or other readable text are requested
- **Constraints** only for useful quality, continuity, and exclusion requirements

## 1. References (when provided)

List every reference image the user provides.

```text
References:
@Image 1: character face or approved identity reference
@Image 2: wardrobe or costume reference
@Image 3: style or film still reference
```

Rules:
- Omit the References section when no images are provided.
- If an approved character sheet already exists, use it as `@Image 1` for
  continuity.
- If the user has a preferred costume or hair reference, separate those by role
  rather than blending them ambiguously into one description.
- Bind every reference again where it affects the output: for example, “Use the
  identity and facial traits from @Image 1,” “use the wardrobe from @Image 2,”
  and “use the photographic treatment from @Image 3.” A reference inventory
  alone is not sufficient.

## 2. Task type

Use **Text-to-Image (T2I)** only when the prompt uses no reference images.

Use **Image-to-Image (I2I)** whenever any reference image guides identity,
wardrobe, hair, style, composition, or another visible output property. This
includes first-pass character sheets assembled from face, costume, or style
references; it is not limited to revisions of an already-approved sheet.

## 3. Subject

Describe the character and the selected view plan.

```text
Subject:
[Character identity, supplied age/cultural details where relevant, stable facial features, hair, clothing, accessories, approved anatomy, same character in every selected view, exact view count/order.]
```

Always include:
- an inline binding for each supplied reference in the section it controls
- supplied age or age cues when relevant to the design
- ethnicity / cultural identity only when supplied and relevant; never inferred,
  with complexion or the character's designed surface color in plain words
- 2–4 stable facial or silhouette traits appropriate to the selected design,
  including brief-requested appeal traits
- hair length, texture, and headwear when present in the design
- costume
- key accessories
- **a relaxed neutral expression** — the sheet is an identity reference, so the
  face must stay readable and emotionless; the model otherwise injects arbitrary
  mood (smiles, frowns, glare) that bleeds into every downstream use
- explicit statement that it is the **same character in all views**
- approved proportions, limb/finger counts and asymmetric details; do not
  correct four-finger cartoons or nonhuman designs into human anatomy

For human designs with the default views, use this neutral-expression phrase.
For custom views or nonhuman anatomy, preserve its neutral intent while adapting
gaze and visible features to the selected design; do not invent eyes or a mouth:

```text
Relaxed neutral expression in all panels: mouth relaxed and closed, eyes toward camera in the frontal views and head facing away in the back view, no smile, no frown, no raised brows, no emotion.
```

### Wearables: always-worn versus scene-variant

**Never put held props in the character sheet.** Anything the character holds,
carries, aims, or operates on camera (devices, weapons, tools, bags) stays off
the sheet. Branded, recurring, or story-critical objects get a dedicated
`prop_` reference (see `seedream-prop-asset`) bound downstream; incidental
objects may remain text-only in a scene.

| Wearable | Where it belongs |
| --- | --- |
| Worn in every scene of this look (glasses, wedding ring, signature hat, shoes) | The outfit descriptor, word for word, in every panel |
| Worn in some scenes only (sunglasses taken off, a raincoat for one scene) | A separate `prop_` sheet; excluded from this sheet |
| A different full look for the same person | A derivative sheet through `seedream-character-outfit` |

### Video-ready garment and hair description

The sheet becomes a Seedance identity reference, so describe what the video
must keep:

- **Garments stay plain unless print is canon.** Collars, neck labels, cuffs,
  and chest areas grow invented lettering in video. Write "plain fabric, no
  visible label or print" for every garment without canonical graphics; route
  real logos through an acquired or deterministic reference.
- **Hair falls over wraps.** When a shawl, blanket, scarf, or high collar covers
  the shoulders, hair length drifts. State where the hair ends relative to the
  garment, for example "long straight black hair falling over the shawl to the
  mid-back", in the back and front panels.
- **Layers carry their sleeves.** State layered garments (cardigan, jacket,
  apron) with their sleeve length so back and front panels agree; a back panel
  with a different sleeve or layer fails continuity.
- **Eyewear keeps the face readable.** Put eyewear in the outfit with
  `clear non-reflective lenses and eyes fully visible through them` so glare
  does not hide the face anchor.

### Cast appeal and distinguishability

Write each sheet against the rest of the cast, not alone. Before submitting a
sheet for a recurring cast, compare it with the approved sheets and make every
character differ in at least three of: hair silhouette (length and style),
garment silhouette (neckline, sleeve, hem, apron or cardigan), dominant color,
complexion, and age cues.

- **Appeal follows the brief.** When the brief asks for attractive or likeable
  characters, describe observable appeal for every character, villains
  included: face shape, bright clear eyes, lashes, healthy skin texture,
  groomed hair. Keep older characters warm and soft-featured rather than
  haggard or gaunt unless the story calls for it. When the brief asks for a
  different casting intent, describe that intent with equally observable traits.
- **Spread complexions across the cast.** Give the cast a natural range of skin
  tones that fits the brief, the story's setting and any market card's
  `cast_appearance` (no built-in default range) instead of one tone for
  everyone, and name each character's complexion in plain words in its
  descriptor.
- The neutral expression rule still applies: appeal comes from the design, not
  from a smile.

State layered garments (cardigan, jacket, apron) with their sleeves so the back and
front panels agree. A different sleeve length or layer across panels fails continuity.
Put eyewear in the outfit with `clear non-reflective lenses and eyes fully visible
through them` so glare does not hide the face anchor.

## 4. Setting

The setting for character sheets is typically simple and controlled.

```text
Setting:
[Selected background, neutral gray if unspecified], consistent across all selected views.
```

Keep the background free of props, furniture, and clutter. Preserve an explicitly
selected background, including plain white; gray is a default, not a correction
to an approved design.

## 5. Style

Resolve the medium from the brief or selected design before writing style cues.
If neither establishes it and the choice is material, ask a focused question;
do not silently select photorealism. Preserve a custom or mixed medium as given.

```text
Style:
[Selected medium, surface treatment, shading or line language, local colors and protected design details, identical across the selected views.]
```

Use only the branch that fits the selected medium:

| Medium | Preserve or describe | Do not add automatically |
| --- | --- | --- |
| Photographic | Brief-selected skin texture, natural hair, optical treatment and material response | Plastic smoothing or an invented age/build change |
| Painterly / painted 3D | Brushwork, painted planes, local color variation and intended volume | Skin pores, camera grain or glossy doll surfaces |
| Cel-shaded / drawn 2D | Line weight, flat color regions, designed shadow shapes and proportions | Realistic skin, extra volumetric shading or a fifth finger |
| Stop-motion / crafted | The selected clay, paper, cloth or other material and construction details | Human skin replacing crafted surfaces |
| Custom | The approved design's own rendering and anatomy descriptors | Any unselected branch's assumptions |

Photographic detail such as visible pores, fine flyaway hair, a 50mm portrait
look or subtle grain is conditional on a photographic brief. Matte skin and
anti-CGI wording are not universal quality requirements. Intentional gloss,
flat shading, graphic symmetry or simplified anatomy may be part of the design.

## 6. Lighting

Character sheets default to **neutral, even studio lighting**, not a scene mood.
Keep conditions consistent across selected views, with readable features and
materials. Preserve explicit lighting choices without changing the selected
medium's shading language.

```text
Lighting:
[Neutral, even, readable illumination with stable conditions across the selected views; retain the approved medium's shading and material response.]
```

Avoid highlights or color casts that obscure identity. Do not erase intentional
material reflections or replace cel shading with photographic lighting.
Neutral reference lighting lets later scenes own their motivated light.

## 7. Composition

Enforce the selected count and order. The default example is:

```text
Composition:
Three-panel character sheet with even spacing: back full-body view on the left, front full-body view in the center, face close-up on the right. Eye-level camera, consistent framing across the two body panels, relaxed neutral expression in every panel.
```

Core rules:
- exactly the selected views, without unrequested extra panels
- default order is back full-body, front full-body, frontal close-up
- explicit custom count, order and angles override that default
- same character identity across all panels
- neutral expression/disposition matching the approved anatomy; gaze and head
  direction follow each selected view, not a frontal gaze imposed on a profile
- readable costume silhouette in the body panels
- close-up panel is the face authority

## 8. Text in image

Omit this section by default. Include it only when the user requests
labels or other readable text. For production character sheets, avoid text
overlays unless requested.

## 9. Constraints

Describe the wanted result positively in the sections above; derive Constraints
from the selected view plan, medium and anatomy. Exclude unrequested panels,
held objects, unwanted text and identity drift; do not forbid requested
profiles/three-quarter views or the design's intended material response. Set output
resolution with the `size` parameter, not a "4K" quality word, and use the
smallest size whose close-up panel keeps the face legible.

## Standard prompt template

Fill this template from the selected medium and view plan. The default is the
three-view layout above, not a mandatory photographic treatment.

```text
Task:
[T2I without references, or I2I with ordered reference bindings]

Subject:
One character [selected identity, proportions, anatomy, surface colors, hair, outfit, accessories and asymmetric details], depicted consistently in [selected views]. Neutral expression/disposition with gaze appropriate to each view. Plain garments without visible label or print unless graphics are canon. Worn outfit elements only; empty hands, no held props.

Setting:
[Selected background, neutral gray if unspecified], consistent across all selected views, without furniture or clutter.

Style:
[Selected medium and its protected line, brushwork, shading, surface and color treatment].

Lighting:
[Selected reference lighting, neutral and even if unspecified], consistent and readable across views; preserve the chosen shading language and material response.

Composition:
[Exact selected view count, order, angles and framing]. Keep consistent body scale and readable silhouette; use the selected close-up as face authority.

Constraints:
Preserve identity, selected anatomy, wardrobe construction, asymmetric details and rendering medium in every view. No unrequested views, extra subjects, held objects, text overlays or watermarks. Add only exclusions compatible with the selected design.
```

## Worked example: Film-style pirate sheet

This fictional example assumes an explicitly photographic brief and the
default three-view layout. Its skin, lens and no-profile cues are not global
defaults. It follows the sample in `examples/` but differs in panel order and
lighting. Set a
16:9 `size` (for example `2816x1584`) in the request rather than naming the
ratio in the prompt.

```text
Task:
Text-to-Image (T2I)

Subject:
3-view character reference sheet for a film character. The same man in all three views: youthful attractive man in his early 30s, warm olive-brown skin, dark thick curly hair, thin mustache with a small soul-patch under the lip, faint stubble along the jaw, two small silver hoop earrings on the left ear, thin silver chain necklace, subtly asymmetrical face, a small subtle healed scar near the right eye. Age-of-sail pirate costume: faded mustard-yellow durag tied at the back with the tails hanging down, small shark tooth pendant attached to the durag above the left temple, open plain off-white linen shirt with no label or print, worn dark leather vest, wide sash belt, baggy dark breeches, scuffed leather boots, weathered and dirty fabrics. Relaxed neutral expression in all panels: mouth relaxed and closed, eyes toward camera in the frontal views and head facing away in the back view, no smile, no frown, no raised brows, no emotion. Three panels only: full-body back view, full-body front view, and frontal face close-up.

Setting:
Plain gray seamless studio backdrop, consistent across all three panels, with thin subtle vertical divider lines separating the panels.

Style:
Gritty cinematic 35mm film photograph, naturalistic editorial reference, fine film grain, organic matte skin texture, never plastic CGI skin.

Lighting:
Very soft, even, neutral studio light, flat fill, neutral white balance, no mood, no dramatic shadows, no light reflection on the skin, no hotspots, no blown highlights, identical lighting across all three panels.

Composition:
Three panels side by side in a single horizontal row. Left panel: full-body back view. Center panel: full-body front view. Right panel: frontal close-up portrait from the chest up, face square to camera, relaxed neutral expression. Consistent identity, costume, scar, accessories, proportions, and lighting across all panels.

Constraints:
Quality: film-photo finish, consistent identity across all panels
Negative: no extra panels, no 3/4 view, no profile view, no props, no missing limbs, no prosthesis, no glossy skin, no light reflection on the skin, no exaggerated expressions, no smiling, no frowning, no strong emotions, no watermarks, no text overlays
```

## Workflow pairing

Recommended sequence:
1. Use this skill to write the character-sheet prompt.
2. The caller generates only within authorized scope and verified model controls.
3. Inspect the body panels for extra readable faces.
4. If needed, optionally compose with `seedream-character-sheet-cleanup`.
   For a new outfit on an approved sheet, compose with
   `seedream-character-outfit` instead of regenerating the identity.
5. Save each generated result under `elements/<character-id>/` beside the Studio manifest `element.md`.
6. In Studio projects use `studio_project.py lock-element` with the mode-authorized decision to record approval and `selected_variant` in the YAML frontmatter of `element.md`; keep reference images in the same element folder using the `ref_<NN>_...` convention.

## Example asset

The bundled sample image is stored beside this skill:
- `examples/pirate-character-sheet-generated-sample.png`

Use it as a visual target for layout and panel balance, not as a literal
identity reference unless the user explicitly asks for that specific character.
Note: the sample was generated with a moodier, low-key film look that predates
the current plain-gray-background / neutral-lighting default; do not copy its
lighting into new sheets.

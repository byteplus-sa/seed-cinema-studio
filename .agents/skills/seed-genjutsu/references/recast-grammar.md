# Recast Grammar

Focused reference for `seed-genjutsu` (motion-recast mode). Read [the mode guide](motion-recast.md) and [the entrypoint](../SKILL.md)
for mode selection, gates and caller responsibilities.

- [Authority split](#authority-split)
- [Scene image policy](#scene-image-policy)
- [Core template](#core-template)
- [Mapping syntax](#mapping-syntax)
- [Plan B: full-frame edit variant](#plan-b-full-frame-edit-variant)
- [Worked example: two dancers, new cast, new location](#worked-example-two-dancers-new-cast-new-location)

## Authority split

State authority by attribute. Each input owns only what is listed for it.

| Input | Owns | Supplies none of |
| --- | --- | --- |
| `@Video 1` source clip | Body motion, pose sequence, screen positions, camera path, framing changes, hard cuts, timing | People, faces, hair, clothing, props, products, location, colors, grade, text |
| Character `@Image N` | Identity, hair, build, wardrobe shown on that view | Pose, background, panel layout, lighting of the sheet |
| Product or prop `@Image N` | Shape, materials, color, markings | Hands, table, background |
| Location `@Image N` | Layout, materials, light direction, time of day | People or vehicles in the image |
| Style `@Image N` | Approved medium, palette, texture and light quality | People, identity, composition or scenery |
| Generated scene `@ImageN+1` (Image1 with no supplied refs) | Selected appearance under mapped targets, approved world and canon locks | Motion, timing, camera, first-frame control |
| Text | Style, guards, dispositions, end states | Motion already defined by `@Video 1` |

Inherit, do not restate. The source already defines the motion, so describe
motion in text only to name who does what (the descriptor) or to fix a known
failure. Retelling every move can conflict with the reference video.

Target anatomy, body proportions and wardrobe beat donor shape and clothing
where replaced. Adapt joints to the target while maintaining contact anchors,
depth order, placement and timing; copying a donor silhouette is not motion
fidelity. Honor explicit keep-source-clothing exceptions, never implicit ones.
With no supplied refs, only explicit approved per-subject target/world text
may define appearance within canon constraints. Never invent an unclear target.

## Scene image policy

Use [visual reference](visual-reference.md) for the default-on two-stage
handoff, actual source-frame lineage, both full combination checks and reuse.
Still Image1 is the full original frame; optional supplied refs are Image2+.
Downstream supplied refs are Image1..N and the selected still is ImageN+1,
Image1 with none supplied. The raw source frame is not included automatically.

### Scene image on (default)

Return the still prompt plus the core or approved edit template with:

```text
[Scene Appearance Role]
@ImageN+1 supplies only the selected generated target scene appearance.
The original @Video1 owns timing, motion, camera, cuts and contact sequence,
not donor identity or scenery where replaced.
Use <explicit per-subject mappings> and only the declared supplied-ref roles.
Target anatomy and wardrobe win over donor shape; the approved brief and
canonical refs win over incidental still artifacts. Style refs supply no
people or composition.
The still is never first_frame, an editing master, mask or motion authority.
Its frozen pose does not freeze movement or override the source camera.
```

Until the caller inspects/selects the still, label its slot PENDING without a
fabricated path/hash. Count all supplied refs plus the selected still.

### Scene image off (explicit)

Explicit off, words-only or no-image-generation wins. Use the core or selected
edit template with only actual supplied refs or approved text mappings, omitting
the still stage, Scene Appearance Role and pending scene slot. Required canon
and explicit target mappings still apply; off never licenses donor copying.

## Core template

```text
[Recast Goal]
Rebuild @Video 1 with a new cast and world. Keep its motion; replace its
appearance.

[Motion Authority]
@Video 1 defines only body motion, pose sequence, screen positions, camera path,
framing changes, hard cuts, and timing. Use none of its people, faces, clothing,
props, location, colors, or on-screen text.

[Subject Mapping]
<descriptor of source subject 1> becomes <Name 1>: @Image 1 (front) and
@Image 2 (profile) define <Name 1>'s face, hair, build, and outfit.
<descriptor of source subject 2> becomes <Name 2>: @Image 3 defines ...
<descriptor of source subject 3> is removed; the space they occupied shows
<location detail>.
<descriptor of source group> remain as background extras dressed for <new world>.
<source object descriptor> becomes <Product>: @Image 5 defines its shape,
materials, and markings.
@Image 6 defines the location: <layout, materials, light direction, time>.

[Guards]
Each new character has the body proportions and wears only the outfit in
their approved target reference or explicit approved text design.
Target anatomy beats donor shape; adapt joints while preserving contacts,
placement and occlusion relationships, never copying donor limb lengths.
Exactly <N> people appear in every shot; <per-cut presence if it varies>.
<Name 1> and <Name 2> keep their own faces and outfits through every turn,
crossing, and cut.
<residual-original guard for replaced objects>.

[Style]
<preset fragment or free text, in lighting -> lens -> grade -> sensor order>

[Audio]
Preserve the source soundtrack and its timing; change only the requested picture.
```

Rules for the blocks:

- **Recast Goal** is one or two sentences. It names the whole-frame rebuild.
- **Motion Authority** always lists both what the video supplies and that its
  appearance is excluded. This is the one necessary exclusion in every recast.
- **Subject Mapping** has one line per disposition, in the order subjects first
  appear. Group multiple views of one subject on one line. Use explicit approved
  target text where no reference is supplied, subject to canon locks.
- **Guards** hold observable counts and ownership, including target anatomy
  over donor silhouette and coherent contacts, not a list of fears. Pick
  from the guard catalog only for risks present in this source.
- **Style** never contradicts the location or character references. If the
  preset changes the medium, it applies to every mapped element.
- **Audio** preserves source sound by default. Verify operation support; native
  output needs no post pass. Exact-master transport or other audio edits require
  explicit scope under the audio-video alignment contract.

For absent supplied refs, replace image mapping lines with the explicit approved
text targets/world and omit nonexistent image labels. Do not erase per-subject
mapping or let the generated scene infer missing targets. Rewrite all actual
bindings to the declared order; examples' numeric slots are not fixed roles.

## Mapping syntax

A mapping line has three parts: **descriptor → name → reference role or
explicit approved text target**. A shared scene still does not replace these
individual mappings or count as an identity ref for multiple people.

```text
The dancer on the left in the red windbreaker who starts the arm wave becomes
Mara: @Image 1 (front) and @Image 2 (left profile) define Mara's face, hair,
build, and outfit.
```

- The descriptor is observable in the source: screen position, clothing,
  action. Never a real name, and never inferred identity.
- The name is a neutral production label for the new character, used in every
  later block and cut.
- Each image states which view it is and which attributes it defines. Text-only
  incidental targets state approved identity/design, build and wardrobe;
  missing required canonical refs remain unresolved.
- Products and props belong to a named character when they are held:
  `The phone in Mara's right hand, frame-left, becomes the Lumen X phone from
  @Image 5.` The model reads left and right as the character's own side, so
  name the hand by anatomy and add the frame side.
- For a subject map, append the ID in review metadata rather than in the prompt
  (`subj-01 -> Mara`), so the prompt stays readable.

Do not write "@Images 1 through 4 define the four dancers." It never says which
image maps to which dancer.

## Plan B: full-frame edit variant

Propose this if the reviewed R2V output keeps source appearance. An extra
verification probe is not required; the caller authorizes any route change. Edit
mode treats `@Video 1` as the editing master, locks duration and aspect ratio
to the source, and prefers 1–5 reference images.

```text
[Edit Goal]
Edit @Video 1. Replace all subjects and the environment across the entire
video, following the subject mapping below. Keep the motion and camera.

[Source Video Role]
@Video 1 is the sole editing master for body motion, pose sequence, screen
positions, camera path, framing changes, hard cuts, occlusion order, and timing.
Use none of its people, faces, clothing, props, location, colors, or on-screen
text.

[Subject Mapping]
<same mapping lines as the core template>

[Guards]
<same guard lines as the core template>

[Edit Scope]
Replace every person's face, hair, build, and clothing as mapped, every mapped
object, and the whole location. The entire video contains exactly <N> people.

[Timeline Inheritance]
Each new character inherits every appearance, movement, occlusion, and exit of
the source subject mapped to them, including timing, path, and speed changes.

[Style]
<preset fragment>

[Audio]
Preserve the source soundtrack and its timing; change only the requested picture.
```

The scope sentence "replace all subjects and the environment" is never used
alone; the mapping lines still give every subject its disposition.

## Worked example: two dancers, new cast, new location

Hypothetical **explicit scene_image off** direct-reference example; no result
evidence is attached. The default-on version adds a source-frame-led still
stage with these five refs at Image2..6, then a selected scene at downstream
Image6 while keeping the original video and supplied refs at Image1..5.

Source: 8.0 s, 9:16, 30 fps, one continuous shot with a slow push-in and a
half orbit to the right at about 0:05. Two dancers on a concrete parking-garage
rooftop at dusk. Screen-left: red windbreaker, white sneakers, starts an arm
wave. Screen-right: black hoodie, grey cap, mirrors the wave, then both spin at
about 0:04. No other people. Source audio: a pop track, no dialogue, retained
in the source; `@Video 1` is the original master. Verify audio preservation support.

Targets (all approved, hashed):

| Binding | Element | View |
| --- | --- | --- |
| `@Video 1` | original source master | motion and retained sound |
| `@Image 1` | selected portrait of Mara | front |
| `@Image 2` | selected portrait of Mara | left profile |
| `@Image 3` | selected portrait of Theo | front |
| `@Image 4` | selected portrait of Theo | right profile |
| `@Image 5` | `loc-night-market` | wide establishing view |

Dispositions: screen-left dancer → Mara; screen-right dancer → Theo; rooftop
cars and railings → replaced by the market location. Count: two subjects, five
images; within the recommended range.

```text
[Recast Goal]
Rebuild @Video 1 with a new cast and world. Keep its motion; replace its
appearance.

[Motion Authority]
@Video 1 defines only body motion, pose sequence, screen positions, the slow
push-in, the half orbit to the right, and timing. Use none of its people,
faces, clothing, rooftop, cars, colors, or sky.

[Subject Mapping]
The dancer on the left in the red windbreaker who starts the arm wave becomes
Mara: @Image 1 (front) and @Image 2 (left profile) define Mara's face, braided
hair, build, and cropped olive jacket with wide cargo trousers.
The dancer on the right in the black hoodie and grey cap who mirrors the wave
becomes Theo: @Image 3 (front) and @Image 4 (right profile) define Theo's face,
short curls, build, and cream knit vest over a white shirt.
@Image 5 defines the location: a narrow night market street, wet stone paving,
food stalls on both sides with warm string lights, steam drifting from a
noodle stall, key light from warm lamps screen-left. Use none of the people in
@Image 5.

[Guards]
Mara and Theo each wear only the outfit in their own references; no cap, hood,
or windbreaker appears. Exactly two people appear in every frame; the stalls
are unattended. The output contains only one Mara and only one Theo
throughout. Mara stays screen-left and Theo screen-right until the spin,
and each keeps their own face and outfit through the spin and the orbit. Stall
signs show abstract shapes and color only.

[Style]
The visuals feature warm practical light from the string lights with cool
blue fill from the sky, and reflections on the wet paving.

[Audio]
Preserve the source soundtrack and its timing; change only the requested picture.
```

Parameters for the first ladder rung: default R2V route,
`omni_reference_task_type: auto`, `resolution: 480p`, `ratio: 9:16`,
`duration` set to the full measured source using supported controls,
`draft: true`, `watermark: false` where supported, and verified audio settings
that preserve intent. A partial probe requires explicit approval of its span
and does not authorize shortening audio for delivery. Inspect native sound
unchanged; add market ambience only when explicitly requested.

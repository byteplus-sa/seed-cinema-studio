# Restyle And Motion Visual Reference

Use this same-bundle guide for the two-stage restyle or motion-transfer handoff.
This leaf writes prompts only; the caller prepares and generates authorized
assets. It adds no runtime, sibling execution or production schema.

## Policy

Apply to **restyle and motion-recast (motion transfer)**. Record effective
`scene_image: on|off` in the handoff. An absent choice means **default-on**
(`scene_image: on`). Explicit user **off, words-only or no-image-generation
wins** over defaults and a conflicting brief choice. Otherwise honor a valid
confirmed active brief choice; invalid, null, empty or contradictory choices
remain unresolved. A words-only look description is not itself an opt-out
unless the user restricts image preparation. A **missing user image is not an
opt-out**.

**Default-on is not authorization.** Apply the existing
[generation access](../../../contracts/generation-access.md) scope, without
repeating settled consent. Necessary still preparation may be part of an
already authorized transformation; announce it, respecting explicit exclusions.
Connected tools and approval mode alone authorize nothing. Off returns the
direct-video recipe with only actual supplied/selected references and no still
prompt or pending scene slot. Missing capabilities never imply off.

Character-class swaps retain the separate [scene-image.md](scene-image.md)
recipe and its identity-first order. Outfit, product, prop/object, location
swaps and general edits/VFX do not acquire this recipe.

## Inputs And Lineage

| Still binding | Input | Authority |
| --- | --- | --- |
| Image1 | Actual unmodified full source frame from the original video | Framing, placement, pose, contacts, occlusions and source scene at that moment |
| Image2 onward | Optional supplied references in declared order | Explicit style, identity or scene roles, with named target and exclusions |

Choose a representative decoded full frame, not necessarily frame zero.
Record its measured timestamp, `source_sha256`, `frame_sha256`, `frame_index`,
PTS and `time_base`, original-video relative lineage, dimensions, orientation
and extraction method. A rounded seek request is not measured evidence.
Keep original geometry; no crop, repaint, retouch, composite or recreated
source substitute. A lossless decoded frame is eligible with decoding
documented. Missing frame or evidence stays pending; do not invent inspection.
Boards, panels, animatics, control boards and **board-origin crops are
forbidden** at either stage, regardless of selection or removed labels.

Build one ordered role table; state preserved/excluded features and precedence
for each input. One image per view, not collages. Style never supplies identity
or composition. An identity role maps to one named source subject, not a
reference's pose or background. A scene role supplies only the approved
environment attributes; restyle accepts same-place surfaces, not new geometry.
Reject role conflicts before packaging, not after generating.

With **no supplied reference, the approved brief defines the look**. Restyle
keeps source identity cues and place under the approved medium. Motion transfer
requires explicit per-subject targets, including build, wardrobe and world
when replaced; an incidental target may be defined by approved text. **Never
invent unclear targets** or let the donor define an unspecified replacement.
Required recurring/identity-critical assets remain subject to **canon locks**
and [element identification](../../../contracts/element-identification.md);
frame-only synthesis cannot create or bypass missing required canon.

## Capability Gate

Pin the image stage to **Seedream 5.5**, `dola-seedream-5-5-261028`.
Preserve explicit conflicting image pins and ask for resolution; do not
silently overwrite them. Preserve the selected exact downstream video pin.
Check the **full simultaneous two-stage combination before preparing any
dependent assets or generation**, even when the image stage would work alone.
Use current evidence for exact model, operation, transport and schema revision:

- Image stage: **1 + N ordered images**, actual source-frame Image1 and N
  supplied references, producing one full-scene still in default review.
  Verify **frame-only synthesis** when N = 0; this remains reference-led
  synthesis from an actual frame, not text-only generation or a mask/coordinate
  edit. Resolve image role support, size, count and ratio compatibility.
- Video stage: **one original video plus N + 1 ordered images** simultaneously,
  the N supplied references plus one selected generated still. Verify source
  authority, declared roles, total and per-modality counts, dimensions, full
  fractional duration, audio intent, conditional controls and modality
  constraints. Independently supported inputs do not prove combined support.
  Count every view and the generated still, including in frame-only cases.
- Verify native Draft and promotion separately through
  [execution profiles](../../../contracts/seedance-execution-profiles.md) and
  [draft policy](../../../contracts/draft-promotion.md). Strict image sampling
  or explicit requested counts follow existing policy, not a new batch rule.

Unknown or unsupported combinations remain unresolved before either stage.
Missing Seedream 5.5 availability does not justify another model. **No silent
downgrade or implicit off**, no first-frame/role substitution, dropped refs,
transport switch or paid capability probe. Offer unselected alternatives for
explicit resolution. Direct human inputs add no ACR, KYC or account-access
questions; actual rejections follow the existing
[input contract](../../../contracts/video-to-video-inputs.md#provider-rejections).

## Still Prompts

Return **exactly one full-scene still** as the default intended result, with
model and verified params separate. Existing strict or explicit count overrides
apply per candidate. Fill measured/approved facts only.

### Restyle

Restyle preserves source identities, layout and place while changing the medium.

```text
Restyle Image1, the actual source frame at <measured timestamp>, into
<approved medium and look>. Preserve source identities, layout and place:
<subject inventory and identity cues>, <props>, <background surfaces>.
Image2 onward supply only their declared roles: <one line per supplied ref>.
Style references define medium, palette, line, texture and light quality only;
do not import their people, composition, wardrobe or scenery.
Keep source framing, camera perspective, subject positions, scale, pose,
contacts, occlusions and depth order. Redraw all people, props and surfaces
in the same medium without adding objects or changing the source location.
Honor <canon, wardrobe and source locks>; ignore reference pose/background.
Return a single full-scene image, not a board, collage or cutout.
```

With no supplied refs, omit Image2+ lines; the approved brief supplies style.
Optional identity anchors preserve the same source person in the medium,
never replace them. A conflicting identity anchor requires scope resolution.

### Motion Transfer

Motion uses explicit per-subject target mappings, not a blanket cast replacement.

```text
Rebuild Image1, the actual source frame at <measured timestamp>, as
<approved target cast, world and look>, using explicit per-subject target mappings:
<unique source position/clothing/action> becomes <approved target and role>;
<one disposition per subject and swappable object, per-cut presence>.
Image2 onward supply only their declared roles: <one line per supplied ref>.
Where no ref is supplied, use only <explicit approved text target and world>.
Target anatomy and wardrobe beat donor shape and clothing for each replacement.
Fit the target build into the source staging at uniform apparent scale and
camera distance, adapting joints while keeping contacts and occlusions coherent.
Do not copy donor identity or scenery where replaced; retain only explicitly
kept content. Style refs do not contribute people or composition.
Use <approved scene attributes> without importing reference people or pose.
Preserve framing, placement, gaze direction, contact anchors and depth order.
Exactly <visible count at this moment> targets appear; do not expose hidden
subjects, add copies or enlarge a target into the foreground.
Honor <canon locks and explicit clothing exceptions>.
Return a single full-scene image, not a board, collage or cutout.
```

Text-only targets still require unambiguous mapping and sufficient approved
anatomy/world detail. If target anatomy conflicts with a required contact,
surface it rather than deforming the target or unrelated content.
The frozen pose is staging evidence, not a new choreography.

## Downstream Authority

| Video binding | Input | Authority |
| --- | --- | --- |
| @Video1 | Original video unchanged and hash-bound | Timing, motion, camera, cuts, appearances and contact sequence |
| Supplied references @Image1..N | The same N refs in declared order | Only their approved style/identity/scene attributes and mappings |
| Generated still @ImageN+1 | Selected generated full-scene output | Scene appearance only under brief and supplied-reference locks |

With **no supplied refs, the generated still is @Image1**. The **raw source
frame is not automatically included** in the video inputs. Stage-one Image1
is not stage-two Image1. Never bind the generated still as `first_frame`, an
editing master, mask or motion authority. Do not attach an unselected candidate
or a pending placeholder as a real input. Never use it as a replacement video.

Restyle: source @Video1 wins identity, layout and place; style donors supply
rendering only. Motion: source @Video1 wins timing and motion, not donor identity
or scenery where replaced; mapped target anatomy/wardrobe and approved world
win appearance. In both modes, the approved brief and canonical refs beat
incidental still artifacts. The still cannot freeze movement, gaze, camera or
cuts. Keep audio unchanged by default; no new extraction, mute or post pass.
Use the selected mode's on template with actual destination binding syntax.

## Handoff And Selection

Prompt-only returns **two prompts with a pending scene slot**:
the still prompt with actual-frame Image1 and optional Image2+ role table,
then the video prompt with original @Video1, supplied @Image1..N and
`@ImageN+1: PENDING selected scene still` (or @Image1 when N = 0).
Include exact pins, measured lineage or pending facts, verified params and
both-stage capability gaps. **No uploads, extraction or generation**, file
saving, registration or fabricated path/hash/selection follows from writing.

The **caller owns authorization, review, registration**, submission, recovery,
persistence and selection under [production-policy.md](../../../contracts/production-policy.md).
Reuse its independent review/approval modes, count defaults, immutable
snapshots, task registry and current hash-bound decisions without a new ledger.
Save authorized scene outputs beside their prompt in the owning scene folder,
with task/artifact provenance and actual bytes/output hash. Success enters
review, not selected. Inspect actual still identity/build/wardrobe, mapping,
whole-frame medium, framing, scale, contacts, occlusions, counts and unrelated
content against source, brief and refs. Failed or unselected stills block
downstream use; review depth follows policy, not automatic strict checklists.

**Reuse a matching selected still** only after verifying:
mode, source hash, frame hash, measured timestamp/index/PTS/time base and lineage;
approved brief, mappings, refs and selections, roles and order;
prompt bytes, params, model pin, operation, transport and schema revision;
capability evidence, current output hash and selection/review evidence.
A filename or provider success is insufficient. Recheck current simultaneous
capabilities before dependent use even when the selected still is reusable.

Changes invalidate downstream requests, reviews and decisions that depend on
source/frame, mode, brief, mapping, ref/role/order, prompt, params, model,
execution/capability evidence, output or selection. Retain history and masters;
the caller versions/reconciles dependencies through existing production
mechanisms rather than rewriting old hashes, copying approvals or automatically
regenerating. A changed downstream binding also needs fresh preflight/review.

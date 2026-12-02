# Character Scene Image

Same-bundle preparation guide for [object-swap mode](object-swap.md). This leaf
writes the still and downstream video prompt packages; the caller executes
only separately authorized work under Cinema's existing production contracts.

## Policy

Apply to **character-class object swaps only**. Record the effective
`scene_image: on|off` in the handoff, not as a new workspace-preference field.
An absent choice means **default-on** (`scene_image: on`).
Explicit user off wins over the default and any conflicting brief preference.
Otherwise use the confirmed active brief's choice; ambiguous or invalid values
stay unresolved rather than silently enabling or disabling preparation.
Outfit, product, prop/object and location swaps do not use this character
recipe; clarify requests to apply it to those classes. Motion-recast and restyle
use their separate [visual-reference guide](visual-reference.md), never this
identity-first character recipe.

**Default-on is not authorization.** It prepares two-stage guidance, not a
permission to generate an extra asset. The caller resolves authorization for
the still and dependent video under existing scope. Necessary preparation may
run within an already authorized character transformation; announce it without
repeating settled approvals. Respect explicit no-image-generation restrictions.
`approve_for_me` and connected tools do not themselves authorize generation.
Explicit off returns the direct character-view recipe without a scene-image
stage; missing support must never be treated as an implicit off.

## Inputs And Lineage

Keep stage-one reference order fixed:

| Binding | Required input | Authority |
| --- | --- | --- |
| Image1 | Approved individual character view with current hash and selection | Target identity, hair, body proportions, clothing and accessories |
| Image2 | Actual unmodified source frame from the original video | Original framing, placement, pose, contacts, occlusions, environment and lighting |

Use one clean individual character view, not a multi-view sheet. It must show
the target's required body proportions and clothing; a face-only portrait with
unknown build or wardrobe leaves those inputs unresolved. Do not manufacture
a missing character view or pretend an unselected view is approved.

Choose a representative frame where the named source person and relevant
contacts can be inspected. It need not be the first frame. Record its **measured
timestamp**, `source_sha256`, `frame_sha256`, decoded `frame_index`, PTS and
`time_base`, source-relative file lineage, dimensions and extraction method.
Use the decoded timestamp, not a rounded seek request or an approximate clip
label. Retain the original video and frame; no crop, repaint, retouch, composite,
reframe or replacement of the source. A lossless decoded full frame is eligible;
document decoding/orientation, never silently change source geometry.

Storyboard grids, panels, animatics, blocking/control boards and **board-origin
crops are forbidden** for either input and for the downstream scene slot, even
if approved or cropped to hide labels. A supplied still without verifiable
original-video lineage is not the source frame. Missing inputs, hashes,
selection, measurements or contradictory lineage stay unresolved.

## Capability Gate

Pin stage one to **Seedream 5.5**, exact ID `dola-seedream-5-5-261028`.
Preserve explicit conflicting image model pins and surface the conflict rather
than changing them.
Retain the caller's selected exact downstream video model.
Check the **full simultaneous model/roles/reference-count combination before
any dependent generation**, including before generating a still whose intended
video route cannot yet use it. Bind current evidence to exact model, operation,
transport and schema revision for both stages:

- Seedream: two ordered images (identity Image1 plus source-frame Image2),
  yielding one full-scene still, with supported image sizes and input roles.
  This is full-scene reference-led synthesis, not a mask/coordinate edit whose
  first input would become the editing base. Do not reorder the inputs to fit
  an incompatible operation.
- Video: one original video plus two images simultaneously, with original-source
  editing authority, identity and scene-appearance roles, total/modality counts,
  dimensions, source duration, conditional controls and audio preservation.
  Extra target views follow the reserved scene at Image3 onward; count them all.
  Native Draft and promotion support must be resolved separately under
  Cinema's [draft policy](../../../contracts/draft-promotion.md).
  Individually supported image/video roles do not prove their combination.

Unknown support stays unresolved. Missing Seedream 5.5 availability stays
unresolved; no silent downgrade, role substitution or skip to the off recipe.
Report unavailable or unsupported combinations and offer unselected alternatives
for explicit resolution, not an automatic model or transport change.
No ACR, KYC or access prechecks and no paid capability probes are introduced.
Do not ask about account access for direct human references; use current
operation evidence and report actual provider rejections under the
[input contract](../../../contracts/video-to-video-inputs.md#provider-rejections).

## Still Prompt

Return the pinned model separately from this paste-ready prompt. Fill only
measured or approved facts; mark anything missing as pending:

```text
Generate exactly one still framing <target character> in the original scene.
Image1 defines the approved target identity, hair, body proportions, clothing
and accessories. Ignore Image1's background, pose and studio lighting.
Image2 is the actual unmodified source frame at <measured timestamp> from
<original source lineage>. It defines the original scene and framing.
Replace only <original person, screen position + clothing + action>.
Preserve Image2's camera, placement, pose, contacts, occlusions and unrelated
content: <other people, props, environment, light direction and shadows>.
Keep the same gaze, expression, contact anchors and depth ordering. Exactly one
<target character> occupies the original person's role; do not reveal hidden
body parts or add people.
Target body proportions and clothing win over the source silhouette and outfit.
Fit the target's own build and garments into that pose and placement, preserving
physical contacts and occlusion relationships rather than copying source anatomy.
Use uniform overall scale at the source subject's apparent camera distance.
Do not enlarge the character into the foreground or zoom to showcase them.
Adapt joint positions and outline to target anatomy while contacts stay coherent.
Preserve target garment layers and sleeve coverage under the clothing policy.
Use only <approved target accessories>; remove <unwanted source accessories>.
The target takes the scene's existing lighting and contact shadows.
Return a single full-scene image, not a board, collage or isolated cutout.
```

If the brief explicitly says **keep source clothing**, replace the clothing
precedence and accessory lines with the named source clothing/accessory locks;
the target identity and body proportions still win. Do not silently copy the
source silhouette. If target proportions cannot satisfy a required contact or
occlusion lock, surface that conflict rather than deforming unrelated content.
Keep source framing and ratio; separate only currently verified parameters,
one output still in default review mode, and no invented supported flags or size
values. Existing strict-mode sampling and explicit requested counts still apply.
Prefer an opaque full-scene output at a supported 2K-scale size; a size tier
does not establish returned dimensions or source ratio.

## Downstream Authority

After caller-owned inspection and selection, bind:

| Binding | Input | Authority |
| --- | --- | --- |
| @Video1 | Original source video, unchanged and hash-bound | Sole editing master; authoritative motion, camera, cuts and timing |
| @Image1 | Same approved individual character view | Identity, target body proportions and brief-led clothing |
| @Image2 | Selected generated scene still with its own output hash | Scene appearance only for the replacement in this original scene |

The source frame used as stage-one Image2 is **not** downstream @Image2.
Never promote the generated still to `first_frame`, a mask or an editing master;
it is not a video source or a replacement motion reference. Never attach the
unselected candidate, source-frame slot or a pending placeholder as though it
were a selected scene asset. Ignore incidental still artifacts outside the
replacement; original @Video1 wins those conflicts. The still's frozen pose
cannot override original motion, gaze changes, camera movement or timing.
Identity @Image1 wins over scene @Image2 for identity, proportions and clothing,
subject to the brief's explicit keep-source-clothing exceptions.
Keep original source video and audio unchanged under existing audio intent;
this stage adds no audio processing, extraction or mute.
Use the [enabled character template](swap-templates.md#character-swap).

## Handoff And Selection

**Prompt-only returns a two-stage prompt handoff with a pending scene slot**:

1. Still prompt, exact Seedream pin, ordered Image1/Image2 inputs, source-frame
   lineage or explicit missing-input slots, preservation and clothing precedence,
   and verified parameters or unresolved capability items.
2. Downstream prompt, selected video model, original @Video1, identity @Image1,
   and `@Image2: PENDING selected scene still` with no fabricated path or hash.
   State the dependency on still inspection/selection and the full combination
   gate. No uploads, source-frame extraction, media generation or registration.

The caller owns authorization, review, task registration, execution, persistence
and selection for each authorized stage. Provider success is not selection.
Inspect the actual still against both inputs for identity/build/wardrobe,
camera/placement/pose, contacts, occlusions, count, lighting and unrelated
content before selection. A failed or unselected still leaves video use pending.
No additional variants or retries follow from this default.

Reuse an existing **matching selected scene** instead of requesting a new still
when its source hash, frame hash and measured timestamp, character-view hash
and selection, current brief, clothing policy, exact model, operation, transport,
schema revision, prompt, parameters, roles and ordered inputs match. Verify its
current output hash and selection evidence; a filename or old provider success
alone is insufficient. Recheck current capability evidence before dependent use.

Changes invalidate downstream decisions, requests and supplied reviews that
depend on the old scene binding, including changes to source/frame/timestamp,
target view, brief/clothing, model/operation/transport/schema, role/order,
parameters, still output or selection. Retain history and original assets:
the caller records a new version and reconciles current dependent decisions,
never rewrites old hashes or deletes prior requests, selections or outputs.
Existing production schemas and hash-bound decision mechanisms remain unchanged.

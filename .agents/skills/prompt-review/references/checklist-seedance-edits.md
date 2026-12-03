# Seedance Edits Checklist

Edit, object swap, recast and restyle checks for Seedance 2.5 video-to-video
work, plus the shared video-to-video input items. Apply the universal items in
[the index](review-checklists.md#universal--all-prompts) first.

Resolve the selected model and operation before genre or language. This is a
2.5-based checklist, not family-wide capability evidence; other bindings use
their verified execution profile. Unknown support blocks execution, not writing.

## Seedance 2.5 edit (video-to-video)

Source skill: `seedance-prompt` (editing); legacy edit guidance is bundled here.

Apply the universal items first, then this section. Mark N/A any item
whose feature is absent (no references → skip material mapping).
Block names below are readable conventions, not required headings. Check
the source, requested delta and preservation contract rather than formatting.

### Editing task

1. The edit goal names the source and requested change. Verify the exact
   operation and task-type controls separately; historical 2.5 examples use
   `omni_reference_task_type="edit"`, not a family-wide API guarantee.
2. The source role declares `@Video 1` as the sole editing master and
   lists what it defines (subjects, scene, actions, camera, event order).
3. Target material roles are present when references are used: each `@Image N` mapped to one target, and
   the image's unowned content excluded ("Do not use its background/people").
   Exempt what the target class owns: a character reference owns its person, a
   location reference owns its background. Verify selected view eligibility;
   a crop instruction does not authorize a rejected reference.
4. Edit scope states what changes and the identities, total counts, visible
   counts and positions that must remain unchanged, including occlusions.
5. The preservation contract lists identity/motion/timing/camera/lighting to keep.

### Preservation locks (only where MUST PRESERVE says so)

6. Quantity: preserve total identity separately from visible count and keep
   source entrances, exits and occlusions. Do not expose a hidden subject or
   invent extra copies (`prompt.exact_counts`).
7. Non-reaction (when the subject must not react): "…facial expression, gaze,
   and gestures remain exactly as in @Video 1; only <the changed thing>
   re-animates."
8. Grounding: "…naturally grounded — no cut-out edge, no halo; rim light
   matches the key direction."
9. Face protection (any preserved face): "real human skin with pores and
   catchlights — never waxy, smoothed, or warped."

### Audio / lip-sync

10. New dialogue retains exact approved words, language, variety, delivery and
    speaker. Verify destination syntax and lip-sync support independently.
11. Same-content contract (language swap): target `{}` line is the source line
    translated, no paraphrase/omission.
12. Preserve each unchanged source audio layer and the approved soundtrack.
    Native audio edits require explicit scope and verified controls; tokens
    alone do not establish support. Do not add an unrequested score.

### Camera (only when the edit intentionally re-stages the camera)

13. Preserve coherent requested camera paths when re-staging is in scope;
    flag conflicting directions or unreadable evidence, not move count alone.
    Use semantic cues and add numeric timing only for requested or critical
    synchronization. Expand uncommon terms (orbit: direction + parallax).
    Apply the camera-direction item of the [Seedance 2.5 checklist](checklist-seedance-25.md#shot-plan-and-structure).
14. Camera-move items are N/A when the edit must preserve the source camera.

### Change contract

15. Flag only breakage of MUST PRESERVE or a quality defect in the change
    description — never an item the user explicitly asked to change.

### Object swap (only when one named element is replaced)

Source: `seed-genjutsu` [object-swap mode](../../seed-genjutsu/references/object-swap.md). Audio items 10–12 follow actual scope;
an object swap does not authorize a mute or soundtrack replacement.

16. **Residual original (`swap.residual_original`).** The original object is
    identified by observable descriptors (position, colour, material, who holds
    or wears it) and a positive guard states that it is fully replaced in every
    frame and only the target appears. A missing guard or a vague original
    ("the product") is a MAJOR finding.

17. **Count and Timeline Inheritance (`swap.timeline_inheritance`).** The prompt
    states the target count for the entire video (and per cut when it changes)
    and a `[Timeline Inheritance]` clause: the target inherits every
    appearance, motion, occlusion and exit of the original, including timing,
    duration, path and speed changes. Missing either is MAJOR.

18. **Contact and preservation.** Each grip, mouth contact, occlusion and
    set-down window is listed with its approximate time; unmodified hands,
    faces, accessories and source mouth performance stay under preservation
    locks. A character replacement owns target identity/build/wardrobe, not
    source anatomy or outfit unless explicitly retained. Swapping
    several people or the whole cast belongs to the recast section below.

19. **Video-to-video inputs.** Apply the shared items under
    [Video-to-video inputs](#video-to-video-inputs-swap-recast-restyle).

20. **Character scene-image preparation.** Follow the default-on
    [same-bundle guide](../../seed-genjutsu/references/scene-image.md);
    explicit user off wins; other swap classes do not use this character recipe.
    Restyle/motion use the separate visual-reference item below.
    Stage one pins Seedream 5.5, uses the approved individual view as Image1
    and actual unmodified source frame with measured timestamp/lineage as
    Image2. No boards or board-origin crops. Downstream original `@Video1`
    owns motion/camera/timing, `@Image1` identity, selected generated `@Image2`
    scene appearance only, never `first_frame`, mask or editing master.
    Verify the full simultaneous exact model/roles/reference-count combination
    before dependent generation. Missing inputs, unknown support or Seedream
    availability stay unresolved, not an implicit off or downgrade.
    Prompt-only leaves the scene slot pending; default-on grants no generation
    permission. Check selection/hash freshness and invalidate dependent
    decisions after changes while retaining history. No new audio changes.

---

## Seedance 2.5 recast (motion transfer)

Source: `seed-genjutsu` [motion-recast mode](../../seed-genjutsu/references/motion-recast.md).

Apply the universal items and the [Seedance 2.5 reference items](checklist-seedance-25.md#references)
first, then this section. A recast keeps the source clip's motion, camera path,
framing changes, cuts and timing, and rebuilds cast, wardrobe, product,
location and style from references. Mark N/A any item whose feature is absent
and record why.

### Motion authority

1. **Motion excludes appearance (`recast.motion_authority`).** The prompt limits
   `@Video 1` to motion, pose sequence, screen positions, camera path, framing,
   cuts and timing, and assigns faces, hair, wardrobe, products, location,
   palette and style to declared references or explicit approved target text,
   under canon locks. Target anatomy/wardrobe beat donor shape where replaced.
   A motion video with no appearance
   exclusion reproduces the source look; that is CRITICAL. The operation and
   task type match the recorded mode decision and capability evidence
   (`model.supported_mode`).

2. **Inherit, don't restate.** Only the inherited attributes are named; the
   prompt does not re-describe every source action, which conflicts with the
   motion video (Seedance 2.5 video reference inheritance).

### Subjects and mapping

3. **Every subject has a disposition (`recast.subject_disposition`).** Each
   visible source subject is listed exactly once as mapped (to a reference or
   an explicit approved text target with required canon satisfied),
   removed, or background extra, and the list agrees with the source
   inspection or subject map per cut. An unlisted subject, or an unresolved
   ambiguity carried into the prompt, is CRITICAL.

4. **Unambiguous mapping (`recast.mapping_unambiguous`).** Each mapped subject
   is identified by observable descriptors (screen position, clothing, action)
   and bound to its target's `@Image N` or explicit approved text design,
   e.g. "the person on the left in the red jacket → @Image 2".
   Blanket wording ("replace everyone", "the people", "@Images 1–4
   are the cast") or one reference serving two subjects is CRITICAL. Several
   views of one subject state that the output contains only one of them.
   The shared full-scene still may contain several mapped subjects but is
   scene appearance, not a shared identity anchor
   (`references.ordered_bindings`).

### Guards

5. **Accessory bleed and extra people (`recast.guards`).** Each target wears
   only the wardrobe and accessories in its reference; source glasses,
   jewellery, hats and bags are named where they must not carry over. The
   person count per cut is stated, background extras are given as a count or
   density, and no additional people appear. Missing either guard is MAJOR.

6. **Audio route (`recast.audio_route`).** Preserve source and native sound by
   default with verified operation support. Native audio needs no post route,
   separate preparation or mix evidence. Requested silence, exact-master
   transport and audio edits have explicit scope. Inspect lip sync when relevant.

7. **No overlay text.** No captions, taglines, CTAs, end cards or readable brand
   copy are requested (`video.text_free`). Source on-screen text has a stated
   disposition (removed or replaced by a plain surface); overlay copy is added
   in post.

### Input limits

8. **Reference counts.** Verify hard counts, sizes, combined durations and role
   combinations for the exact model, operation and destination. Exceeding a
   verified hard limit is CRITICAL. Recommendations are not subject-count
   quotas; retain all required mappings and return demonstrated conflicts.
   Splitting and additional generation require authorization.

9. **Video-to-video inputs.** Apply the shared items under
   [Video-to-video inputs](#video-to-video-inputs-swap-recast-restyle).

10. **Scene preparation.** Apply the shared
    [visual-reference preparation](#visual-reference-preparation-restyle-and-motion)
    item below; do not apply the character identity-first binding recipe.

### Video-to-video inputs (swap, recast, restyle)

Shared by the object swap items, the recast section and the restyle section.
Policy: [video-to-video inputs](../../../contracts/video-to-video-inputs.md).

V1. **Audio preservation (`v2v.audio_preservation`).** Keep audio unchanged
    unless the user explicitly requests or approves a change. Do not require
    mute, extraction, audio-disabled generation or a mux. Verify the exact
    operation's support; native generation is not proof of exact recording
    preservation. Unknown support and timing adaptations need resolution.

V2. **Reference roles (`v2v.virtual_portrait_identity` for library assets).**
    Use the direct image or video input accepted by the operation for the
    selected subject, including real people. When the user selects a managed
    asset or the exact operation requires that input form, verify the asset's
    usable status and project, and record its source hash and ordered role.

V3. **Provider response.** Stop and report a rejected request. Preserve its
    input and request ID. Never modify or re-route the input to bypass the block.

---

## Seedance 2.5 restyle

Source: `seed-genjutsu` [restyle mode](../../seed-genjutsu/references/restyle.md).

Apply the universal items, the [Seedance 2.5 reference items](checklist-seedance-25.md#references) and,
for the edit route, Seedance 2.5 edit items 1, 2, 4 and 5. Edit item 3 is
replaced by restyle item 3 (`[Style Reference Role]`, `[Identity Anchors]`);
edit item 9 is N/A because the photoreal face line contradicts drawn and
crafted styles (use it only for a capture look); edit items 10–12 follow actual
audio scope (V1). A restyle keeps the source's subjects,
layout, actions, camera, cuts and timing and changes only the rendering
medium. Mark N/A any item whose feature is absent and record why.

1. **Content preserved (`restyle.content_preserved`).** The prompt pins the
   subject count, observable subject descriptors with identity cues, key props
   and set layout from the content inventory, and keeps poses, camera, cuts and
   timing with `@Video 1`. Introducing, removing or replacing a subject is
   CRITICAL; that request belongs to Object Swap or Motion Transfer.

2. **Medium lock.** One style applies to people, props, set, sky and effects,
   and nothing is left photographic unless the style is a capture look. A
   partial or conflicting style block is MAJOR.

3. **Style-only reference (`restyle.style_reference_only`).** Each style image
   supplies only medium, palette, line, texture and light quality and excludes
   its subjects, layout and characters. A style image without that exclusion
   is MAJOR. Studio, artist or franchise names, or frames from copyrighted
   productions, are CRITICAL.

4. **Identity anchors.** Anchors, when used, are reference views designed in
   the target medium and mapped to a source subject by observable descriptor.
   A photoreal anchor under a drawn or crafted style is MAJOR.

5. **Cadence and text.** Stepped styles state that beat poses still land.
   Source text surfaces become abstract shapes; no lettering is requested.

6. **Route and limits.** The operation matches the recorded route decision and
   exact capability evidence (`model.supported_mode`). An unverified route stays
   provisional; a bounded probe requires explicit authorization, a supported
   submission mechanism, generation scope and acceptance criteria. Denied probes
   remain writing-only. Preserve fractional source duration (for example 12.48 s),
   frame count, cuts and audio tail; do not round, trim, pad or retime without
   approval. Keep ratio/duration unset where the verified edit operation inherits
   them; a reference route uses evidenced controls and source-preserving values.
   Native 480p Draft and an ordinary non-promotable preview are not interchangeable.

7. **Same place.** A restyle keeps the source's place: the background is
   restyled across the whole frame in words or through an optional environment
   image of that same place.
   Naming a different location (a city street becoming a seaside village) is
   MAJOR unless the user asked for one. A scene replacement or style word that
   preserves layout while changing the medium is valid for a words-only
   whole-frame restyle. Missing environment imagery alone is not a finding;
   flag an actual unchanged photographic region or contradicted place lock.
   Keeping positions for the subject and furniture is correct. An intentionally
   preserved photographic background records its scope.

8. **Video-to-video inputs.** Apply the shared items under
   [Video-to-video inputs](#video-to-video-inputs-swap-recast-restyle).

9. **Scene preparation.** Apply the shared visual-reference item below.
   An additional environment donor is optional, not the default generated
   full-scene still. Explicit off/words-only still covers the full frame.

## Visual-reference preparation (restyle and motion)

Source: [visual-reference guide](../../seed-genjutsu/references/visual-reference.md).
Check both prompts under the existing effective review mode, not a new workflow.

1. **Policy and scope.** Default scene_image on for both modes; explicit
   off/words-only/no-image-generation wins, missing user images is not opt-out.
   Off has no still prompt or scene slot. Default-on is not generation consent.
2. **Still binding.** Seedream 5.5 `dola-seedream-5-5-261028`, actual unmodified
   full source-frame Image1 with measured lineage; optional supplied refs
   Image2+ have declared style/identity/scene roles. No boards or board-origin
   crops. No refs uses the approved brief, never invented targets or bypassed
   canon. Preserve explicit model conflicts and downstream pins.
3. **Full combination gate.** Before dependent assets, verify both complete
   combinations with exact model/operation/transport/schema evidence: 1 + N
   still inputs, including frame-only synthesis, then original video plus
   N + 1 images simultaneously. Include conditional/modality limits, full
   duration/audio, native Draft and promotion. Unknown/unsupported support is
   unresolved, not implicit off, first-frame substitution or downgrade.
4. **Authority.** Supplied refs become Image1..N downstream, selected generated
   still ImageN+1 (Image1 if none); raw frame is not automatically included.
   Original video owns timing/motion/camera. Restyle keeps identities/layout/place,
   with style-ref people/composition excluded. Motion uses explicit per-subject
   mappings and target anatomy over donor, excluding replaced donor identities
   and scenery. The still owns appearance only, never first_frame, editing
   master, mask or motion authority.
5. **Selection and freshness.** Prompt-only returns two prompts and pending
   scene, no uploads/extraction/generation. Actual still selection precedes video
   use under existing policy/counts/registry/persistence. Match mode, source,
   frame/lineage, brief/mappings, refs/roles/order, prompt/params/model, execution
   and capability evidence, output hash and selection before reuse. Changes
   invalidate dependent requests/reviews/decisions; retain history.

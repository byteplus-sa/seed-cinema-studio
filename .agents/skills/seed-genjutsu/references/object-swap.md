# Seedance Object Swap

Apply the [shared contract](../SKILL.md#shared-contract) before this mode's
recipes. Return a prompt package; production execution belongs to the caller.

Object Swap changes **one named element** in existing footage and keeps the
rest of the shot as filmed. `@Video 1` is the sole editing master; one or more
reference images define only the target's appearance.

For character-class swaps, follow [scene-image preparation](scene-image.md):
default-on Seedream 5.5 still guidance, with explicit user off taking precedence.
Other swap classes do not use that recipe; restyle and motion transfer have
separate [visual-reference preparation](visual-reference.md). Neither recipe
authorizes uploads or generation.

## Boundary

| Need | Mode or caller route | What survives from the source |
| --- | --- | --- |
| Replace one character, outfit, product, prop, object or the location | this mode | Every pixel outside the swapped element |
| New cast and world doing the same performance | [Motion recast mode](motion-recast.md) | Motion, camera and timing only |
| Same shot redrawn in a new visual medium | [Restyle mode](restyle.md) | Content, layout, motion and camera; the look changes |
| Added creature, effect, weather, relight, or a background rebuild that relights the subjects | `seedance-prompt` general editing | Everything except the edit |

Swap one element class per request. Two unrelated changes run as two sequential
swaps with inspection between them. When most of the frame changes, the job is
a Motion Transfer.

A progressive or partial change inside one new shot (an outfit that changes
only on the part of the body that has crossed a line) is not an edit of kept
footage. It is a pure reference-to-video generation with the stages written by
timestamp and body part; compose with `seedance-pacing-presets`, which words
that pattern.

## Swap classes

| Class | Target reference | Typical scope |
| --- | --- | --- |
| Character | Approved individual character view plus selected in-scene still by default; direct views when explicitly off | One person replaced; others kept |
| Outfit | Garment packshot, flat-lay, mannequin view or supported on-model photo | Transfer only the garment and preserve the source performer's identity |
| Product | Official or authorized packshot | One product, including grip and labels |
| Prop or object | Prop sheet view | One object, including its path and contacts |
| Location | Location sheet or plate | Environment behind kept subjects |

## Input and output contract

Input:

- A source clip inspected per the
  [video-to-video inputs contract](../../../contracts/video-to-video-inputs.md):
  duration, frame rate, ratio, audio streams, cuts and SHA-256.
  Preserve the source soundtrack and any requested audio change in the plan.
- One approved target element with hashes. Use the selected character view or product reference per
  [element identification](../../../contracts/element-identification.md).
- Character scene-image on: an actual unmodified source frame with measured
  timestamp/source lineage for the still stage, then a selected scene still
  for the video stage. Missing inputs or support leave the scene slot pending.
- An optional `subject_map.json` with `status: ready`.
- Verified audio support for the selected operation.

Output: a swap prompt package with ordered `@Video 1`/`@Image N` bindings,
roles and hashes, the five-part contract facts, contact windows, the prompt,
parameters, audio intent, and the test-ladder rung.

## Hard rules

1. **State the five-part contract**: identification, object count, Timeline
   Inheritance, residual-original guard and preservation. Read
   [swap contract](swap-contract.md).
2. **Bind the character view** to identity and keep the source performance.
   With scene-image on, bind the selected still to scene appearance only, never
   `first_frame`, mask or editing master. Target build and clothing win unless
   the brief explicitly keeps source clothing.
3. **Preserve audio unchanged**, per the
   [video-to-video inputs contract](../../../contracts/video-to-video-inputs.md#audio-preservation).
   Native sound needs no mute, extraction or mux; scope any audio edit explicitly.
4. **Reference budget**: prefer 1–5 target images for direct-view swaps, one
   view per image, no collage. Several views of one target state that the
   output contains only one. Character scene-image on uses one identity image
   and one scene still plus the original video; verify the full simultaneous
   model/roles/reference-count combination before either dependent generation.
5. **No baked text.** A label printed on a product is part of the product;
   captions, taglines, CTAs and end cards are added in post.
6. **Test ladder**: follow Cinema's draft and promotion policy with currently
   supported parameters. Propose a contact-window probe for a difficulty in the
   current source or result, with user approval for its selected span. Verify
   native Draft and promotion support for the selected route; an unsupported
   capability stays open for an approved alternative. Re-check final audio and
   picture. Prior runs are not gates.

## Route and parameters

For an authorized edit, the caller selects and verifies the exact model,
operation and transport under Cinema's production policy. This mode only
packages supported parameters; the caller owns submission and recovery.

- `videos`: the source as `@Video 1`, first in order (see the
  [video-to-video inputs contract](../../../contracts/video-to-video-inputs.md)).
- `images`: target views as `reference_image`, in binding order. Character
  scene-image on instead orders the approved identity view then selected scene
  still in verified roles. The still is appearance-only, not a frame control.
- `omni_reference_task_type`: `edit`. Seedance 2.5 does not accept
  `edit_video`. Confirm the accepted value from current capability evidence for
  the case at hand.
- Preserve source ratio and duration; omit those parameters only when the current
  edit schema locks them to the source.
- Audio settings follow requested intent and verified support; `watermark: false`
  where supported, `resolution` per ladder rung.

Resolve the live tool schema and model ID before writing parameters.

Preserve the original source and full timeline. Any trim, padding, rounding or
retiming needs current capability evidence and user approval for that specific
change. Explain alternatives when the selected route cannot accept the source
unchanged. Record approved derivatives, source spans, hashes and audio
consequences; preserve sound outside the authorized change. Measure
returned timing rather than relying on a frame-count recipe. These requirements
take precedence over legacy fixed-duration tolerances in bundled QA examples.

## Procedure

1. **Route check.** One element class changes; everything else is kept.
2. **Source intake.** Inspect and retain the source with its
   audio ([video-to-video inputs](../../../contracts/video-to-video-inputs.md)).
3. **Facts.** Copy descriptors, counts and contact windows from the subject map,
   or inspect the source and record them. Uncertain facts stay open questions.
4. **Target and scene policy.** Confirm the approved element and hash. For a
   character swap, resolve on/off through [scene image](scene-image.md), prepare
   its two-stage package or reuse a matching selected scene. Capability/input
   gaps stay unresolved, not an implicit off. The caller executes and selects.
5. **Prompt.** Fill the matching on/off character or other class template in
   [swap templates](swap-templates.md).
6. **Package.** Return bindings, facts, prompt, parameters, audio route and rung
   to the caller for prompt-review and submission.
7. **QA and audio.** Run [swap QA](swap-qa.md) on the actual output
   and check sync. Native audio is sufficient unchanged.

The canonical 2.5 edit blocks and face-protection lines come from
`seedance-prompt`; keep a source subject map in the project notes. These are
composition hints; this leaf does not load sibling skills.

## Submission boundary and failure behavior

The caller owns production authorization, request preflight, hash-bound prompt
review, the task registry and submission. This leaf never submits, polls or
deletes tasks. Unselected target views or open
contact-window questions remain open items in the package.

A provider rejection follows the rejection rule in the
[video-to-video inputs contract](../../../contracts/video-to-video-inputs.md#provider-rejections).
When a take fails QA, record the locked decisions, the one requested delta and
the observed failure, then change only one of wording, reference or route per
retry.

## Checklist

- [ ] One element class changes; recast and restyle requests routed elsewhere
- [ ] Source inspected and hashed
- [ ] Original timeline preserved; adaptations have current evidence, user
      approval and separate derivative records
- [ ] Source bound as `@Video 1`; verified audio behavior preserves requested intent
- [ ] Original identified by observable descriptors and first appearance;
      hands named by anatomy and frame side ("her right hand, frame-left")
- [ ] Object count stated for the whole video and per cut when it changes
- [ ] Timeline Inheritance clause present
- [ ] Residual-original guard phrased positively
- [ ] Contact and occlusion windows listed with approximate times
- [ ] Preservation list names faces, accessories, hands, camera and lighting
- [ ] Selected character target bound to the intended image role
- [ ] Character scene-image policy explicit; on uses the two-stage handoff,
      measured original-frame lineage and full-combination gate, off uses direct views
- [ ] Scene still selected and hash-bound or pending, never `first_frame`,
      mask or editing master; target build/clothing precedence recorded
- [ ] Target reference states what to ignore in the image
- [ ] Direct-view recommendation or enabled identity/scene roles recorded;
      actual simultaneous reference counts and support verified
- [ ] Any audio edit explicitly scoped; no default post pass
- [ ] Ladder rung stated

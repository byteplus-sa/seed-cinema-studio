# Seedance Motion Recast

Apply the [shared contract](../SKILL.md#shared-contract) before this mode's
recipes. Return a prompt package; production execution belongs to the caller.

Motion Transfer rebuilds everything a viewer sees and keeps only how it moves.
The source clip supplies body motion, pose sequence, screen positions, camera
path, framing changes, hard cuts and timing. Supplied references and explicit
approved target mappings supply the new cast, wardrobe, world and style.
Target anatomy beats donor anatomy; retain contacts, placement and timing
without copying donor identity or scenery where replaced.

Use default-on `scene_image: on` through
[visual-reference guidance](visual-reference.md): actual full source frame,
optional supplied refs, Seedream 5.5 still, then original video plus supplied
refs and selected generated still. Explicit off, words-only or
no-image-generation wins; a missing user image is not opt-out. Frame-only
synthesis needs explicit approved per-subject targets and satisfied canon,
not invented replacements. The caller generates and selects; this leaf writes.

## Boundary

| Need | Mode or caller route | Source pixels |
| --- | --- | --- |
| Rebuild cast, world and look around the same performance | this mode | Discarded; only motion and timing survive |
| Replace one character, outfit, product, prop or location | [Object swap mode](object-swap.md) | Preserved outside the swapped element |
| Redraw the same cast and place in a new medium | [Restyle mode](restyle.md) | Content kept; rendering replaced |
| Add effects, weather or relight | `seedance-prompt` general editing | Preserved outside the edit scope |

If the user wants to keep the original people, faces or location and change
only one thing, route to Object Swap. If they want the same people in a new
medium, route to Restyle. If they want new people in a new place doing exactly
what the source people did, stay here.

## Input and output contract

Input:

- A source clip inspected per the
  [video-to-video inputs contract](../../../contracts/video-to-video-inputs.md)
  (duration, fps, aspect ratio, audio presence, cuts, SHA-256), retaining its source audio.
- Either a `subject_map.json` from a separate subject-mapping step, or the
  agent's own inspection of the source (see
  [multi-subject mapping](multi-subject-mapping.md)). Use a subject
  map only when its `status` is `ready`; open ambiguities block prompt writing.
- Target elements from supplied direct references or selected approved assets,
  with available hashes and one image per view. Use real-person references
  directly in supported roles without asking about account access; managed
  sheets and library assets are optional unless selected or operation-required.
- The requested style (a named preset or free text) and audio intent.
- Scene image on: actual unmodified full source frame with measured lineage.
  Optional supplied refs have explicit style/identity/scene roles. Without
  supplied refs, approved text may define incidental targets and world; required
  canon locks still apply and unclear target identities remain unresolved.

Output: a recast prompt package containing the ordered `@Video`/`@Image`
bindings with roles and hashes, the disposition table for every source subject,
two prompts and a pending selected-scene slot when on (one direct-video prompt
when explicitly off), the selected route and parameters, both-stage combination
check, any explicitly requested audio change and the test-ladder rung.

## Source timing

Preserve the full measured source: fractional duration, frame count, fps,
decoded timestamps, cuts, playback speed, the final word and audio tails.
Preserve the original picture and sound; no mute or extraction is required.
Prepare only explicitly requested or approved derivatives.

Missing or malformed timing measurements stop an execution-ready package.
Never guess duration, round a supplied value, or invent inspection evidence;
return an unresolved handoff requesting valid measurements.

A timing adaptation requires a specific current provider requirement for the
selected model, operation and transport, plus explicit derivative adaptation
approval from the user after explaining alternatives and timing/audio effects.
`approve_for_me` does not supply that approval. Empirical stability advice,
prior-run tolerances and creative selection do not establish a requirement.

Denied or missing adaptation approval leaves the original unchanged: no
derivative is prepared and no incompatible request is recommended for
submission. Offer unselected source-preserving alternatives or a handoff.

For an approved derivative, record source SHA-256, derivative SHA-256, the
exact window, command, timing delta and audio consequences. Keep source and
derivative measurements separate and preserve audio outside the approved
change. Never overwrite the original or extend the approved scope.

No automatic 8n+1 frame recipe or whole-second rounding is permitted. Do not
trim, pad or retime to satisfy a preferred length. Check current input limits;
a suggested split is not an approved split.

These timing rules govern referenced recipes: examples, repair suggestions
and old ladders do not authorize adaptations or extra probes. If a reference
conflicts, preserve the full measured timeline and the approval gates above.

An output mismatch remains unresolved after measuring picture, source audio,
timestamps, cut boundaries and playback speed and inspecting opening/ending
sync. Never hide it with `-shortest`, padding or truncation. Retain the masters,
report lost frames, the final word or sound tails, and obtain the same
requirement evidence and specific approval before a corrective adaptation.

An optional partial probe is a needs-based proposal for a bounded uncertainty,
requiring explicit approval of its window and additional generation scope.
It is not delivery and never changes the full source target. Record its span
and hashes separately; a passing probe cannot replace the full-duration native
Draft or approve untested opening/ending content.

Every new Seedance 2.5 generation uses explicit `resolution: "480p"` and boolean
`draft: true` in every review mode, including an approved probe. Missing native
Draft controls stop the package until capability or transport conflicts are
resolved; never drop `draft` or substitute plain 480p. Review and select the
full-duration native Draft before supported promotion by `draft_task_id`.

## Hard rules

1. **Every visible source subject gets a disposition**: mapped to an explicit target
   from a reference or approved text within canon constraints,
   removed, or kept as a background extra. Never write "replace everyone" or
   any wording that leaves the model to guess who becomes whom.
2. **Preserve supplied references and selected asset locks.** Record current
   SHA-256 when available; missing evidence stays open in a writing-only handoff.
   Use separate images per view, never collages or turnaround strips.
3. **Bind supplied refs in declared request order.** Append the selected
   generated scene at ImageN+1, or Image1 with no supplied refs, never the raw
   frame by default. Character views own mapped identity/build/wardrobe, style
   refs own no people/composition, scene refs own only approved world attributes.
   The still owns appearance only, not motion or a first-frame control.
   Brands and products follow
   [element identification](../../../contracts/element-identification.md).
4. **Rejections are diagnosed, not routed around**, per the contract's
   [rejection rule](../../../contracts/video-to-video-inputs.md#provider-rejections).
5. **Check current reference limits** for the exact model, operation and
   transport. Historical ranges in [multi-subject mapping](multi-subject-mapping.md)
   are planning advice, not support evidence or mandatory source lengths.
   Propose any count or timing change without applying it.
6. **No baked text.** Keep generated footage free of captions, taglines, CTAs,
   end cards and legible signage copy; add text in post.
7. **Preserve audio by default.** Native sound needs no mute, extraction or mux.
   Verify current operation support and scope any requested audio changes in
   [audio and lip-sync](audio-and-lipsync.md).
8. **Native Draft first**: use the full measured source span with explicit
   `resolution: "480p"` and boolean `draft: true` in every review mode.
   An extra key-beat probe is optional, needs-based and explicitly approved;
   it does not replace full-duration QA or authorize shortening delivery.
   Promote the selected draft with supported `draft_task_id` output settings.
   Missing native Draft controls remain unresolved; no plain-480p fallback.

## Mode selection

The default route binds supplied refs plus the selected generated full-scene
still as images and the original source as motion authority. Explicit off
retains the direct-video recipe. Evaluate multi-subject, location-image and moving-camera
cases in the full-duration native Draft and record the result. Do not infer
route verification from another run or require an extra partial probe.

- **Default route: multimodal R2V.** Bind the source as
  `@Video 1` with role `reference_video`, stated as a motion-only reference.
  Bind supplied refs in declared roles and the selected still as appearance-only
  `reference_image` when supported. Set `omni_reference_task_type` to `auto`,
  `ratio` to the source ratio and supported audio settings to preserve intent. Set `duration`
  to the full measured fractional source length only when the selected
  operation and transport accept it. Unsupported or unknown fractional
  duration support leaves an unresolved handoff, not a rounded request.
  Offer an unselected source-preserving edit route or a specifically approved
  derivative after checking current requirements; never silently switch routes.
  Measure returned picture and audio without assuming a mux is needed.
- **Fallback plan B: full-frame edit.** If the output keeps the source's
  people, clothing or location, propose the edit task type the live tool
  accepts for the selected exact model, with caller authorization before any
  route change or additional generation. Write the edit variant in
  [recast grammar](recast-grammar.md#plan-b-full-frame-edit-variant).
  Its scope sentence is "replace all subjects and the environment", always
  followed by the per-subject mapping. Edit mode locks duration and aspect
  ratio to the source and prefers 1–5 reference images.
- An explicit `reference` task type is a needs-based alternative only when
  recorded capability evidence confirms it and the caller authorizes that
  additional test. Do not mandate a second test before plan B.

Resolve the live tool's accepted parameters and model ID before writing
parameters; do not assume a `seed` parameter exists. Check the extension operation’s input support before extending a recast take.

## Procedure and reference loading

1. **Route check.** Confirm the request is a recast, not a region edit.
2. **Gates and intake.** Measure source timing and keep
   the full-span source with its audio without tail loss.
   Any adaptation follows [Source timing](#source-timing).
3. **Source analysis.** Load the subject map, or inspect the source yourself.
   Build the disposition table and per-cut presence.
   Read [multi-subject mapping](multi-subject-mapping.md).
4. **Scene policy and reference budget.** Apply
   [visual reference](visual-reference.md); count all supplied views plus the
   generated still. Check both complete combinations before dependent assets,
   including frame-only synthesis. Reuse only a matching selected still.
   Warn or propose a split per rule 5 without changing the source.
5. **Prompts.** Prepare the still prompt and on video template, or explicit off
   direct-video template, in
   [recast grammar](recast-grammar.md). Add guards from
   [guards and failures](guards-and-failures.md), a look from
   [style presets](style-presets.md), and the audio intent from
   [audio and lip-sync](audio-and-lipsync.md).
6. **Package.** Return bindings, dispositions, prompts, pending or selected
   still, route, parameters and ladder rung to the caller for mode-aware review
   and separately authorized execution.
7. **QA after generation.** Apply the QA checks in
   [guards and failures](guards-and-failures.md), retain native audio
   unchanged unless editing was requested, and run the lip-sync checks when
   someone speaks on screen. Inspect the full span, including final words,
   audio tails and cut boundaries, before selection or promotion.

Load only the references the request needs. A stylized medium such as
claymation or toy miniature is described in the prompt; the six-part formula and
reference syntax stay with `seedance-prompt`. Keep a shared subject map in the
project notes.
These are composition hints; this leaf does not load sibling skills.

## Submission boundary and failure behavior

The caller owns production authorization, the exact request preflight, the
hash-bound prompt review, the task registry and submission. This leaf returns a
prompt package and never submits, polls or deletes tasks. Missing gates,
unapproved references, unresolved subject-map ambiguities or an unconfirmed
route remain open items in the package; a draft or technical success does not
establish approval. A provider rejection is evidence to diagnose (rule 4).

When the output fails QA, record the locked decisions, the one requested delta
and the observed failure, then change only one of prompt wording, reference
bundle or route per retry.

## Checklist

- [ ] Request is a recast; single-element swaps and same-cast restyles routed
      to [Object swap mode](object-swap.md) and [Restyle mode](restyle.md)
- [ ] Full fractional source timing inspected: duration, fps, frame count,
      timestamps, ratio, audio, cuts, SHA-256; final word and tails kept
- [ ] Any timing derivative has current requirement evidence, explicit user
      adaptation approval, separate span/hashes, timing delta and audio effects
- [ ] Source bound as `@Video 1`; audio preserved with capability-verified handling
- [ ] Scene policy resolved; full source-frame Image1 then optional refs at
      Image2+ for Seedream, supplied refs then generated still for Seedance
- [ ] Full both-stage combinations checked before dependent assets, including
      no-ref frame-only; unresolved support never becomes implicit off
- [ ] Each character reference has a selected view and role
- [ ] Subject map ambiguities resolved, or own inspection covers every cut
- [ ] Every visible source subject and swappable object has a disposition
- [ ] Each mapped subject has an observable descriptor (position, clothing, action)
- [ ] Supplied references and selected asset locks retained; available hashes,
      one image per view, ordered and role-bound
- [ ] Reference count within recommended range, or warning and split proposed
- [ ] Motion Authority names what `@Video 1` supplies and excludes its appearance
- [ ] Guards: exact people count, target anatomy/wardrobe from approved refs or
      brief over donor, no residual donor identity/scenery where replaced
- [ ] Style block present; no overlay text, captions or legible signage requested
- [ ] Any audio edit explicitly scoped, with lip-sync QA when someone speaks on screen
- [ ] Full-duration native Draft first; any extra partial probe is optional
      and explicitly approved, recorded separately and not delivery
- [ ] Audio timing inspected; no automatic mux, padding, truncation or `-shortest`

# Seedance Restyle

Apply the [shared contract](../SKILL.md#shared-contract) before this mode's
recipes. Return a prompt package; production execution belongs to the caller.

Restyle redraws every frame in a new medium. The same people do the same things
in the same place with the same camera; only the way the world is rendered
changes.

Prepare default-on `scene_image: on` through
[visual-reference guidance](visual-reference.md): actual full source frame,
optional supplied refs, Seedream 5.5 still, then original video plus supplied
refs and selected generated still. Explicit off, words-only or
no-image-generation wins; a missing user image is not opt-out. The caller
owns preparation, generation and selection, not this leaf.

## Boundary

| Need | Mode or caller route | What survives from the source |
| --- | --- | --- |
| Same shot in a new visual medium | this mode | Content, layout, identity cues, motion, camera, cuts, timing |
| New cast or world doing the same performance | [Motion recast mode](motion-recast.md) | Motion, camera and timing only |
| One element replaced | [Object swap mode](object-swap.md) | Every pixel outside the element |
| Grade, relight, weather or effects on the original look | `seedance-prompt` general editing | The photographed medium |

When the style should also change who appears (for example, the restyled
figures should not depict the source people), map them to selected character references: that is a Motion Transfer.

## Input and output contract

Input:

- A source clip inspected per the
  [video-to-video inputs contract](../../../contracts/video-to-video-inputs.md).
- The source soundtrack and any explicitly requested audio change.
- One approved style: brief text, a catalog ID from the [style catalog](style-catalog.md),
  or supplied custom style images (one to three is planning advice, not a limit).
- Scene image on: actual unmodified full source frame and measured lineage,
  plus any supplied refs with style/identity/scene roles. No supplied ref is
  required when the approved brief defines the look and canon is satisfied.
- Optional identity anchors: selected views of recurring
  characters, designed in the target style.
- Verified audio support for the selected operation.

Output: a restyle package with ordered bindings, roles and hashes, the content
inventory, style block, two prompts and a pending selected-scene slot when on
(one direct-video prompt when explicitly off), route and parameters, audio
intent, both-stage capability gaps and the test-ladder rung.

## Hard rules

1. **The performance stays; the medium changes.** Keep the subject count, their
   screen positions, actions, props, the furniture they use and identity cues
   (hair shape, wardrobe colours, silhouettes). The background keeps its place
   and geometry while taking the requested medium. Read
   [restyle grammar](restyle-grammar.md).
2. **One style per take, applied to everything.** People, props, set, sky and
   effects share one medium lock. Blends happen only on request.
3. **A style reference supplies style only**: medium, palette, line, texture
   and light quality. Never its subjects, layout or characters.
4. **No studio, artist or franchise names**, and no frames from copyrighted
   productions as style references. Copyright IP enters only as an authorized
   Copyright Library asset.
5. **Use identity anchors designed in the target medium.** A photoreal sheet under a drawn style
   leaks photoreal skin.
6. **Preserve audio by default**, per the
   [video-to-video inputs contract](../../../contracts/video-to-video-inputs.md#audio-preservation).
   Native sound needs no mute, extraction or mux; scope any audio edit explicitly.
7. **No baked text.** Source signage becomes abstract shapes in the style;
   captions and copy are added in post.
8. **Test ladder**: follow Cinema's draft and promotion policy with currently
   supported parameters. Propose a short probe only for a difficulty identified
   in the current source or result, with user approval for its selected span.
   Verify native Draft and promotion support for the selected route; an
   unsupported capability stays open for an approved alternative. Prior runs
   do not gate a new case.
9. **Keep the same place.** A restyle changes how the background looks, never
   where the scene is: a city street stays a city street, with the same kind of
   buildings, furniture and plants. Never name a different location unless the
   user asks for one. Select an environment image only when the current brief,
   input or observed failure warrants it (see Environment image).

## Routes

- **Route A (when supported): edit.** Use `omni_reference_task_type: edit`
  with `@Video 1` as editing master. Preserve source content, ratio and timing;
  describe subjects, props and background surfaces in the requested medium.
  Explicit words-only/off omits generated imagery while still covering the
  entire frame; otherwise the selected full-scene still is included by default.
- **Route B (when supported): reference.** Use the currently accepted task type
  with `@Video 1` authoritative for content, motion, timing and camera.
  Select this alternative from the current brief or reviewed failure, not a
  prior probe. Neither route guarantees exact duration or medium coverage.

Preserve the original source and full timeline. Verify current route constraints
before setting duration or preparing media. Any trim, padding, rounding or
retiming needs current capability evidence and user approval for that specific
change. Record approved derivatives, source spans, hashes and audio consequences;
preserve sound outside the authorized change. Measure returned timing
rather than relying on a frame-count recipe.

Bind the selected source as `@Video 1` (see the
[video-to-video inputs contract](../../../contracts/video-to-video-inputs.md)).
Bind supplied refs as `@Image1..N` in declared order, then the selected generated
scene as `@ImageN+1` (`@Image1` when none were supplied). Do not automatically
bind the raw frame downstream. For explicit off, omit the generated scene.
Resolve the full simultaneous two-stage combination before dependent assets,
including frame-only synthesis, under [visual reference](visual-reference.md).

### Environment image

An additional environment donor is optional supplied guidance for the same
place's surfaces, palette and texture. It is distinct from the default-on
generated full-scene still, which includes source people and layout, not an
empty environment plate. A donor never overrides source geometry.

1. Name the background surfaces needing medium guidance in the prompt.
2. Declare the supplied scene role if present; missing uploads do not opt out
   of default frame-led synthesis or independently authorize it. Apply the
   existing generation scope through the caller.
3. Inspect and approve the selected image, record its hash, and exclude its
   people and extra props in the Environment Reference Role.
4. Keep source geometry, layout, camera parallax and timing authoritative.
   Reject conflicting references rather than accepting an unintended new place.

**Honor words-only requests.** Include the background in the requested restyle
without inventing an image binding or reducing the task to subject-only. If a
current draft leaves surfaces photographic, report those surfaces and offer a
scoped wording or supported-route repair. The explicit off remains off. Do not use
one medium's prior test as proof of another medium's limitations or as a gate.

When adapting bundled examples, these input-dependent rules take precedence
over legacy environment-image requirements, one-run evidence and fixed timing
claims. Omit absent supplied roles, not the default-on scene slot, and keep the
source layout authoritative.

## Procedure

1. **Route check.** The request changes the look, not the cast or one element.
2. **Source intake.** Inspect and retain the source with its audio.
3. **Content inventory.** List subjects with observable descriptors, key
   props, set layout, cuts, fast-motion windows and on-screen text.
4. **Style.** Pick a catalog entry or write a custom recipe from the user's
   style images; confirm the cadence note for stop-motion styles.
   Declare each supplied reference role without importing its people or layout.
5. **Anchors.** For recurring characters, select medium-matched views.
6. **Scene policy and prompts.** Apply [visual reference](visual-reference.md),
   check both complete input combinations, and prepare its still prompt plus
   the on template in [restyle grammar](restyle-grammar.md), or the direct off
   template. Reuse only a matching selected still; unresolved inputs stay pending.
7. **Package** for mode-aware review and authorized execution by the caller.
8. **QA and audio.** Run [restyle QA](restyle-qa.md) on the actual
   output. Native audio is sufficient unchanged.

The local [style presets](style-presets.md) share vocabulary with this catalog.
Use them only when relevant to the requested look; no sibling skill is required.

## Submission boundary and failure behavior

The caller owns production authorization, request preflight, hash-bound prompt
review, the task registry and submission. This leaf never submits, polls or
deletes tasks. An unverified route or an unapproved style
reference stays an open item. A provider rejection follows the rejection rule
in the
[video-to-video inputs contract](../../../contracts/video-to-video-inputs.md#provider-rejections).

## Checklist

- [ ] Request changes the medium and keeps the place; cast or element changes
      routed elsewhere
- [ ] Source inspected and hashed
- [ ] Scene policy resolved; frame-led two-stage prompts and pending/selected
      still when on, explicit off/words-only/no-generation honored
- [ ] Both full combinations verified before dependent assets, including
      frame-only; supplied refs first and selected still last downstream
- [ ] Source bound as `@Video 1`; audio preserved with capability-verified handling
- [ ] Content inventory covers every subject, key prop, cut and text surface
- [ ] Background takes the medium; supplied donors and generated scene have
      declared roles, source place/geometry preserved and current selections
- [ ] Original timeline preserved; adaptations have current evidence, user
      approval and separate derivative records
- [ ] One style with a medium lock that names people, props, set and effects
- [ ] Style image role limited to medium, palette, line, texture and light
- [ ] No studio, artist or franchise names
- [ ] Identity anchors are medium-matched views, when used
- [ ] Stop-motion cadence note present when the style steps motion
- [ ] Source text disposition stated; no new copy requested
- [ ] Verified route and ladder rung stated; any probe addresses a current need
- [ ] Any audio edit explicitly scoped; no default post pass

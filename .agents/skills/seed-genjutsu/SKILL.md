---
name: seed-genjutsu
description: Write source-video swap, motion-transfer or restyle prompts with default-on scene-image preparation for characters, motion and restyle. Not for general edits, character creation or execution.
---

# Seed Genjutsu

Return a source-preserving transformation prompt package. Choose one mode from
the requested change, then read its local guide and only the references needed
for that case. These are modes of one leaf, not calls to other skills.

## Modes

| Requested change | Mode guide | Source authority |
| --- | --- | --- |
| Replace one character, outfit, product, prop or location | [Object swap](references/object-swap.md) | Everything outside the named element stays as filmed |
| Rebuild cast and world around the same performance | [Motion recast](references/motion-recast.md) | Motion, positions, camera, cuts and timing, not source appearance |
| Redraw the same people and place in another medium | [Restyle](references/restyle.md) | Content, identity cues, layout, performance, camera, cuts and timing |

For multiple independent element changes, explain sequential swaps with review
between them versus a recast. Do not silently broaden a one-element edit.
General edits, relighting, effects, extensions and new shots remain with
`seedance-prompt`; this bundle adds no VFX pipeline or standalone subject mapper.
A progressive transformation inside a new shot is new-shot direction, not an
edit of kept footage. A reusable adaptation workflow remains `template-factory`.
Character creation remains `seedream-character-sheet`; portrait preparation and
managed asset handling remain `seedance-virtual-portrait`. These are routing
hints for the caller, not sibling skills to load or invoke here.

Prepare the **default-on Seedream 5.5 scene-image stage** for character-class
object swaps using [scene-image guidance](references/scene-image.md), and for
restyle and motion transfer using [visual reference](references/visual-reference.md).
The recipes have different input order: character identity then source frame
versus full source frame then optional supplied refs. Explicit off, words-only
or no-image-generation wins; a missing user image is not opt-out. Other swap
classes and general edits/VFX do not acquire this recipe. This prepares
references, not canon or generation authorization. Prompt-only returns two
prompts with a pending selected-scene slot, without uploads or generation;
the caller owns any authorized execution.

## Shared Contract

- Follow the current brief, source locks and selected exact model. Preserve
  brief-led direction; presets and example block headings are optional
  vocabulary, not required aesthetic or performance formulas. Preservation-only
  edits inherit performance and do not require a new acting plan.
- Apply [generation access](../../contracts/generation-access.md) and
  [production policy](../../contracts/production-policy.md). A writing-only
  handoff needs no credentials, Studio initialization, asset generation or
  production registration. Label missing measurements and capability evidence;
  do not invent inspection, hashes or execution-ready values.
- Follow [video-to-video inputs](../../contracts/video-to-video-inputs.md).
  Use supplied direct references of real people in supported roles without
  asking about account access. Managed assets are optional unless selected or
  required by the exact operation. Report provider rejections and preserve the
  rejected input; never alter or reroute it to bypass the decision.
- Preserve the full measured fractional timeline, cuts, source masters, final
  words and independent audio tails. No automatic trim, rounding, padding,
  retiming, mute, extraction or mux. Any necessary adaptation needs current
  requirement evidence and specific user approval, with separate source and
  derivative hashes, spans and audio consequences.
- Verify parameters, reference roles and limits for the exact model, operation
  and transport. Historical 2.5 recipes are authoring examples, not current
  support evidence. Keep unknown support unresolved; never switch models or
  transports automatically. Recommended reference counts are not hard limits.
- Follow Cinema's [draft and promotion](../../contracts/draft-promotion.md) and
  [execution profiles](../../contracts/seedance-execution-profiles.md).
  Exact standard 2.5 and Premium require native `resolution: "480p"` and
  boolean `draft: true` in every review mode. Verify other profiles separately. Plain 480p is not a
  native Draft. Partial probes are optional, need a current uncertainty and
  explicit approval of the span and extra generation, and never replace
  full-duration QA. Unsupported mechanics stay open for an approved alternative.
- Preserve native audio unchanged by default; exact recording preservation
  requires verified support. Audio edits and post transport need explicit scope.
  Keep overlay text in post. Inspect actual picture and sound before reporting
  QA; provider success is not approval.

Repository contracts and this shared contract govern every mode and bundled
recipe, including older repair suggestions. An example never authorizes an
extra probe, generated reference, source adaptation or post-processing pass.

## Focused References

| Need | Read after the selected mode guide |
| --- | --- |
| Swap facts and class-specific wording | [Five-part contract](references/swap-contract.md), [templates](references/swap-templates.md) |
| Character swap scene preparation, capability gate and two-stage handoff | [Scene image](references/scene-image.md) |
| Restyle/motion frame-led still, optional refs, authority and reuse | [Visual reference](references/visual-reference.md) |
| Swap output review | [Swap QA](references/swap-qa.md) |
| Recast source inventory and dispositions | [Multi-subject mapping](references/multi-subject-mapping.md) |
| Recast wording and appearance leakage | [Grammar](references/recast-grammar.md), [guards and failures](references/guards-and-failures.md) |
| Recast look or audio detail | [Style presets](references/style-presets.md), [audio and lip-sync](references/audio-and-lipsync.md) |
| Restyle wording, optional images and same-place authority | [Restyle grammar](references/restyle-grammar.md) |
| Restyle medium or output review | [Style catalog](references/style-catalog.md), [Restyle QA](references/restyle-qa.md) |

## Handoff

Return the selected mode and requested delta; source facts and unresolved
questions; ordered bindings with roles and available hashes; preservation
locks; mode-specific counts, contact windows, dispositions or content inventory;
paste-ready prompt (two prompts and a pending scene slot when scene_image is on);
separate verified parameters; audio intent; applicable
draft rung and QA checks. Keep a supplied subject map hash-bound and resolve
ambiguous mappings before an execution-ready package.

The caller owns production authorization, mode-aware review, the task registry,
submission, recovery, persistence, selection, promotion and delivery. This leaf
never submits, polls or deletes tasks and never approves a production take.
On a failed output, record the locked decisions, requested delta and observed
defect, then propose one scoped wording, reference or route change per retry.

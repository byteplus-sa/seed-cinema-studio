---
name: micro-drama
description: >-
  Orchestrate short-form episodic drama from an approved script or premise.
  Support the requested market, language, pacing and ending, with optional serial
  recipes, Studio review and delivery. Use for micro-drama episodes and series.
---

# Micro-Drama

Use this orchestrator only for explicit micro-drama or an existing selected
micro-drama workflow. Preserve the approved structure, runtime, aspect,
casting, ending and cards. The conventional vertical serial is optional.

- **Story, plan or prompt only.** Answer in chat without Studio setup or
  provider work. Reuse supplied material and return only the requested scope.
- **Production.** Apply [generation access](../../contracts/generation-access.md)
  before setup. Initialize new briefs from confirmed
  [workspace preferences](../../contracts/workspace-preferences.md). Preserve
  active brief choices. In `approve_for_me`, continue through inspected,
  recorded decisions within scope. In `ask_for_approval`, show each creative
  recommendation and wait before dependent work. Never repeat settled choices.
- **Resume.** Resolve the selected unit and reconcile pending provider tasks
  from `task_ids.json` before any new submission, even in prompt-only mode.

Resolve `review_mode` separately from `approval_mode`. Missing is `default`;
invalid fails. Default uses minimal inline preflight and final-output sanity,
one image unless requested otherwise, and no full prompt-review report/checklist
unless required checks apply. Native Seedance 2.5 Draft-first and applicable
performance checks remain required in both modes. Strict retains
the full workflow below. Explicit required rules need matching truthful reports
in either mode; supplied stale/failing reports block. Keep minimal hash-bound
sanity records for selections and locks, never fabricated listening or approval.

## Inputs and outputs

Input: optionally a market card (user-defined, free-form; see
[market card](references/market-card.md); never assume one), a premise or formula, the episode count, and any
locked dialogue, cast or approval mode. Use an approved script directly. For story development, `microdrama-story-formats` supports any market. A market writer can help with requested local dialogue. [Episode structure](references/episode-structure.md) offers an optional serial recipe.

Deliver the episode master at the project’s selected dimensions with its Studio records, any requested subtitle languages and unresolved defects. A batch may include a portfolio and episode showreel.

For manifest-backed productions, episodes are the selected units of the existing
project, not new projects or legacy scene folders. Resolve `production.json`
first and use `units/<unit>/studio/` with `--unit ID` on unit operations.
Multiple units require explicit selection before editing; invalid manifests
fail closed. Without a manifest, retain the existing root Studio layout.
Candidate validation does not authorize activation or migration.

## Workflow

1. **Brief.** Write new shared micro-drama briefs with `profile_revision: 2`. Select cast, locations, pacing, ending and exact dialogue from the story. Add `episode_recipe: serial` only for the selected conventional serial recipe. An existing unversioned production retains revision 1. Record locked lines and any selected recipe in [episode structure](references/episode-structure.md).
   Record the approval and review modes, format and selected sound route. Develop unsettled creative choices only as needed. Then run `studio_project.py init <project>` (see the
   [production policy](../../contracts/production-policy.md)) (pre-Studio canvas projects with
   `showcase.json` keep the `showcase-html` canvas).
2. **Breakdown.** Follow the confirmed episode or market-card scene plan.
   For new or revised character performances, run `acting-direction` and
   record `## Performance plan` before shot design under the
   [performance contract](../../contracts/performance-direction.md).
   Use `scene-craft` for the selected scene framework, without forcing its
   five-element engine. Coordinate `seedance-fight-choreography` for fights.
   Split scenes into clips as needed for verified model limits and
   dialogue timing. Write an ordinary shot directly from the event, its locks and observable outcome. Use `seedance-shot-design` when specialist coverage is needed. Kinetic
   dialogue is valid when speech and performance remain readable. Keep actor
   energy, camera energy and edit rhythm separate. Walk every beat against the element-identification
   contract.
3. **Canon.** Reuse valid approved character, location and prop references.
   For missing generated elements use one Seedream image in default or
   three in strict unless another count is requested. Preserve casting and medium;
   make identities visually distinct within those choices. Inspect every image
   and select with hash-bound decisions.
4. **Storyboard.** Optional planning and review boards bound to selected canon.
   For scene boards use `scene-board-sheet` to derive the L1/L2/L3 panel record
   (L2 by default), and `seedream-storyboard` to author the panels. Repair failed
   panels individually. Never bind a board, grid, panel or animatic as a Seedance
   reference; translate staging into prompt text. Skip this stage when the shot
   plan already carries the staging. A separate approved blocking map remains
   available under the blocking-map contract.
5. **Audio preparation.** Skip for native dialogue. Use only for explicitly
   requested separate audio or a selected track that determines shot timing.
6. **Shots.** Encode the performance plan with `seedance-acting-console`.
   Require `acting.plan_bound` and applicable `fight.readable_exchange` checks.
   Inspect actual registration, listening, response and delivery before
   selecting or promoting takes; a correct transcript alone is insufficient.
   Write each clip with `seedance-prompt` from the confirmed scene or coverage
   plan. For spoken dialogue, check the selected binding before language.
   Use `seedance-prompt-25-dialogue` where applicable and add a market pack
   such as `seedance-prompt-25-filipino` only when selected. Apply
   the prompt, dialogue-timing and QA rules in the
   [production recipe](references/production-recipe.md) at the selected review
   depth. Run `prompt-review` in strict or for explicit review/required rules,
   inline; use a sub-agent only when the user explicitly requests
   sub-agent prompt review for the project or specific generation. Register the
   operation for each clip before submission. Parallelize only independent,
   authorized clips within provider limits. Follow the
   [execution profile](../../contracts/seedance-execution-profiles.md) and
   [draft and promotion contract](../../contracts/draft-promotion.md).
   Exact standard 2.5 and Premium require native 480p Draft (`draft: true`).
   Retain every task ID with `draft_ledger.py` for native Drafts and inspect
   each take. Promote only selected native
   drafts by `draft_task_id` within 7 days. Ordinary previews for other
   verified profiles are separately authorized, paid and non-promotable.
   Inspect each new final before replacing the placed take.
7. **Assembly.** In Studio, follow the confirmed episode order and transition
   plan. An optional template is a cold open, title card, three scene clips with short
   dissolves, and a to-be-continued card; a confirmed format overrides these
   cards, scene count and transitions. Keep original
   colours unless the brief records a look. Preserve native audio unchanged;
   report defects and obtain explicit scope before audio editing. Add a subtitle
   sidecar per requested language. Native sound needs no separate preparation,
   mix evidence or audio-file lock; take/final reviews include actual listening.
8. **Delivery.** Final lock and passing Studio stage-exit checks, with the final
   master from `studio_project.py render`; explicitly authorized external
   assembly is placed in Studio as a clip or overlay and rendered, not
   delivered directly (pre-Studio canvas: `--check --stage delivery`).

Resolve audience response, attention and ending only when the premise remains
open; preserve settled scripts. Plan sound and editorial intent before shots,
then conform cues to the measured edit. Require project-specific artistic
criteria and timestamped actual playback/listening evidence for takes and the
final cut. Optional templates and coverage never authorize extra generated clips.

For a batch of independent episodes, follow
[batch production](references/batch-production.md): one agent per episode with
exclusive project ownership, on-disk checkpoints, and a single integrating
manager. For a connected series with shared canon, follow
the manifest's unit selection and shared canon contracts. The
[series production](references/series-production.md) single-Studio layout is
legacy-only for existing series without a manifest.

## Non-negotiables

- Generated footage stays text-free. Titles, cards and subtitles are added in
  post from deterministic sources.
- Storyboards are planning artifacts only. Bind approved element references and
  a separately approved blocking map only when supported; carry board staging in shot prompt text.
- When the timed serial-hook recipe is selected, the hook lands within the first
  3 s and a title card does not consume that window. A confirmed script's
  opening and timing take precedence.
- In strict, every spoken line is checked word by word against locked dialogue with
  speech-to-text before a take can pass. A model's own summary of what was
  said is not sufficient.
- Register retakes as new operations under the selected profile. Keep
  native Draft requirements in both modes without budget-related caps.
  Audio editing requires explicit user scope. Record
  residual defects instead of silently promoting a flawed take.
- Provider success is `review`, never approval. Never resubmit an ambiguous
  paid operation; reconcile it from the task registry.

## References

| Need | Reference |
| --- | --- |
| Beat timing, hooks, reveals, cliffhangers, cards, brief fields | [Episode structure](references/episode-structure.md) |
| Clip plan, prompt clauses, QA gates, retakes, cost reporting, assembly | [Production recipe](references/production-recipe.md) |
| Several independent episodes in parallel, checkpoints, portfolio, showreel | [Batch production](references/batch-production.md) |
| Legacy connected series without a manifest: shared canon, continuity ledger, season order | [Series production](references/series-production.md) |
| Series music identity, ambience beds, native audio that ignores a negative | [Music and ambience](references/music-and-ambience.md) |
| Optional target market, language, platform and episode format | [Market card](references/market-card.md) |
| Confirming a platform's current delivery specs before export or posting | [Platform specs](references/platform-specs.md) |

Workspace contracts: [production policy](../../contracts/production-policy.md),
[element identification](../../contracts/element-identification.md),
[audio-video alignment](../../contracts/audio-video-alignment.md).

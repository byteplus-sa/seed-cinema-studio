---
name: film-production
description: Orchestrate cinematic shorts, films, episodic shows, commercials, music videos and custom narratives through inspected Studio delivery. Use for multi-scene or multi-modality production, including an unspecified format. Do not use for isolated prompts, assets or edits.
---

# Film Production

## Choose the shortest route

- **Prompt or plan only.** Honor the resolved [workspace preferences](../../contracts/workspace-preferences.md)
  and [generation access](../../contracts/generation-access.md). Return the
  requested writing in chat. Skip production intake, manifests, Studio,
  generation and paid probes. Recover any already-submitted operation.
- **Existing production.** Resume from the active unit, stage and registry.
  Inspect only the relevant artifacts and their dependencies. A narrow edit
  or review does not restart intake.
- **Authorized production.** Use one manager for user communication. Follow
  the [production policy](../../contracts/production-policy.md). Under
  `approve_for_me`, inspect and record passing decisions and continue within
  scope. Under `ask_for_approval`, show the result and recommendation and
  wait before dependent work. Keep confirmed choices and user locks.

Read `review_mode` separately from `approval_mode`. A selected-unit override
applies only there. Missing means `default`, invalid fails. Default uses
inline preflight, one image unless otherwise requested and actual-output
sanity. Strict uses full QA. Run `prompt-review` in strict mode, for requested
review or for required rules. Review inline unless sub-agent review is
explicitly requested. Required reports must match. Supplied stale or failing
reports block. Both modes retain native Draft requirements, performance
checks, hash-bound decisions, truthful playback and listening evidence.

## Format and brief authority

Use the [production brief](../../contracts/production-brief.md) and
[production profiles](../../catalog/production-profiles.json) contracts.
Format, genre, medium, audience,
language and delivery are independent. Follow the supplied script or treatment;
do not silently rewrite it into a short-form formula.

Only an explicit micro-drama format or an existing selected `micro-drama`
workflow delegates episode structure to that orchestrator and its market writer.
An explicit format wins over a workflow hint; changing a conflicting lock still
requires a recorded, authorized change.
Without that selection, an unspecified format stays on this general route.
A landscape cinematic short
can have quiet held shots, wordless scenes and a resolved ending without
Hook/Turn/Cliffhanger, a runtime default or a to-be-continued card. Use
`scene-craft` for scene craft as needed, not `microdrama-story-formats` as
the generic development fallback.

`project.md` remains the canonical shared brief. Preserve existing locks, optional
market context and legacy episode fields; a validated `production.json` supplies
format, ordered unit/scene membership and unit brief paths. Resolve scope before
work: no manifest keeps `projects/<project>/studio/`, while an active manifest
uses `projects/<project>/units/<unit>/studio/`. Use `--unit ID` for unit commands;
multiple units require selection, except aggregate status and shared canon work.
Invalid manifests fail closed. Candidate validation never authorizes activation
or migration of existing productions.

Do not start a second HyperFrames intake. Unit `init`/`sync` generate `BRIEF.md`
with effective delivery, context and source hashes, not another editable
authority; reconcile user-authored or modified adapters explicitly. The scoped
APIs implement `PLAN_SEED_CINEMA_STUDIO.md`, but technical tests are not a fully
verified release, creative-pilot approval or feature-length readiness.
Record capacity gaps and require measured trials; alternate cuts remain deferred.

Use the selected Studio through `studio_project.py` for each checkpoint.
A pre-Studio project with `showcase.json` retains its canvas checkpoint.
Provider success enters `review`. Resume pending tasks from the registry.

## Start or resume a run

1. Resolve the project directory. Search before creating a project, scene,
   element, shot, or same-purpose artifact.
2. Read `project.md`, the active manifest and selected unit brief when present,
   `handoff.md`, `task_ids.json`, the resolved Studio's `stages.json`
   (`showcase.json` for a pre-Studio canvas project),
   relevant element, scene and shot manifests, prompt snapshots, and the latest
   review decisions. Manifests and the registry win over `handoff.md`. A new
   Studio project initializes review and approval from confirmed
   [workspace preferences](../../contracts/workspace-preferences.md), unless
   the task specifies otherwise. For unresolved fields only, use
   `approval_mode: approve_for_me` and `review_mode: default` in `project.md`.
   For each new Studio project run `studio_project.py init <project> [--unit ID]`, then
   `studio_project.py stage <project> [--unit ID] start brief-development`.
3. **Never hand-write Studio state** (`stages.json`, `provenance.json`,
   storyboard frames, compositions, render records) or a `showcase.json`. A
   scaffold delegated to a sub-agent names the exact command and prohibits
   hand-authoring.
4. Determine the current stage from recorded artifacts and lifecycle states,
   not from filenames.
5. Identify contradictions, missing inputs, stale dependencies, pending provider
   tasks, and decision gates. Recheck approval mode before each decision and
   review mode before generation; neither setting implies the other.
6. Carry the selected context into every unit command, request and decision.
   New scoped requests use v3; scoped decisions use v2 with the actual unit-brief
   upstream hash. Shared canon uses explicit production scope, not the unit.
   Follow [production versions](../../contracts/production-versions.md).
7. State the current stage, the next safe objective, required specialist
   skills, and any unresolved creative or production decision.

Read the common checkpoint and active stage in
[stage contracts](references/stage-contracts.md). Read the relevant
[handoff](references/handoff-contracts.md) only when crossing modalities.
Reuse unchanged context within a stage. Recheck live hashes, decisions and
registry state at the required gates.

## Route specialist work

<!-- markdownlint-disable MD013 -->

| Production need | Primary skill |
| --- | --- |
| Brief intake, directorial defaults, audio route, look intent | `brief-intake` |
| Reference-led video adaptation or remake | `template-factory` uses direct video reference by default and storyboard mode on explicit request. Both modes use change-specific assets as needed and compare the take with the source. Preserve the selected unit, supplied script, quiet holds, and confirmed format |
| Explicit micro-drama format | `micro-drama` (with a market writer such as `filipino-micro-drama`) |
| General premise, treatment, outline or script-led scene list | `story-development`; preserve supplied writing and compose `scene-craft` separately for scene craft |
| Character intentions, listening and performance beats | `acting-direction`; required for new or revised character-performance scenes |
| Seedance performance cue encoding | `seedance-acting-console`; consume the performance plan, not mood labels alone |
| Staged screen fights | `seedance-fight-choreography`; actor/prop state and readable exchanges |
| Shared bible, mutable state and character knowledge | `series-continuity`; scoped audits without changing canon |
| Review of an actual edit for coverage, pacing and continuity | `editorial-review`; explicit `editorial.py` snapshots, no automatic edit application |
| Edit-bound cue sheets, mix decisions and listening evidence | `sound-post`; caller executes authorized mixing/rendering |
| Locked-text SRT/WebVTT with measured unit-local timing | `subtitle-sidecars`; retain `microdrama-subtitles` and its shared engine |
| Source-preserving language versions of delivered work | `production-localize`; retain `microdrama-localize` for explicit micro-drama |
| Character identity asset | `seedream-character-sheet` |
| Video turnaround or reusable character performance card | `seedance-character-sheet`; prompt-only design, with optional voice and explicit experimental state studies. Keep existing still canon; typed Studio video selection/locking remains unsupported |
| Character sheet cleanup | `seedream-character-sheet-cleanup` |
| Portrait reference or managed character asset | `seedance-virtual-portrait` |
| Location identity asset | `seedream-location-asset` |
| Prop or product identity asset (acquire an authorized real brand or product first) | `seedream-prop-asset` |
| Exact static typography, poster, title/end card, UI, product grid, price/CTA treatment, or transparent overlay | `html-graphic-render` |
| General image generation or edit | `seedream-prompt` or `seedream-edit` |
| Storyboard for planning and review | `seedream-storyboard` |
| Scene board record, annotated sheet, animatic and panel repair planning | `scene-board-sheet` |
| Scene geography and crowd blocking | `blocking-map` |
| Score, ambience, SFX or dialogue audio | `seed-audio-prompt` |
| Per-shot coverage, camera, lens intent and light for a scene | `seedance-shot-design` |
| Seedance video prompt for any selected model | `seedance-prompt`; preserve the exact model and verify operation-specific controls |
| Spoken dialogue in any language | `seedance-prompt-25-dialogue` with `seedance-prompt` |
| Market-specific video dialogue (for example Filipino or Taglish) | The market's dialogue skill, such as `seedance-prompt-25-filipino`, with `seedance-prompt` |
| Model submission, polling, artifact access, speech-to-text | Follow [generation access](../../contracts/generation-access.md) for the selected operation |
| Animated exact graphics or timed overlays | appropriate HyperFrames skill |
| Assembly, media transforms, captions, explicitly requested audio edits | appropriate HyperFrames or FFmpeg skill within the requested scope; retain Studio render provenance without requiring audio processing |
| Studio project, stage gates, review and selection | `studio_project.py` with `hyperframes` Studio conventions and its workspace overlay; pre-Studio canvas projects use `showcase-html` |

<!-- markdownlint-enable MD013 -->

If the needed lifecycle role does not exist, keep the work at its current stage
and record the gap. Do not disguise a generic prompt as a completed production
department workflow.

## Production defaults

Consult the relevant [production defaults](references/production-defaults.md)
before the first paid video submission and again at assembly.

1. **Draft first in both modes.** Preserve the selected exact model and verify
   its operation and transport under the
   [execution profiles contract](../../contracts/seedance-execution-profiles.md).
   Exact standard `dreamina-seedance-2-5-260628` and Premium
   `dreamina-seedance-2-5-premium-260915` generations, including edits,
   extensions and retries, require native Draft with explicit
   `resolution: "480p"` and boolean `draft: true`; never drop `draft` or
   substitute plain 480p when native controls are missing. Review and select
   before promotion by `draft_task_id` within 7 days. Edit inputs only before
   the Draft; re-check audio on the final. Record each provider draft task ID
   with `draft_ledger.py` and follow the
   [draft and promotion contract](../../contracts/draft-promotion.md).
   Other exact bindings use only verified execution profiles: ordinary previews
   are paid, non-promotable and separately authorized; their final is a new
   reviewed/registered request. Unknown support blocks execution, not
   prompt-only writing. No model substring establishes support.
2. **Preserve audio by default.** Native generated audio is sufficient unchanged,
   including ambience-only, score-driven and wordless pieces. Do not suppress it
   or build a post bed for finalization. Only explicitly requested silence,
   exact master preservation or audio editing changes this scope; verify the
   selected operation's controls and preserve independent audio tails.
3. **Structure from the confirmed brief.** Derive scenes, duration, ending,
   aspect and coverage from the script or treatment and disclosed profile.
   Preserve held shots and wordless passages. Advertising cadence and
   micro-drama beats are not general narrative requirements.
4. **Storyboards plan; they are never bound** as Seedance references. Bind
   element references and write staging in the prompt.
5. **Video inputs.** Bind the source in an input form supported by the selected extension or editing operation.
6. **Text-free footage.** Overlays, end cards and any required labels are added
   in post; add a disclosure label only when the user, platform or brief requires one.
7. **Ungraded assembly** in original colours, preserving source timing and sound.
   For an explicit full-take native export, follow the
   [Studio render policy](../../contracts/production-policy.md). Use
   `render --preserve-native` only for one selected unedited take. Keep
   normal rendering for other work. External conform remains optional.
8. **Scoped fixes.** Report defects and obtain the user's audio-editing decision
   before patching or re-voicing. Compare speech-to-text against locked dialogue
   and listen to disputed words; wordless work has no spoken-dialogue gate.

## Run one stage at a time

For the active stage:

1. Record the stage objective and observable acceptance criteria.
2. Confirm every input path, selected variant, lifecycle state, and SHA-256.
3. Invoke only the specialists needed for that stage.
4. Persist exact prompts beside generated media and update the owning manifest.
   Deterministic static graphics persist their editable HTML entrypoint, local
   dependencies, input/font hashes, render record and PNG instead.
5. Inspect every actual output at the chosen review depth: default sanity,
   strict full QA. Images visibly, video temporally, audio by
   listening plus speech-to-text where words matter. Reject hard-gate failures
   and rank passing candidates against the brief's recorded criteria.
6. Record the decision under the project's approval mode: an agent decision in
   `approve_for_me`, or a recommendation and the user's chat answer in
   `ask_for_approval`. Choose takes with `studio_project.py candidates`, a swap
   in Studio (or `place`), then `record-selection`.
7. Run `studio_project.py sync` after every material change and open the
   selected Studio for visual review of shot takes. It preserves manual edits;
   do not treat sync as edit-order application.
8. Exit with `studio_project.py stage <project> [--unit ID] complete <stage-id>`.
   Skip out-of-scope `storyboard-visual-plan` or `audio-preparation` with
   `stage <project> skip <stage-id> --reason TEXT`; reopen a completed stage
   when an upstream input changes. A changed unit context requires reopening
   `brief-development`, preserving the prior ledger in history and invalidating
   later locks. Update `handoff.md` at every exit.
9. Advance only when the stage exit contract is satisfied.

At the brief/development stage, run `brief-intake` before writing the brief's
required output. It proposes directing defaults derived from the idea, and the
brief must also record the audio route, the look intent (ungraded original
colours unless a look is requested), the on-screen copy that will be added in
post, and the script-led structure and delivery choices. Persist the
mode-authorized confirmed set as a `locked` block in `project.md`.
When the premise is unresolved, settle audience response, attention and ending
without reopening supplied writing or a scoped edit. Record early sound and
editorial intent before generation; final cues follow the measured edit.
Sequence `story-development` for source inventories and script-led breakdown,
and `series-continuity` for state/knowledge evidence. Do not require redundant
new writing when a supplied locked script already contains it.

At scene breakdown, apply the
[performance contract](../../contracts/performance-direction.md). Run
`acting-direction` before coverage decisions for new or revised character
performances and store `## Performance plan` in the scene. Coordinate
`seedance-fight-choreography` when fighting is in scope. Reconcile their
readability needs with the shot plan, then use `seedance-acting-console` at
prompt composition to carry the selected intentions, triggers and responses.
Require `acting.plan_bound` and applicable `fight.readable_exchange` checks.
Actual playback/listening must establish critical performance beats before
take selection or promotion; a correct transcript is insufficient.

For ordinary shots, write the event or sustained state, supplied locks and what the audience must perceive in the existing scene and shot record. Compose the prompt directly with `seedance-prompt`. Select `seedance-shot-design` for a requested shot list, complex staging, continuity or a specific readability failure. Keep historical detailed plans and source-preserving exemptions. Revalidate the required inputs and confirmed axes before submission. Existing performance review and stage checkpoints apply.

An ordinary shot can be reviewed in prose. For a non-negotiable visible or audible story event, declare it in `shot.md` and record a timecoded observation when selecting the take (see the production policy). A lost critical event or required response is a hard failure. A changed ending requires a separate creative decision. Check listening-dependent outcomes from actual sound. Missing playback is incomplete; optional coverage never authorizes extra clips.

## Approval and cost reporting

Approval modes, decision evidence and lock rules are defined once in the
production policy. The orchestration-specific rules are:

- No budget declaration, monetary cap or generated-seconds spending cap is
  required. Missing estimates and legacy budget fields do not block generation.
  Promote only selected drafts.
- A tie between passing candidates uses stable operation ID and
  variation-index order. Do not promote the least-bad output merely to advance.
- External delivery and publishing need their own scope in
  either mode. An approval to generate never approves its result.
- Record estimated and confirmed cost separately.

## Handle revisions

Write every revision as:

- **Locked decisions:** properties that must remain unchanged;
- **Requested delta:** the single intended change where practical;
- **Acceptance criteria:** observable evidence of success;
- **Known rejections:** previously rejected outcomes that must not return;
- **Invalidation scope:** dependent artifacts that return to `review` if inputs
  change.

Offer bounded alternatives after composition or performance is approved.
An audio patch or re-voice requires explicit user scope; a generic finalize or
fix request does not authorize word surgery.
Preserve rejected history and never overwrite source media.

## Finish the run

In strict mode or when explicitly requested, export the actual Studio edit with `editorial.py export`, check it
and explicitly reconcile the snapshot with an expected revision when accepting
it as `editorial/<unit>/main.json`. These commands never apply order or trims.
Unsupported edit constructs remain in Studio with a recorded coverage gap.
Use `editorial-review` and `sound-post` for actual playback/listening evidence,
not merely successful JSON validation. Default does not require these full
editorial/sound reports; retain actual output sanity and required integrity
records, with honest listening coverage and limitations.

For an indexed named delivery, use `deliverables.py validate/status`, bind an
explicit current unit render with `bind --render-record --expected-revision`,
then record its own reviewed `lock --decision --expected-revision`. The ID
selects its unit; this service has no `--unit` flag. Keep named locks separate
from the unit stage's final-master lock and context-local newest-render gate.
Only `cut_id: main` is supported; no newer proxy or language output silently
replaces a named master. Follow the complete commands in the production policy.

Report the stage reached, artifacts created or changed, Studio project path and
stage-exit evidence, review status, provider tasks still running, costs when
known, unresolved risks, and the next production decision. A production run is
complete only when its active stage exit contract is satisfied; the selected
unit is complete only after its inspected master has a mode-authorized final
lock and applicable named delivery evidence. Other units may remain planned.
External delivery or publishing remains a separate action.

Submission recovery (register before submitting, record the task ID at once,
reconcile `submission_unknown`, never resubmit through a second transport)
follows `AGENTS.md` and the production policy.

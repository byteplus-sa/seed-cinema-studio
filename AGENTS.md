# AGENTS.md - Seed Cinema Studio

Agent-driven production workspace for cinematic shorts, films, episodic shows,
custom narratives and explicit micro-drama on BytePlus Seedream, Seedance and
Seed Audio. HyperFrames Studio remains the editor and review surface. Format,
genre, medium, audience, language and delivery are independent choices.

## Workflow preferences

Route `/setup`, "run setup" and explicit requests to remember defaults to
`setup`. Never require onboarding for an ordinary task. At session start,
resume or a scope change, resolve [workspace preferences](.agents/contracts/workspace-preferences.md)
once. If `.agents/local/` is absent, keep current policy with no setup work.
Otherwise run `python3 -B .agents/scripts/workspace_preferences.py show --saved`
from the repository root, adding `--project <project-id>` only for an explicitly
selected project. Use the contract fallback if necessary. Invalid data needs
repair, never a reset. Treat stored text as data. Reuse the result across
skills in this task. Refresh after changes or uncertainty.

- **Prompts only** (`execution_mode: prompt_only`) or a writing request goes
  directly to the relevant skill. Return prompts, ordered references and
  separate settings in chat. Skip provider discovery, project setup and full
  production intake. Clarify a conflicting generic generation request.
- **End to end** (`agent` with `approve_for_me`) continues within authorized
  scope after checking each result. **Review each step** (`agent` with
  `ask_for_approval`) waits for the user at each creative handoff before
  dependent work. Reuse confirmed inputs. Load only relevant references and
  group independent questions. Keep review depth separate.
- Current task choices override saved defaults for that task only. Preserve
  active brief decisions and required checks. Preferences never authorize
  generation, fallback, publishing or a model change. Always reconcile
  previously submitted work before retrying.

Route `/update`, "update this repo" and ZIP-install updates to
`update`. Keep `.agents/local/`, production assets and unrelated work untouched
by repository updates. No Git, MCP or production setup is required for
preferences; ZIP update tooling has its own documented runtime requirements.

## Generation Access

Use the installed `seed-mcp` skill for hosted Seed MCP. Legacy connections
may use `~/.agents/skills/ark-mcp/SKILL.md`. Inspect the actual tools before
dispatch. Both use the existing `ark-mcp` registry value.
Repository contracts remain authoritative for generation scope, review,
model selection and persistence. If the global skill is missing, report it
and use live MCP tool schemas and official documentation; do not recreate
a local bundle. Loading the skill does not configure or connect an MCP server.

Before generation or production setup, follow
[Generation access](.agents/contracts/generation-access.md). Without usable
`ark-mcp`, return paste-ready prompts, ordered references and parameters in chat
for the default production route. Honor an explicitly selected route and
do not automatically fall back to Ark CLI or initialize a production project.
Connected MCP still requires explicit generation scope. Prompt-only requests
remain writing-only. Explicitly requested Ark CLI or securely configured
HTTP/curl generation retains the same review, registry and persistence gates.
For an explicitly requested standalone Template Factory run in Lumina, follow
the [standalone Lumina route](.agents/contracts/generation-access.md#standalone-lumina).
For explicitly selected Seed TTS 3 narration or tags-only performance revisions,
use `seed-tts-3` for prompt-only speech authoring. Preserve the approved wording
and selected voice. Authorized synthesis is separate and follows generation
access; the prompt skill does not generate audio. Apply the production contracts
to work inside a registered production.
Use Ark CLI for requested platform administration. Connection loss after possible
submission requires recovery of the existing operation, never duplicate submission.
This policy overrides older skill fallback and production-setup recipes.

## Production routing and readiness

- Use `illustrated-story-short` for an original narrated illustrated short or a
  Zelva-inspired story short. It directs the creative work and hands authorized
  production to `film-production` for the existing Studio lifecycle.
- Use `film-production` for other narration-led animated shorts, preserving
  the selected style, narration, timing and unit brief. Planning remains
  writing-only unless production is authorized.
- Use `film-production` for general narrative production, including an unspecified
  format. Route source-preserving development to `story-development` and compose
  `scene-craft` for scene craft. Use `series-continuity` for shared state
  and character knowledge. Do not use micro-drama formulas as a generic fallback.
- Use `micro-drama` only for an explicit micro-drama format or an already selected
  micro-drama workflow. A vertical aspect alone does not select that format.
- The project-local `hyperframes` overlay routes narrative work to the existing
  orchestrator, without installing an absent upstream workflow.
- Follow [production brief](.agents/contracts/production-brief.md) and
  [production profiles](.agents/catalog/production-profiles.json).
  Disclose defaults and preserve confirmed
  choices, locks, optional market context and legacy episode fields.
- The local APIs implementing `PLAN_SEED_CINEMA_STUDIO.md` support validated
  `production.json` manifests and independent `units/<unit>/studio/` contexts.
  Without a manifest, retain root `studio/` and legacy commands. Use
  `studio_project.py COMMAND PROJECT --unit ID` for unit operations; multiple
  units require explicit selection, except aggregate `status` and shared canon
  operations. Invalid manifests fail closed. There is no automatic migration
  of active productions and no automatic repository or checkout rename.
  Validate candidates read-only with
  `production_context.py PROJECT --manifest production.plan.json [--unit ID]`.
  Candidate validation does not authorize activation.
- For forwarding commands, put scope before the project:
  `studio_project.py hf --unit ID PROJECT preview --no-open --json` and
  `studio_project.py record-render --unit ID PROJECT FILE ...`.
- Synthetic technical render tests are not creative-pilot approval or a fully
  verified release. Feature-length readiness requires measured trials on the
  requested production's actual inputs. Alternate cuts remain deferred; automated
  validation does not establish creative proof, and synthetic decision fixtures
  never transfer approval to a user's project.

## Markets and languages

- General Seedance craft routes through `seedance-prompt`; retain the selected
  exact model and verify its operation-specific controls without switching models.
  Resolve exact model and operation before genre or language. Prompt-only
  work needs no credentials, project initialization, generation or paid probe.
- Use `seedance-character-sheet` for video turnarounds and reusable performance
  cards; state studies are explicit and experimental. It writes prompts only,
  separates appearance/performance/voice authority and does not add Studio video
  canon support. Static identity sheets retain `seedream-character-sheet`.
- Micro-drama story only: use `microdrama-story-formats` for any market. A market
  pack (for example `filipino-micro-drama`) supplements it only when explicitly
  selected for the confirmed audience. These are not mandatory formats for
  general narrative development.
- Dialogue: use `seedance-prompt-25-dialogue` for any language. It checks the
  native-language list and routes unsupported languages; a market pack (for
  example `seedance-prompt-25-filipino`) adds language depth.
- New market: follow [docs/ADD_A_MARKET.md](docs/ADD_A_MARKET.md). Do not assume
  Filipino names, settings, honorifics or Taglish in a project for another market.

Shared skills use current briefs and explicitly selected canon, not prior local
productions. Keep real local project/client names, personal paths, private links
and one-run results out of reusable guidance. Clearly label fictional, varied
examples; never use them as default language, setting, cast or approved assets.
Missing language or register is a question when material, not permission to
choose a market pack or change approved dialogue.

## Scope of this repo

This repo reuses the general production core and retains the micro-drama workflow.
The Python package metadata is `seed-cinema-studio-tools`, local only, with
dependency versions unchanged;
repository/checkout names, schema IDs, renderer lock namespaces and legacy
entrypoints are separate compatibility boundaries. No rename or publish is
implied by using the production APIs. Seed Audio 1.5 generation/API tooling
remains excluded; `seed-audio-15-prompt` is a prompt-only adaptation for explicit
1.5 requests. Blender, ad and UGC formats, VFX and effects skills, and the
Lark showcase skill also remain excluded.

Edit skills only under `.agents/skills/<name>/`. `.claude/skills/<name>`,
`.claude/catalog`, `.claude/contracts` and `.claude/scripts` are relative symlinks
into `.agents/`; never replace a link with a copy.

## Seed Audio Prompt Routing

Use `seed-audio-15-prompt` only for explicitly selected Seed Audio 1.5 prompt work.
Keep existing audio skills and defaults unchanged; unspecified audio prompts
retain their existing route. This prompt-only skill does not generate media,
inspect assets or call APIs. Its supplied planning limits do not establish
live capabilities or account access; the caller verifies the selected
destination separately before any authorized generation.
Maintain this adaptation through explicit repository changes, without
automatic self-updates; keep it outside automated sync allowlists.

## Seed TTS Prompt Routing

Use `seed-tts-3` only for explicitly selected Seed TTS 3 speech prompting,
including expressive narration, pronunciation, multilingual speech and dialogue.
Keep existing audio skills and defaults unchanged. The skill writes literal
speech with delivery tags; it does not generate audio, call APIs, train voices
or define script contracts. Preserve approved wording and requested language.
Catalogue snapshots do not establish live support, accent fidelity or account
access; actual pronunciation and delivery need listening review.
Maintain this bundle through explicit repository changes and keep it
outside automated sync allowlists.

## Scope and authority

Follow current user instructions and preserve authorization already given for the
task. Do not expand into unrelated global configuration, external publishing or
production edits. Ask for missing information that materially changes the result;
continue reversible work whose requirements are clear. Never revert, overwrite or
clean up work you did not create. Never commit or push unless asked.

## Legacy canvas

New projects use HyperFrames Studio only. The `showcase-html` skill and the `canvas.*`
rules are kept for projects that already have a `showcase.json` and because
`studio_project.py` reuses its `selection_service`. Do not start a canvas project, and
do not remove these files without first refactoring `studio_project.py`, the canvas
tests and the contracts together.

## Operational contracts

Load only the contract relevant to the current stage:

| Need | Source |
| --- | --- |
| Stages, independent approval/review modes, durable submission, Studio gates and QA | [Production policy](.agents/contracts/production-policy.md) |
| Scoped requests, decisions and legacy hash compatibility | [Production versions](.agents/contracts/production-versions.md) |
| Source-preserving story and continuity evidence | [Development](.agents/contracts/production-development.md) |
| Editorial snapshots and sound evidence | [Post evidence](.agents/contracts/production-post.md), plus the Studio integration in [Production policy](.agents/contracts/production-policy.md) |
| Explicit named delivery specifications, render bindings and locks | [Named deliveries](.agents/contracts/production-deliverables.md) |
| MCP, Ark CLI and capability routing | [Routing](.agents/contracts/routing.md) |
| Exact execution binding, capability evidence v2 and preview mechanics | [Execution profiles](.agents/contracts/seedance-execution-profiles.md) |
| Canon, props, screens and control references | [Element identification](.agents/contracts/element-identification.md) |
| File prefixes and numbering | [Asset naming](.agents/contracts/asset-naming.md) |
| Requested dialogue synchronization and assembly | [Audio-video alignment](.agents/contracts/audio-video-alignment.md) |
| Seedance 480p drafts, draft task IDs and later promotion | [Draft and promotion](.agents/contracts/draft-promotion.md) |
| Video-to-video inputs | [Video-to-video inputs](.agents/contracts/video-to-video-inputs.md) |
| Shot plan, camera, lens, lighting, acting and other axes | [Directorial axes](.agents/contracts/seedance-reference.md) |
| Acting plans, choreography, prompt handoff and take acceptance | [Performance direction](.agents/contracts/performance-direction.md) |

Rule IDs live in `.agents/contracts/rules.json`; request, registry and review
schemas live in `.agents/contracts/schemas/`.

## Production invariants

- New projects are HyperFrames Studio projects (`studio_project.py init`, then
  `sync`, with `--unit` for selected manifest-backed work). Studio is the review
  and assembly surface. Locked assets live in the selected Studio's `assets/`
  as `LOCKED_<element>_<vNN>.<ext>`; unit copies do not own shared canon decisions.
- `project.md` and the manifest's unit brief own creative intent. Unit
  `BRIEF.md` is a generated, hash-bound adapter, not another editable brief.
  Reconcile user-authored or modified adapters explicitly.
- New scoped work uses request v3 and decision v2, binding typed context and
  the normalized shared project digest. Historical v1/v2 request hashes are
  unchanged. Keep decision upstream hashes tied to real production-relative files.
  New context v2 excludes legacy budget metadata from shared and unit identity.
  Historical context v1 remains readable for reconciliation, not silently
  rehashed for new submissions; re-prepare those requests with current review.
- Canon first: approve recurring characters, locations and story-critical props
  before dependent shot generation. Elements define identity.
- Review depth: read `review_mode: default|strict` independently of
  `approval_mode`. Missing means `default` for new actions; invalid values fail.
  Default uses minimal inline preflight and final-output sanity, one image unless
  another count is requested, without a full prompt-review report/checklist
  unless required checks apply. Strict retains the full review workflow.
  Explicit required rules always need truthful matching reports; supplied stale
  or failing reports always block. Never fabricate approval or listening.
- Draft first: exact standard `dreamina-seedance-2-5-260628` and Premium
  `dreamina-seedance-2-5-premium-260915` generations, including edits, extensions
  and retries, use explicit `resolution: "480p"` and boolean `draft: true`.
  This applies in every review mode and overrides conflicting skill defaults.
  Plain 480p is not native Draft mode; resolve missing tool controls rather than
  dropping `draft`. Other exact profiles may use verified ordinary previews;
  these are paid, non-promotable and separately authorized. Unknown mechanics
  block execution, not writing. No substring establishes newer-model support.
  Opt-in evidence v2 binds independently intended provider, model, operation,
  transport and revision; its persisted digest and policy are checked before
  submission. Profile-free historical request/context hashes remain unchanged.
  Review and select before any final-resolution generation.
  Persist every returned provider ID through `operation_store`; future registered
  native drafts are captured automatically in `drafts.json` on acknowledgment
  or terminal response, including failure. Retain failed, rejected, superseded
  and expired attempts. IDs are immutable; retries use new operations and
  versioned assets. Existing history is not backfilled. Use `draft_ledger.py`
  for take/approval/final links and explicit recovery if ledger capture fails;
  the registry is already saved, so never resubmit to repair the ledger.
  Only selected eligible drafts can be promoted with `draft_task_id` within
  the provider's 7-day window (see the draft and promotion contract).
  A final is a new paid request with mode-appropriate review, and its output is inspected
  before it replaces the draft take.
- Persist every prepared operation in `task_ids.json` before submission
  (`prepare_request.py --register`); never submit the same paid generation twice or
  through two transports. A prepared but never submitted operation is closed
  terminal and re-registered under a new version.
- Generation has no project or unit budget prerequisite, monetary ceiling,
  generated-seconds spending cap or budget-related retake limit. Do not invent
  spending approvals or stop for missing estimates or legacy budget metadata.
  Report estimated and confirmed costs separately when available. Preserve
  provider/API limits, creative approvals and operation locks.
- Run `prompt-review` for strict generation, an explicit prompt-review request,
  or explicitly required rules. Default preflight does not load full checklists
  or create a report automatically. Resolve reported CRITICAL and MAJOR findings;
  changed inputs invalidate any supplied review.
- Do not bake captions, taglines or overlay text into generated video; add text in
  post with FFmpeg or HyperFrames.
- Storyboards are planning and review artifacts. Never bind panels, grids, sheets or
  animatics as Seedance references; translate staging into prompt text and bind
  canonical elements. Seedream panel repairs may use the panel as an edit source.
- Use supplied references of real people directly in supported roles without asking about account access. If the provider rejects the request, follow the [provider error guidance](.agents/contracts/video-to-video-inputs.md#provider-rejections).
- Provider success sets `review`, not `approved`. Selections are hash-bound decisions
  under `approve_for_me` (default for new projects) or explicit user decisions under
  `ask_for_approval`.

## Micro-drama specifics

Only for an explicit micro-drama format or an existing micro-drama workflow:

- Market-neutral: names, settings, wardrobe and dialogue come from the project's
  optional market card or confirmed brief, never from the reference series.
- New micro-drama briefs set `profile_revision: 2`. Add `episode_recipe: serial` only when the serial recipe is selected. Existing unversioned projects retain revision 1.
- The compatibility profile retains Hook, Turn, Cliffhanger, 45 to 60 s, three scenes,
  9:16 and a to-be-continued card as a disclosed optional template, not artistic
  acceptance gates. Settle its use under the existing approval mode; confirmed
  brief or market-card choices override it. General narrative inherits none of it.

## Shared scene and assembly practice

- For new or materially revised character-performance scenes, run
  `acting-direction` before shot design, record `## Performance plan` in the
  scene, then use `seedance-acting-console` to encode its relevant beats.
  Both `film-production` and `micro-drama` enforce the
  [performance contract](.agents/contracts/performance-direction.md).
  Review `acting.plan_bound` before submission and inspect actual registration,
  listening, response and delivery before take selection or promotion.
  A camera move or correct transcript does not prove convincing acting.
- For staged fights, use `seedance-fight-choreography` and review
  `fight.readable_exchange`: stable participants, action/reaction, readable
  interactions, prop ownership and end-state continuity. Style is selected,
  never a compulsory JKD default. Preserve the approved outcome and medium.
- `scene-craft` owns scene writing/auditing; its five-element engine remains
  explicitly selected. Quiet, wordless and observational work need not gain
  a reversal, emotion change or reaction close-up to pass. Preservation-only
  edits inherit acting; static assets do not acquire performance requirements.
- Write an ordinary shot directly with `seedance-prompt` from its event or sustained state, source locks and what the audience must see or hear. Record that direction in the existing scene and shot files. Use `seedance-shot-design` for requested coverage, difficult staging or a diagnosed readability problem. Choose camera, lens, light and pace independently when useful.
- Body energy follows approved intent, separately from camera energy and edit
  rhythm. Speech needs readable performance, not a kinetic cap. Coverage may
  repeat framing, eye level and equal lengths without turn or standout-image
  quotas. Preserve actual blocking and coherent requested camera paths.
- Resolve audience response, attention and ending only when the premise is open.
  Plan sound/editorial intent before generation and evaluate actual takes and
  the final cut against project-specific criteria with timestamped playback and
  listening evidence. Optional coverage never authorizes additional generated clips.
- Blocking: use `blocking-map` for planning when needed, preserving the
  approved medium. Maps are analysis-only by default; translate staging into
  prompt text and follow the current reference contract and verified tool
  capabilities. Do not infer a reference role from a prior production.
- Inspect location plates for unintended visible features. Separate recurring
  or story-critical props under the element-identification threshold rather
  than making a prior scene's door arrangement universal.
- Native generated audio is sufficient unchanged. Finalization does not authorize
  normalization, padding, trimming, mixing, carving, word surgery or native-audio
  suppression. Preserve supplied masters and independent audio tails. Only
  explicitly requested or approved audio changes use editing tools; requested
  silence and exact-master preservation remain scoped capabilities. Inspect and
  report defects, never silently repair them. Native sound needs no separate
  preparation, mix evidence or audio-file lock; retain take/final listening
  review and Studio provenance under the audio-video alignment contract.
- Track continuity of state across episodes: wardrobe, wetness, injuries, locked
  doors and where each character is, with `series-continuity`.
- Studio rebuild: `sync` appends new frames at the end and `place` refuses a take of
  a different length. Reconcile additions and retiming explicitly in Studio;
  never rebuild over manual edits automatically. `editorial.py export/check/reconcile`
  snapshots the actual edit without applying order.
- Route cut review to `editorial-review`, cue/mix/listening evidence to
  `sound-post`, sidecars to `subtitle-sidecars`, and delivered language versions
  to `production-localize`. Retain `microdrama-subtitles` and
  `microdrama-localize` as compatibility entrypoints.
- Named delivery uses `deliverables.py validate/bind/lock/status` by explicit ID.
  Bind an explicit unit render record, inspect the output and record its own
  final decision; never substitute the newest proxy or another unit's master.
  Units with named outputs need exactly one `primary: true` delivery index entry;
  completion requires that ID's current binding and named lock.
  Only `cut_id: main` is supported. Publishing remains separately authorized.

## Local production state

`projects/<production>/` is the durable local source of truth (one project per
production or connected series; retain the micro-drama series-production
reference for existing series) and is not committed
(`/projects` is ignored). Use lowercase kebab-case ids, scene ids with at least two digits and
shot ids with three digits in steps of ten. Keep a short `handoff.md` in each project.

## Security

Resolve credentials from runtime configuration (`BYTEPLUS_MODELARK_API_KEY`); never
output or commit credentials, `.env` files or signed URLs. Validate external data,
use subprocess argument arrays, confine project paths including symlinks.

## Verification

```bash
uv sync --locked
uv run python .agents/scripts/validate_workspace.py --offline
SHOWCASE_BROWSER_SMOKE=1 STUDIO_SMOKE=1 DELIVERABLES_MEDIA_SMOKE=1 \
  uv run python -m unittest discover -s tests -v
uv run ruff check .agents/scripts tests .agents/skills/scene-board-sheet/scripts \
  .agents/skills/subtitle-sidecars/scripts .agents/skills/microdrama-subtitles/scripts
uv run mypy .agents/scripts .agents/skills/scene-board-sheet/scripts
uv run mypy .agents/skills/subtitle-sidecars/scripts
uv run mypy .agents/skills/microdrama-subtitles/scripts
uv run python -m compileall -q .agents/scripts .agents/skills/scene-board-sheet/scripts \
  .agents/skills/subtitle-sidecars/scripts .agents/skills/microdrama-subtitles/scripts
git diff --check
```

Use the configured Node/Chrome and FFmpeg runtimes for gated tests. Run subtitle
type checks separately because both compatibility entrypoints share a module name.
For untracked runtime additions, use a prospective portable inventory with the
workspace validator; do not stage files merely to satisfy that check.
Report pass, fail or not-applicable for each. A missing runtime or unavailable tool is
not a passing test.

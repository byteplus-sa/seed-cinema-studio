# Seed Cinema Studio

An agent-driven production workspace for cinematic shorts, films, episodic shows
and micro-drama with BytePlus Seedream, Seedance and Seed Audio. HyperFrames Studio
remains the editor and review surface; this is not a new standalone application.
Format, genre, medium, audience, language and delivery are independent choices.

Native generated audio is sufficient unchanged. Finalization never requires an
FFmpeg pass, normalization, padding/trimming, mixing, carving or word splicing.
Requested silence, exact-master preservation and audio edits remain scoped
capabilities. Native sound needs no separate preparation or mix evidence;
Studio render provenance and actual take/final listening review remain distinct
requirements. See [Audio preservation](.agents/contracts/audio-video-alignment.md).

## Prompts Without MCP

No usable `ark-mcp` connected? Describe the content you want and receive
paste-ready prompts, ordered reference bindings and separate model parameters
in chat. No generation credentials, Studio project, asset locks or production
setup are required; prompt files are saved only when requested.

With usable MCP connected and no saved prompt-only default, say
**"Generate this video"** to authorize generation for that task, or **"Prompts
only"** to keep writing-only delivery. Connection
alone does not authorize generation. To use an alternative, explicitly say
**"Generate this with Ark CLI"**; the CLI must support the required operation
and existing safeguards. There is no automatic CLI fallback. Use `/setup` to
remember prompt-only mode and other local preferences. After an interrupted
submission, recover the same task instead of resubmitting. See
[Generation access](.agents/contracts/generation-access.md).

The production APIs and workflows below apply only to authorized production;
prompt handoff does not initialize a root or unit Studio project.

The local implementation of `PLAN_SEED_CINEMA_STUDIO.md` supports validated
`production.json` manifests, scoped request/decision lifecycles, independent unit
Studio stages, explicit editorial snapshots and named delivery bindings. This
describes available APIs, not a fully verified release. Micro-drama retains prior
production evidence. The active technical pilot uses explicitly labeled synthetic
decision fixtures to exercise strict selection gates; those are not genuine
production decisions. Synthetic render/decode results are not creative-pilot
approval. Feature-length readiness requires measured
trials; custom formats also need scoped capacity and creative checks.

Legacy projects retain root `studio/`; manifest-backed projects use
`units/<unit>/studio/`. There is no automatic migration of active productions and
no automatic repository or checkout rename. The local Python package metadata is
`seed-cinema-studio-tools`, with dependency versions unchanged. This does not
rename schemas, lock namespaces, commands or production paths, publish a package,
or install additional workflows.

Generation does not require a project/unit budget or cost estimate, and legacy
spending caps do not gate preparation, registration, submission or retakes.
`budget_report.py PROJECT` remains a read-only cost report: it separates
estimates, confirmed billing, reservations and unknown exposure by currency.
Native drafts, review, provider limits, duplicate protection and
registry locks remain in place. Existing budget metadata is not rewritten.
New context version 2 ignores budget-only metadata edits. Historical context
version 1 remains readable for reconciliation; new submissions require explicit
re-preparation instead of silently migrating old hashes or approvals.

## Production routing

| Intent | Owner |
| --- | --- |
| Original narrated illustrated story short or Zelva-inspired short | `illustrated-story-short` plans the art, voice and motion. For authorized production, hand the plan to `film-production`. |
| Original animated short led by narration across visual styles | `narrated-animated-short` uses the selected read to plan visual beats, style, camera and physical action. For authorized production, hand the plan to `film-production`. |
| Cinematic short, film, episodic show, custom narrative, or unspecified production format | `film-production`; follow the supplied script or treatment |
| Explicit micro-drama format | `micro-drama`; choose market and episode structure from the brief |
| Existing composition edit or render | HyperFrames domain skills and `studio_project.py` |

The project-local HyperFrames entry point applies this routing before its upstream
workflow table. Narrative work does not need the absent `general-video` workflow.
New micro-drama briefs use `profile_revision: 2`. Add `episode_recipe: serial` for the conventional hook, turn, cliffhanger and cards. Existing unversioned productions retain revision 1.

Write an ordinary shot directly from its action or sustained state and what the viewer should see or hear. For requested coverage or difficult staging, `seedance-shot-design` can plan the shots. Scene, acting and staged-exchange guidance is available when the brief calls for it. See the [performance contract](.agents/contracts/performance-direction.md) for applicable evidence and actual-take review.

Shared choices and compatibility rules live in the
[production brief contract](.agents/contracts/production-brief.md) and
[production profiles](.agents/catalog/production-profiles.json). Profiles disclose defaults; confirmed
creative choices and locks win. No market is assumed. `project.md` remains the
canonical shared brief; a manifest's unit brief supplies scoped creative choices.
`init`/`sync` generate the selected unit's HyperFrames `BRIEF.md` adapter with
context and source hashes. It is not a second editable authority. User-authored
or manually changed adapters require explicit reconciliation.

## Production scope

Without a manifest, existing commands address root `studio/`. A validated
`production.json` selects ordered scene membership and unit briefs; scene/shot
IDs and shared `elements/`, `task_ids.json` and `drafts.json` stay at the production
root. Invalid or ambiguous manifests fail closed, never fall back to legacy.
One unit can be selected implicitly; multiple units require `--unit` for
unit operations. `status` without `--unit` returns aggregate unit status.

For an already validated manifest-backed project, the unit command forms are:

```bash
uv run python .agents/scripts/production_context.py /path/to/project --unit ep001
uv run python .agents/scripts/studio_project.py init /path/to/project --unit ep001
uv run python .agents/scripts/studio_project.py sync /path/to/project --unit ep001
uv run python .agents/scripts/studio_project.py stage /path/to/project --unit ep001 show
uv run python .agents/scripts/studio_project.py status /path/to/project --unit ep001
```

For forwarding commands put `--unit` before `PROJECT`:
`studio_project.py hf --unit ep001 PROJECT preview --no-open --json` and
`studio_project.py record-render --unit ep001 PROJECT FILE ...`. Shared
canon decisions remain production-scoped through `lock-element`; `sync-elements`
copies only each unit's declared required canon. Unit selections, stages,
provenance and renders cannot stand in for another unit's evidence.

Validate an explicitly supplied project-relative candidate without activating it:

```bash
uv run python .agents/scripts/production_context.py /path/to/project \
  --manifest production.plan.json --unit ep001
```

The candidate must reference existing briefs and scenes. Validation checks
membership, paths, profiles and context identity without writing production state;
it is not migration authorization. Do not activate or relocate an existing
production as a side effect. Active scoped work uses request v3 and decision v2.
V3 binds typed context and a normalized shared project digest; historical v1/v2
hashes remain unchanged. See [version boundaries](.agents/contracts/production-versions.md)
and [Studio/approval commands](.agents/contracts/production-policy.md).

## Editorial and delivery

`editorial.py export`, `check` and explicit `reconcile` capture and validate the
actual selected unit's Studio edit. They never apply a proposed order to Studio.
The snapshot supports straight cuts, trims and gaps, not arbitrary effects or
alternate cuts. `sync` preserves manual timeline edits.

`deliverables.py validate|status|bind|lock PROJECT DELIVERABLE_ID` resolves the
unit from the indexed deliverable. Binding requires an explicit `--render-record`
from `studio_project.py render` and `--expected-revision`; locking additionally
requires a reviewed, mode-authorized `--decision`. A proxy, language version or
another episode's render does not replace a named lock merely by being newer.
For units with named outputs, mark exactly one delivery index entry in
`production.json` as `primary: true`. Unit completion validates that ID's current
binding and named lock; missing or ambiguous primary selection blocks completion.
Only the primary cut `main` is supported. Technical validation is not playback,
listening, native-language review or creative proof. No automatic creative
approval, provider generation or publishing follows from these commands.

## Markets and languages

| Need | Skill |
| --- | --- |
| General narrative development from a supplied script or treatment | `story-development`; the `film-production` orchestrator composes `scene-craft` for scene craft |
| General Seedance prompts, preserving selected model | `seedance-prompt`; same-skill mode references and caller-verified execution controls |
| Explicit micro-drama stories for any market, language or genre | `microdrama-story-formats` |
| Spoken dialogue in any language, with a native-language check | `seedance-prompt-25-dialogue` |
| Filipino market pack (reference example) | `filipino-micro-drama` and `seedance-prompt-25-filipino` |
| Add a new market pack | [docs/ADD_A_MARKET.md](docs/ADD_A_MARKET.md) |

Resolve exact model and operation before language or genre. The retained 2.5
language snapshot is not a guarantee for another profile. Separate lip-sync
audio is opt-in. [Execution profiles](.agents/contracts/seedance-execution-profiles.md)
bind current provider/model/operation/transport/revision evidence independently.
Exact standard/Premium keep native Draft-first policy; other verified ordinary
previews are paid and non-promotable. Unknown mechanics block execution, not writing.

## Setup And Updates

Run **`/setup`** (or "run setup") for a short interview about prompt-only versus
agent assistance, speed versus quality, verified model alternatives, independent
review/approval preferences, prompt detail, language and creative style.
Save workspace-wide defaults or overrides for a named production after confirming
the summary. Preferences live in ignored `.agents/local/` files and are read in
future sessions. "Use agent mode for this task" leaves a saved prompt-only default
unchanged. Preferences never grant generation permission or bypass native drafts.
Existing production and unit briefs are not rewritten by setup.
The hardened preference helper needs no-follow descriptor-relative file APIs;
unsupported runtimes, including standard Windows Python, use native file tools
with disclosed limitations or chat-only setup when safe writes are unavailable.

Run **`/update`** (or "update this repo") with either a Git checkout or a ZIP
download. Git updates preview incoming commits before an approved fast-forward.
ZIP updates use a pinned HTTPS download or a user-supplied local archive, staged
outside the workspace. Preview conflicts before applying; first-time differing
files without a baseline are conflicts. Preferences, production assets and local
customizations are preserved, with replacement backups and revision tracking.
The automated ZIP helper needs macOS/Linux Python 3.11+, not Git or uv;
unsupported environments use the manual side-by-side fallback in the skill.
No dependency installation, execution of received code, commits or pushes are
implicit. Slash-command discovery depends on the host agent.

## Layout

| Path | Contents |
| --- | --- |
| `.agents/skills/` | Production orchestrators and independent specialist skills, one folder per skill |
| `.agents/contracts/` | Production, routing, identity and naming contracts the skills cite |
| `.agents/scripts/` | Request preparation, task registry, catalog sync, validation and `studio_project.py` (HyperFrames Studio bridge) |
| `docs/` | How to add a market |
| `projects/<production>/` | Local, uncommitted: shared canon/registry and either legacy root Studio or validated manifest-backed unit Studios |
| `tests/` | Studio, registry, approval and validation tests |

## Skills

Ark MCP usage guidance comes from the global skill at
`~/.agents/skills/ark-mcp/SKILL.md`; no project-local copy or alias is shipped.
Repository contracts remain authoritative for generation scope, review,
model selection and persistence. If the global skill is missing, report it
and use live MCP tool schemas and official documentation; do not recreate
a local bundle. Loading the skill does not configure or connect an MCP server.

Edit skills only under `.agents/skills/`.

| Skill | Summary |
|---|---|
| **acting-direction** | Plan character intentions, listening and performance beats before shot design; prompt-only direction, with no generation or take approval. |
| **story-development** | Prepare source-preserving premises, treatments, outlines and script-led scene lists without imposing a format formula. |
| **series-continuity** | Maintain shared story state and character-knowledge continuity with scoped, evidence-backed contradiction audits. |
| **editorial-review** | Review actual cuts and explicit edit snapshots for coverage, pacing and continuity without applying Studio edits. |
| **sound-post** | Write edit-bound sound cue sheets, mix decisions and honest listening evidence without generating or mixing media. |
| **subtitle-sidecars** | Write multilingual SRT/WebVTT from locked text and measured timing using the retained shared subtitle engine. |
| **production-localize** | Localize delivered films, shorts and episodes through explicit routes with source preservation and honest language and lip-sync QA. |
| **brief-intake** | Shape intent-led briefs; hand off footage for native-first, capability-checked analysis while preserving confirmed decisions. |
| **color-grade-palettes** | Compose requested or delegated custom looks as prompt palettes or high-bit-depth-safe post grades, preserving ungraded conform and source locks. |
| **ffmpeg** | Video and audio processing with FFmpeg. Use for format conversion, resizing, compression, audio extraction, and preparing assets for editing and assembly. Covers converting GIF to MP4, resizing video, extracting audio, compressing files, and any media transformation task. |
| **filipino-micro-drama** | Opt-in Filipino-market micro-drama stories and episode briefs with genre formulas and cultural context, preserving approved words and requested language, register, code-switching and subtitle choices. Story material only. |
| **film-production** | General narrative orchestrator for cinematic shorts, films, shows and custom production, with scoped Studio edits and preserved legacy workflows. |
| **html-graphic-render** | Author and render exact-size static posters, cards, product grids, UI, and transparent overlays from one project-local HTML entrypoint with CSS/SVG dependencies, exact-copy checks, and schema-valid provenance. |
| **hyperframes** | HyperFrames entry point with local narrative routing to film-production, preserved micro-drama workflows, and composition/editing domains; no workflow installation. |
| **hyperframes-animation** | Atomic motion rules, multi-phase scene blueprints, transitions, and the seven runtime adapters (GSAP, Lottie, Three.js, Anime.js, CSS, WAAPI, TypeGPU). |
| **hyperframes-audio** | Mixing audio already placed in a composition — fades, crossfades, ducking, effect chains, automation envelopes, and submix buses. |
| **hyperframes-cli** | HyperFrames CLI development loop — init, add, catalog, capture, lint, check, snapshot, and render workflows, run through the pinned workspace entry. |
| **hyperframes-core** | Composition contract for renderable HTML video — timing data-attributes, clips, tracks, sub-compositions, variables, determinism rules, and validation. |
| **hyperframes-creative** | Non-animation creative direction — design specs, palettes, typography, narration, beat planning, audio-reactive visuals, and brand style. |
| **hyperframes-keyframes** | Seek-safe 2D/3D keyframes — punch-ins, camera moves, Ken Burns, match-cut handoffs, masks, SVG morph/draw, and runtime-specific APIs. |
| **hyperframes-registry** | Search, install, and wire hosted registry blocks and components into compositions before hand-building named visuals. |
| **hyperframes-studio** | Working with a person in HyperFrames Studio — when a message asks for a change at all, how a new film is planned and built, and timeline layout conventions with safe zones; the final gate runs through studio_project.py check. |
| **illustrated-story-short** | Plan original shorts with Seedream character and location art, measured Seed TTS 3 narration and Seedance camera movement. |
| **narrated-animated-short** | Plan narration-first animated shorts across visual styles with measured cues, Seedream art, Seedance motion, and playback checks for style, camera and physics. |
| **media-review** | Emergency OS-player fallback when the required HTML/browser review surface is unavailable. |
| **microdrama-story-formats** | Offer micro-drama story formats for the requested market and language; preserve custom structures, confirmed scripts and subtitle choices. |
| **microdrama-localize** | Orchestrates localizing a delivered episode to another language: register-preserving translation, subtitles, route choice (subtitles only, line-scoped re-voice, full regenerate), and approval, reconciliation and QA gates. |
| **microdrama-subtitles** | Writes per-language SRT/WebVTT sidecars from locked dialogue and measured timing, with CJK and right-to-left safe wrapping, reading-speed and cue-length limits, and episode offsets. |
| **micro-drama** | Produce source-led micro-drama episodes with optional serial recipes, mode-aware review, native drafts, multilingual subtitles and Studio delivery. |
| **prompt-review** | Review BytePlus prompts in strict review_mode or for explicit review/required rules; default generation uses minimal inline preflight without full checklists. |
| **roblox-style-voice** | Write Roblox-style narration and generate it with Seed TTS 3 through a compatible MCP connection. Includes a reusable MP3 reference and a script handoff at 1.05×. |
| **story-short-voice** | Write and synthesize expressive short-story narration with Seed TTS 3 using authorized voices, a reusable example script, and a 1.12× starting pace. |
| **scene-board-sheet** | Derive a scene's storyboard record from its shot plan at L1, L2 (default) or L3, register generated and edited panels, plan panel-only repairs, and build annotated sheets, an animatic and a static review page. |
| **seed-audio-prompt** | Write structured Seed Audio 1.0 prompts for full-soundscape audio generation including dialogue, music, SFX, and ambience. |
| **seed-audio-15-prompt** | Repository-managed, prompt-only optimization for explicitly selected Seed Audio 1.5 speech, soundscapes, visual-script conversion and stem separation; no API execution. |
| **seed-tts-3** | Author explicitly selected Seed TTS 3 speech with sentence-level tags, pronunciation guidance, multilingual passages and stable dialogue turns; no API calls or audio generation. |
| **seed-genjutsu** | Write source-preserving swap, motion-transfer and restyle prompts; characters, restyle and motion use default-on Seedream 5.5 scene preparation with explicit opt-outs, two-stage gates and caller-owned execution. |
| **seedance-acting-console** | Encode supplied performance plans as concise Seedance intent, trigger and response cues; preserve framing, restraint and dialogue locks. |
| **seedance-camera-presets** | Compose prompt-only camera moves and framing, including optical zoom, Dutch angle, dolly, orbit, FPV, whip pan, and single, two-shot, over-the-shoulder, point-of-view and insert framing. |
| **seedance-character-sheet** | Write video turnaround and performance-card prompts from selected character designs, with separate appearance, performance and voice roles; state studies are explicit and experimental. |
| **seedance-fight-choreography** | Plan fictional screen-fight beats with stable participants, readable reactions and prop continuity; prompt-only, with style explicitly selected and outcome locks preserved. |
| **seedance-lens-presets** | Compose lens, focus and sensor intent as visible targets; scope reliability evidence and offer authorized post alternatives without changing the selected model. |
| **seedance-lighting-presets** | Translates a named lighting setup (rim light, backlight, golden hour, night and moonlight, soft/hard light, three-point, Rembrandt, practicals, silhouette, contre-jour) into a Seedream `Lighting:` recipe and a matching Seedance phrase, and words timed light cues inside a shot. |
| **seedance-pacing-presets** | Compose prompt-only rhythm, speed ramps, time-lapse, freeze frame, progressive part-by-part changes and named picture/audio transitions, including match cuts, dissolves, wipes and J/L cuts. |
| **seedance-prompt** | Use unified 2.5-based composition with reference, edit, extension and staging guidance for any selected Seedance model; preserve source locks and caller-owned execution. |
| **seedance-prompt-25-dialogue** | Direct spoken dialogue for Seedance in any language: native-language check, register and accent, code-switching, and word-scoped repairs. |
| **seedance-prompt-25-filipino** | Opt-in Filipino dialogue support preserving approved words and requested language, register, code-switching and subtitle choices; separate accent notes, listening-based pronunciation review and opt-in separate lip-sync audio. |
| **seedance-shot-design** | Design requested coverage, resolve difficult staging and preserve the scene’s intended action, sound and source locks. |
| **seedance-virtual-portrait** | Prepares direct portrait inputs and reusable ModelArk character assets, and diagnoses provider reference errors. |
| **seedream-character-outfit** | Write clothing-only Seedream prompts preserving the approved parent's identity, medium, anatomy, views and background, with scoped changes and derivative QA. |
| **seedream-character-sheet** | Write static character identity sheets in the selected medium and anatomy, using back, front and face views by default while honoring requested coverage. |
| **seedream-character-sheet-cleanup** | Cleans Seedream character sheets by removing the head from the full-body panels so only the close-up panel keeps a readable face. |
| **seedream-edit** | Prepare bounded Seedream image edits with point or bounding-box targets, preserving the selected model and verifying provider and connected-tool support before submission. |
| **seedream-location-asset** | Writes structured Seedream prompts for cinematic location assets and reusable environment sheets. Use for creating locations, interiors, exteriors, set references, or establishing stills. |
| **seedream-prompt** | Write Seedream prompts for synthesized or edited imagery while routing exact typography, pricing, CTA, product grids, logos, and pixel layouts to deterministic graphics. |
| **seedream-prop-asset** | Writes structured Seedream prompts for prop and product identity sheets after the prop threshold and acquisition-first check. Shows front and back views by default, adding a side view when the user asks or the object needs it. Use for held, recurring, story-critical, or scene-variant objects that Seedance must reproduce. |
| **seedream-storyboard** | Create, revise, and optionally generate production-ready cinematic storyboards—from one hero panel with alternatives to a multi-panel continuity sequence—with BytePlus Seedream. Boards are planning and review artifacts, never Seedance references. |
| **showcase-html** | Maintain the HTML production canvas of pre-Studio canvas projects and build ad-hoc comparison pages (optional for Studio projects). |
| **template-factory** | Adapt one video using direct reference by default or storyboard on explicit request. Prepare supporting assets as needed and compare the take with the source. |
| **setup** | Interview users and remember safe workspace or production preferences across sessions without starting generation. |
| **update** | Preview Git or staged ZIP updates, preserve local work and preferences, and apply only reviewed changes with backups. |
| **blocking-map** | Tigran's project-agnostic method for giving Seedance character DISPOSITION via a color-coded outline schematic — a "staging reference" (blocking map). |
| **scene-craft** | Apply the five-element dramatic engine when selected, preserving supplied scripts, alternative narrative structures and intended shot duration. |

## Setup

`seed-tts-3` is adapted from a user-supplied consolidated prompting bundle.
Its catalogue snapshots retain provenance without internal-only links.
It is maintained manually outside automated sync allowlists; existing audio
defaults and generation permissions are unchanged. Source metadata and reviewed
bundle hashes live in `skills-lock.json` and `.agents/catalog/`.

```bash
uv sync --locked
uv run python .agents/scripts/validate_workspace.py --offline
uv run python -m unittest discover -s tests -v
```

Credentials come from runtime configuration (`BYTEPLUS_MODELARK_API_KEY`); never commit `.env` files.

## License

Repository-authored code and documentation are licensed under the
[MIT License](LICENSE). Third-party components and assets retain their own
licenses and notices; this license does not relicense those materials.

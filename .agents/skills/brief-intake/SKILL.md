---
name: brief-intake
description: Shape production briefs and scoped revisions. Use for a brief interview, directing proposal or directing bible with an inline scene breakdown. Preserve source canon. Writing only.
---

# Brief Intake

Translate intent into a usable creative direction. Genre is context, not a
lookup key that selects a look. Preserve the user's existing creative choices
and authorization; distinguish recommendations from confirmed decisions.

Format, genre, medium, audience, language and delivery are independent choices.
Use the shared [production brief](../../contracts/production-brief.md) and
[production profiles](../../catalog/production-profiles.json) contracts.
`project.md` owns shared direction; the manifest's selected unit brief owns
unit-specific direction and exceptions within shared locks. A HyperFrames
`BRIEF.md` adapter is not a second editable brief. Never edit the generated
adapter; flag any user-authored or modified adapter for reconciliation. Its
source hashes bind the brief files, not the contents of outside bibles they link.

Record `review_mode: default|strict` independently of `approval_mode`. Missing
means `default` for new actions; invalid values fail. An explicit unit-brief
override applies only to that unit; shared canon keeps project mode. Default
uses minimal inline preflight and final-output sanity, one image unless another
count is requested, and no full prompt-review report/checklist unless required
checks apply. Native Draft-first for exact standard 2.5 and Premium and applicable performance checks
remain required in both modes. Strict retains the full workflow. Do not infer
strict from approval mode or turn a review preference into consent or a lock.

Use the selected format and preserve the script, medium, pacing and ending. New micro-drama projects use the neutral profile. Historical projects keep their recorded defaults; see the production brief contract.

## When to use

Use during project development, when a brief needs sharpening, or when the user
requests recommended directing choices. This leaf capability writes a brief or
proposal; it does not invoke other skills or generate media.

## 1. Read intent and constraints

Read the supplied brief and existing confirmed decisions first. Extract:

| Input | Question it answers |
| --- | --- |
| Audience and context | Who sees it, and where or under what viewing conditions? |
| Intended reaction | What should the viewer feel, understand, remember, or do? |
| Central visual idea | What specific event, contrast, image, or recurring action carries that reaction? |
| Story/product truth | Which supplied facts, characters, relationships, and claims must remain accurate? |
| Target market (optional) | Country or region, dialogue language and variety, subtitle languages, platform and audience; user-defined and free-form, never assumed (see the production brief contract) |
| Production format | Explicit format or selected workflow; otherwise general narrative, not assumed micro-drama |
| Medium and delivery | Preserve medium, duration, aspect, resolution and frame rate independently; provider capabilities do not follow from canvas dimensions |
| Constraints | Runtime, format, available references, delivery needs, forbidden changes |
| Tone/genre references | What useful quality is being borrowed, and which convention should be avoided? |
| Confirmed decisions | Which axes and identities are already accepted? |
| Where the feeling lives | Which channels carry the intended feeling: performance, sound, light, framing, edit, literal effects or a combination? |
| Source bible | Is there a source text, script, brand book or prior canon whose lines and details must survive every stage? |
| Quality bar | Whose reaction is the bar: a named person, the user's own taste, or a past version of the user? |
| Sound plan | Does anyone speak on camera, or is the sound ambience, score or silence? |
| Look | Is this preservation/conform, a requested look, or delegated art direction that can propose a custom palette, lens or capture-format look? |
| On-screen copy | Which titles, captions, CTA, logo or end card does the piece carry, and is any label required? |

When a tone or genre reference is a **concrete brand video ad or other footage**
(URL, campaign name, or user-supplied file) meant for visual or motion
inspiration, record it under constraints or creative intent and **hand off** —
this skill does not download or analyze media. Downstream work must obtain
decodable local media for native inspection, with timestamped visual evidence
and local timing measurements. Route a reference-led remake or adaptation to
`template-factory` for native keyframe inspection and direct video reference
by default. Use storyboard mode if the user explicitly requests it. Prepare
supporting assets as needed and preserve the selected production format, unit
brief, and privacy constraints.

**Interview or draft?** Use the conversation, supplied sources and confirmed
choices to answer the questions above; they are not a form to send. Interview
first when the user asks for an interview or when a missing, nondelegated
answer would materially change this work. Typically ask 1-3 conversational
questions about the decisions that matter most. For example: “What should the
audience understand by the end?” or “Which part of the account must stay
exactly as it happened?” Tailor the questions to what is already known.
Stop there and wait. Do not append sample scenes, a tentative treatment or a
bible for the user to correct. `approve_for_me` does not answer for the user
or cancel a requested interview. After a partial reply, use what it settles
and ask only about the remaining material gap. Once ready, write the requested
direction in that reply without another intake or blanket sign-off.

For delegated creative authorship, invent in-scope fictional staging, actions,
imagery, performance intentions and visual metaphors that serve the brief.
Label additions as creative proposals, not established source facts or user
approvals. Preserve factual claims, supplied scripts, identities, source edits
and explicit locks. A source-preserving task changes only its authorized
`may_change` scope; creative delegation does not reopen protected material.
When no interview is requested and the material choices are supplied or
delegated, draft directly. An absent genre, scene title or incidental setting
is not a blocker. Delegating staging does not delegate the ending or supply
a missing source. Never invent source facts, audience research or claims.
Keep proposals within the selected production/unit scope and preserve shared canon.

Three questions sharpen a dramatic brief without adding a questionnaire.
Answer them from the brief when you can and ask only when the answer changes
the result:

- **Where does the feeling live?** Suggestion, spectacle, absurdity, intimacy
  and counterpoint are equal tools. Choose their scale and frequency from
  intent, without a ceiling on stylized imagery or a minimum spectacle quota.
  Preserve quiet observation when requested; maximalism need not be reduced
  to a single symbolic image. Fast, loud or saturated is not inherently better.
- **Is there a counterpoint?** A location, prop or sound that plays against
  the genre can suggest a fictional world's rules without dialogue (an exam
  held in a barn may suggest improvised care, not prove there are no clinics). Propose one only
  when it serves the reaction.
- **What is the bible?** When a source exists, list the lines, images and
  details that must survive, and recheck them at script, generation, edit and
  music. Fidelity to the source is a confirmed decision, not a style.

State the creative spine in one sentence: **For [audience/context], show
[specific idea] so the viewer [intended reaction].** This is an aid to reasoning,
not mandatory output syntax. A static asset can use a visual contrast rather
than a narrative event; a sound-only brief can use a sonic idea.

### Full multi-scene brief

Once material choices are settled or delegated, return three compact sections
for a full multi-scene brief. Respect a narrower request or supplied format.

- **Creative Bible** — State the premise, audience response and visual and
  sound direction. Include relevant characters, world and continuity anchors.
- **Scene Breakdown** — Follow the audience through the scenes in order.
  Connect each action or hold to its purpose, the state it leaves and a
  visible or audible check.
- **Project Rules** — Separate confirmed locks and prohibitions from proposed
  choices. Identify allowed variation, local exceptions and the source or
  approval behind each constraint. Keep unresolved decisions explicit.

For authorized project creation, save all three sections as brief prose.
Keep shared direction in `project.md`. With a validated active `production.json`,
put the selected unit's scenes and local exceptions in its source brief.
Only confirmed shared decisions belong in project-wide `locked` metadata.
Without a manifest, keep them in `project.md`. Update only the requested
scope in existing projects. Never edit a generated `BRIEF.md` adapter.
Chat-only briefs stay inline.
If a requested save has no clear, writable destination, return the prose
inline and explain what is missing. Only report a save after verifying it.

### Scope and handoff

**Directing bible or direct answer?** Once ready, give the smallest useful
bible for linked scenes or deliverables that need shared direction, or on
explicit request. For one prompt, a still, an audio cue, an observational
hold or a narrow revision, apply the locks and answer directly. An explicit
interview or bible request changes that scope; it need not add a plot.

State what the audience should perceive. Turn that theme into a few things a
viewer could see or hear; say what holds across the work and what varies by
beat or location. Cite applicable source rules at their page, section or
beat; keep new direction `proposed`. For a family of non-narrative assets,
apply the rule to each relevant asset with its own check; do not turn assets
into scenes.

For a narrative directing bible, a multi-scene brief or a requested breakdown,
**write the scenes in order in the answer**, even if none were named. Use a
short numbered list or table; one sustained scene is enough if it serves the
brief:

- **Supplied structure:** Extract the script or outline in its given order.
  Keep existing IDs, page/section or beat locators, exact supplied wording,
  reveal order and locks. If sources disagree, cite both; ask and wait if
  their precedence matters and the user has not resolved it.
- **No supplied structure:** Propose a provisional sequence with descriptive
  scene labels. Distinguish the proposed divisions and staging from any
  sourced facts within them. Do not attribute invented events, IDs or dialogue
  to the source.
- **Each scene:** Give its purpose, what we would see or hear happen (or hold),
  what changes, carries forward or remains true at its end, and a concrete
  cue for checking that the direction reads in that scene. Include timing
  only when pacing or a runtime constraint matters; label estimates as such.
  Follow the material, not a three-act template, scene quota or shot pattern.

Keep the bible inline unless brief edits are authorized; then use scoped brief
prose, not a new file or required field. The inline breakdown is not a second
script, a formal scene manifest or a shot plan. `story-development` owns the
formal ordered outline or versioned scene list when requested; the supplied
script or existing scene record remains authoritative.
One changed exception affects only its dependent cues in the selected unit.
Text review checks that a cue is specified; only playback or listening can
establish that it worked. Keep rule IDs, rationale and review notes out of
model prompts. This branch adds no stage, blanket approval or generation.
See the [interview](references/worked-repairs.md#from-interview-to-scenes)
and [script extraction](references/worked-repairs.md#two-scenes-one-handover) examples.

For new or materially revised moving-image work with an unresolved premise,
settle a compact premise: intended audience response, what carries attention,
and why the ending matters. Attention may come from curiosity, texture,
recognition or sustained observation, not necessarily conflict or a reversal.
Use supplied writing first. Offer different mechanisms with tradeoffs when
exploration is requested or delegated; do not substitute alternatives for an
unanswered interview question.
Do not reopen a settled premise for a single-prompt edit.

## 2. Settle the production-critical defaults early

Three choices change how footage is generated, so record them in the first
proposal for any moving-image brief instead of discovering them at assembly.
Each is a proposal with a reason until confirmed. When the brief already
settles one (a "silent" spot is `silent`), record it in one line without a
question; static images and sound-only briefs skip the ones that do not apply.

- **Audio route.** Choose by sound ownership, not the presence of speech.
  `native` serves on-camera dialogue and requested diegetic sound, including
  wordless scenes; `picture_only` serves an exact master or controlled post
  sound, with silent picture and the authorized bed added in post; `silent`
  preserves purposeful silence. Separate lip-sync audio remains opt-in:
  use `lipsync_audio` only for a requested separate dialogue track. Preserve
  accepted routes. A draft may propose sound or leave its route open. If audio
  ownership is unresolved and materially changes the brief, ask at intake
  unless the choice was delegated. Resolve it before generation.
  Wordless scenes may use native sound. Confirm supported controls;
  native audio may add unwanted speech or music despite exclusions. A post
  bed needs cue alignment to the measured cut, not a promise of frame sync.
- **Look.** For delegated art direction, propose a custom palette, lens
  character or capture-format look when it serves the idea; no preset name
  is required. A neutral or ungraded look is equally valid. For technical
  conform or source-preserving work, retain original colours and optics
  without added grade, grain, halation or vignette unless that axis is
  authorized to change. Preserve approved palettes and explicit ungraded
  delivery. Record the proposed route: video texture/format treatments belong
  in post; a generation-time colour or lens proposal must say what it changes.
- **Sound and editorial intent.** Before generation, name a few picture-and-sound
  beats: what the edit reveals, withholds or emphasizes, and whether sound leads,
  accompanies, contrasts or falls silent. These are provisional intentions,
  not final cue times or a requirement to acquire audio early. Conform final
  cues to the measured edit and verify by actual playback/listening.
  For ads and TVCs too, choose coverage from the idea, not five-second
  sequences, mandatory moves or a standout-image quota.

Also list the on-screen copy as post overlays: generated footage stays
text-free, and no "AI-generated" or "fictional" label is added unless the user,
platform or brief requires it.

## 3. Choose the appropriate depth

- **Fast proposal (default):** give one compact treatment tied to the creative
  spine and the axes needed to execute it. Settle sound ownership and any required look. For ordinary video, state what happens and how the viewer can tell. Add camera, lighting or energy language only when it carries a choice. Do not
  produce alternatives or a questionnaire merely because a project is new;
  resolve an open premise as above before treating a direction as settled.
- **Exploration:** when the user asks for directions, alternatives, or help
  choosing a concept, offer two materially different treatments. Distinguish
  them by central idea, viewpoint, or emotional strategy, not a lens or palette
  swap. Each names its idea, key visible/sonic moment, rationale, and tradeoff.
  Do not generate either or treat a recommendation as selection.
- **Full Q&A (opt-in):** conduct the interview across replies. Start with the
  most consequential open choices and wait; use each answer to guide the next
  question. Explore applicable axes in depth without revisiting settled ones.

For example, an invitation to feel welcome might use a subjective doorway view
with people making room, or a still overhead table accumulating personal objects.
The alternatives change the storytelling mechanism; warmer versus cooler grading
of the same shot does not constitute two treatments.

## 4. Derive applicable axes from the idea

Every recommended choice needs a concrete visible or audible purpose and a
tradeoff where it affects feasibility. Choose coherent instructions over an
exhaustive preset stack. A held two-shot can preserve a relationship with a single sentence. Select axes independently and leave incidental choices open.

| Axis | Derivation | Composition hint for a calling agent |
| --- | --- | --- |
| Structure | Follow the material's progression or sustained state; one-off static assets need no plot | `scene-craft` |
| Acting | Specify an observable reaction/tactic only if a performer matters; match detail to framing | `seedance-acting-console` |
| Camera | Choose viewpoint, framing, movement or stillness that reveals the central idea; repetition and variety are both available | `seedance-shot-design`, then `seedance-camera-presets` |
| Lens | In delegated art direction, propose custom perspective, separation and optical character; preserve source optics and lens locks in scoped edits | `seedance-lens-presets` |
| Lighting | Motivate a source and its direction, and let it change meaning across the scene | `seedance-shot-design`, then `seedance-lighting-presets` |
| Grade | Propose a custom look within delegated art direction; preserve approved palettes and ungraded conform/source edits; disclose prompt versus post route | `color-grade-palettes` |
| Pacing | Give the action enough time; stillness, repetition, contrast, and escalation are choices | `seedance-pacing-presets` |
| Staging | Define geography only when action or relationships depend on it | `blocking-map` |
| Medium | Preserve requested medium; propose only when the idea benefits from that choice | `seedance-prompt` |
| Audio | Record the audio route (native, picture only, lip-sync audio, silent); separate lip-sync audio remains opt-in | `seed-audio-prompt` |

These hints do not require loading sibling skills. Never require acting for a
product-only still, a camera move for an audio brief, or a speed ramp because a
genre is energetic. Genre examples such as noir concealment or comic reaction
holds are optional creative heuristics, not model requirements or performance
claims. A bright noir comedy can use information withholding in cheerful light;
it need not inherit a neon palette or fear performance.

For hybrid briefs, combine compatible intent, not the first matching genre row.
When signals truly conflict, preserve explicit choices and identify the smallest
remaining decision. Explain what each interpretation would make the viewer feel.

## 5. Confirm and persist the right scope

Present the proposed direction with reasons, then identify decisions actually
requiring acceptance: a new concept, a changed lock, or an impactful assumption.
For project work, read `approval_mode` from `project.md`. In `approve_for_me`,
the agent may confirm disclosed creative defaults against the brief and record
their rationale; in `ask_for_approval`, leave them proposed until the user
accepts the displayed set. Do not demand a fixed checklist of confirmations
for prompt-only drafts. Silence and an undisplayed default do not approve a
set. An explicit acceptance of a displayed set confirms that set. Existing task
instructions can already establish an accepted choice; do not request it again.

When creating a micro-drama project, write `profile_revision: 2` in the shared `project.md`. Only add `episode_recipe: serial` for a selected serial recipe. An existing unversioned project retains revision 1.

When project-file updates are in scope, record shared choices in `project.md`;
do not promote a selected unit's choices into shared canon. For example:

```yaml
creative_intent:
  audience: first-time visitors
  reaction: feel welcome
  central_idea: a crowded table makes room for one more place setting
  feeling_lives_in: the space the family makes, not anyone's words
  quality_bar: the user's memory of their grandmother's table
  on_screen_copy: end card with the dinner date, added in post
  source: user_confirmed
directorial_axes:
  energy:
    value: restrained
    rationale: a quiet welcome reads as warmth, not spectacle
    source: proposed
  camera:
    value: overhead start, slow lateral drift as each setting arrives, low-angle hold on the extra place
    rationale: the change in shared space carries the welcome, and the final hold lands it
    source: proposed
  lighting:
    value: warm overhead lamp as the one source; the extra place catches the light last
    rationale: the light moves attention to the new place
    source: proposed
  grade:
    value: ungraded, original model colours
    rationale: the warm lamp already carries this quiet treatment; a post look adds nothing here
    source: defaulted
  audio_mode:
    value: picture_only
    rationale: an ambience-and-score piece; native audio can add speech or music, so the bed is built in post
    source: user_confirmed
    approval_evidence: "User accepted silent picture with a post ambience bed."
locked:
  audio_mode: picture_only
```

`proposed` means recommendation; `defaulted` means a disclosed working assumption;
`agent_confirmed` is a mode-authorized brief decision, and `user_confirmed`
records an explicit user choice. Only confirmed choices enter `locked`, and an
agent cannot replace a `user_confirmed` lock. Preserve prior evidence for unchanged
choices. Scene overrides carry their own value/source/evidence and do not overwrite
project-wide locks. For a one-axis revision, change that axis and identify any
actual downstream dependency; do not reopen the whole brief. In prompt-only or
chat-only work, return the proposal without creating project files.

## Worked repairs and checks

Read [worked repairs](references/worked-repairs.md) when a proposal feels generic,
a hybrid brief produces competing defaults, alternatives differ only in style,
or an ad brief leaves its sound and shot structure to the edit.
These are hypothetical teaching cases, not measured generation outcomes.

Before returning a proposal, check that it serves the stated reaction, names a
specific idea, says where the feeling lives, respects constraints, accepted
choices and any source bible, records the audio route and look for moving
images, and omits irrelevant axes. Resolve audience response, attention and
ending when open; alternatives differ in mechanism, not palette alone.
Unknowns remain labeled; recommendations remain unapproved until a
mode-authorized decision is recorded. Evaluate the reasoning and usefulness,
not exact headings.

---
name: hyperframes
description: Author, edit, animate and review HyperFrames HTML video compositions. Use for composition structure, motion, design, Studio layout and authorized audio edits. Narrative production stays with Cinema's existing orchestrator and provider media follows workspace routing.
---

**Workspace overlay:** Read [workspace rules](references/workspace-overlay.md)
before the upstream guidance below. They preserve the pinned 0.8.141 runtime,
privacy, production ownership, audio preservation and brief-led creative choices.
Use the repository entrypoints; do not run usage beacons or automatic upgrades.

# HyperFrames

## Workspace production routing

Apply this Cinema overlay before upstream intake, project creation, story,
review and render recipes. A specific edit, inspection or render remains that
operation; questions and holds do not authorize changes.

| Intent | Route |
| --- | --- |
| Explicit micro-drama format | `micro-drama`; preserve an existing selected micro-drama workflow and its market writers |
| Original narrated illustrated story short or Zelva-inspired short | `illustrated-story-short` plans art, voice and motion; hand authorized production to `film-production` once |
| Original animated short led by narration across visual styles | `film-production`; preserve the selected visual style, narration, timing and unit brief. Planning alone does not authorize production. |
| Cinematic short, film, episodic show, or custom narrative production | `film-production`; preserve the supplied script or treatment |
| Unspecified production format | `film-production`; do not infer micro-drama from aspect, runtime, genre or medium |

`film-production` owns the production lifecycle after a narrated-short creative
handoff. This skill owns composition craft, not another production lifecycle.
Do not install `general-video` or any other absent workflow. A narrative needs
no imposed Hook/Turn/Cliffhanger, duration threshold or to-be-continued card.
Explicitly selected micro-drama keeps its existing route and disclosed defaults.

Follow the [workspace routing contract](../../contracts/routing.md) and
[production brief](../../contracts/production-brief.md). `project.md` remains
the canonical shared brief. With a validated `production.json`, resolve the
selected unit brief and `units/<unit>/studio/`; multiple units require explicit
selection except aggregate `status`. Invalid manifests fail closed. Without a
manifest, retain the root Studio layout. Never activate or migrate a production
as part of this skill update.

Unit `init`/`sync` generate `BRIEF.md` with `flow: companion`, context and source
hashes. It is a generated adapter, never a second editable brief. Reconcile
user-authored or modified adapters explicitly; skip upstream intake and do not
overwrite canonical briefs with `SPEC.md`, a story interview or global memory.
The APIs implement `PLAN_SEED_CINEMA_STUDIO.md`; this is not creative-pilot
approval, feature-length readiness or authorization for paid generation.

Run `studio_project.py COMMAND PROJECT --unit ID` for unit operations.
For forwarded arguments, scope comes first:
`studio_project.py hf --unit ID PROJECT preview --no-open --json` and
`studio_project.py record-render --unit ID PROJECT FILE ...`.
Use `studio_project.py check` and `studio_project.py render` for the production
gate and hash-bound final render. Studio feedback uses `preview --context --json`
or `--selection --json` through the pinned wrapper. Do not run upstream history
or desktop commands automatically.

Preserve manual Studio edits: `sync` appends new frames and does not reorder a
timeline. `editorial.py export/check/reconcile` records supported edits without
applying order. Named deliveries use `deliverables.py` with an explicit unit
render record and their own lock, never the newest project-wide render.
Only primary cut `main` is supported; unsupported edits remain reported gaps.

The production owner composes `story-development`, `series-continuity`,
`editorial-review`, `sound-post`, `subtitle-sidecars` and `production-localize`.
Keep legacy micro-drama entrypoints. Approval and review modes, listening,
provenance and source locks remain authoritative; no provider operation,
publishing or extra approval ceremony follows from upstream examples.

## Composition capability

HyperFrames renders editable HTML by seeking a paused timeline frame by frame.
Use `index.html` for variables and scene mounts, `compositions/` for scenes
and `assets/` for media and fonts. Use the pinned workspace entrypoints
described by `hyperframes-cli`. Production initialization belongs to the
production owner. Site capture requires a requested, authorized source.

Preserve audio, aspect, frame rate, approved copy and creative locks. Add
music, effects, narration or captions only within scope. Use workspace
routing for media and check `hyperframes-registry` before building a named
effect, transition, caption style, chart or card by hand.

## Contract

Use the pinned check's diagnostics and inspect the actual result.

1. Every timed element has `class="clip"`, `data-start` and `data-duration` in seconds, and shows over `[start, start + duration)`: land an end state just before its end. `data-track-index` is only a Studio lane (clips that never overlap share one: `references/format.md`); paint order is `z-index`.
2. The video's length is the root's `data-duration`: overrun is cut, an early end holds the last frame.
3. Each composition builds one paused timeline and registers it after its tweens: `window.__timelines["<data-composition-id>"] = tl`.
4. No `Date.now()`, unseeded `Math.random()`, network fetches, timers or `repeat: -1`. Everything visible is a function of timeline time.
5. Never tween `display`, `visibility` or `autoAlpha` on a `.clip`; animate a child. Nested layers hide by `autoAlpha`, not `visibility`.
6. No CSS `transform` on an element GSAP transforms; animate transforms, not `left`/`top`/`width`/`height`.
7. Never `play()`, `pause()` or seek media. A `<video>` keeps its sound with `data-has-audio="true"`, else it is `muted`; music, voice, replacement sound and J/L cuts are a separate `<audio>`.
8. Every `<audio>` has an `id` or it is left out of the mix. No `crossorigin` on media. Time the `<video>`, never its wrapper.
9. Verify actual font availability and glyph coverage. Load missing licensed faces via `@font-face` from `assets/fonts/`.
10. Asset paths: `assets/...` (no leading `/`), in sub-compositions too.
11. Use verified media treatment for authorized grades, grain, blur and vignettes on footage. Never apply CSS filters to footage.
12. A scene file puts its styles, markup and scripts inside `<template>` and styles its root as `#root`. Intended overflow or overlap: `data-layout-allow-overflow`, `data-layout-allow-overlap`.

## Keep it editable

Studio edits the tags you write.

- One scene per sub-composition, short readable ids; the root holds only scene hosts, media and audio.
- Timed elements are written in the HTML, not made by script, each with a stable `id`.
- Copy, brand colours and swappable media are variables (`data-var-text`, `data-var-src`, `var(--id)`).
- One kind per track: `data-track-kind="graphics"` on scene and overlay hosts, `captions` on the one host that holds every caption group.
- Content stays inside the 90% action-safe box, captions and key text inside 80% title-safe; Studio draws the guides, never add them.

## Work loop

1. Start with the selected project and preferences. A question or hold calls
   for an answer. For a scoped edit, inspect the current selection, timeline
   and manual changes. Keep existing work intact.
2. For an open concept, use only the relevant type guide below.
   [Story](references/story.md) and [specification](references/spec.md) can
   help explore alternatives when needed. A settled brief needs no repeat
   interview, new specification or fixed number of alternatives.
3. Inspect changed regions with supported snapshots. Use the project's
   check and review gates, including [review](references/review.md) when
   applicable. Resolve errors and record warnings or unavailable evidence.
4. Return a verified Studio preview for preview requests. For authorized
   delivery, follow the existing approval mode and render gates. Never add
   an automatic pause, desktop launch or upload from an upstream example.

## What to read

| The request | Read |
| --- | --- |
| Reference-led remake or established episode style | Follow workspace routing and the approved source or style references |
| Another film's style on a new topic | `references/look.md` |
| Launch, promo, feature | `references/types/launch.md` |
| Explainer, tutorial | `references/types/explainer.md` |
| Music video | `references/types/music.md` |
| Chart, numbers | `references/types/data.md` |
| Vertical or social clip | `references/types/vertical.md` |
| 3D, simulation, generative | `references/types/3d.md` |
| Character, mascot, story short | `references/types/character.md` |
| A real place or map; a website, PR or script; kinetic type | `references/film.md` |
| Captions; cards over a talking head | `references/captions.md`; `references/overlays.md` |
| Motion: eases, titles, cuts, punch-ins, speed, holds | `references/motion.md` |
| Scenes, attributes, media, lint; GSAP, Lottie, 3D, canvas | `references/format.md`; `references/runtimes.md` |
| Explicitly requested mixing, fades, ducking or carve | `references/mixing.md`; `audio/scripts/carve.mjs` |

For decks, Remotion or Figma, check the installed catalog before routing.
Use [skill lifecycle](references/skill-lifecycle.md) for explicit maintenance
questions. Preserve the renderer pin and privacy settings.

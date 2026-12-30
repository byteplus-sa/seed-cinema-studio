---
name: story-development
description: Prepare premises, treatments, outlines and script-led scene lists. Use for narrative development or adapting supplied material. Do not use for generation or production orchestration.
---

# Story Development

Act as an independent leaf. Write development artifacts only; never invoke
sibling skills, generate media, initialize Studio, or approve production.
Follow the [development contract](../../contracts/production-development.md).

## Inputs

Require the scoped brief and any supplied screenplay, treatment, outline,
rights restrictions and creative locks. Record the intended unit or legacy
project scope. Ask only for missing choices that would materially alter the
story. Genre, medium, language, audience, runtime and delivery aspect are
independent; a vertical canvas does not imply micro-drama.

## Procedure

1. Read supplied material in full. For project files record relative paths
   and SHA-256. For an idea supplied in chat, work inline without inventing
   files or hashes. Distinguish source facts, locks, proposed additions and open
   questions. Never rewrite or replace the supplied files.
2. Choose the smallest requested development output. For a breakdown of a
   supplied screenplay, make a faithful scene list first and separate adaptation
   notes; preserve exact lines and reveal order. For a new screenplay draft,
   develop the premise, treatment and ordered outline first. A directing bible
   guides how a beat reads; it does not require a new script or scene list.
3. Preserve the brief's dramatic and stylistic intent, ending, quiet held
   moments and wordless passages. Do not impose Hook/Turn/Cliffhanger, a fixed
   scene count, a grade, a to-be-continued card or a duration from another format.
4. When a scene list is in scope, use stable scene IDs, source page/section,
   setting and time, participating characters, visible action, narrative
   purpose, incoming/outgoing state, exact supplied dialogue references and
   duration estimate if useful. Estimates are planning, never measured timing.
   Where a directing rule matters, reference its heading or ID in the shared
   or selected unit brief, its status, and the action or sound to check. Keep
   exceptions with their unit; do not create a list just to carry direction.
5. Separate suggested revisions from the faithful extraction. Identify which
   locks, source lines and downstream scene IDs each proposal would affect.
   Where sources disagree, cite both locators and leave the choice unresolved.
   Carry existing IDs forward rather than renumbering approved scenes.
6. Return the requested text inline unless project artifacts are in scope;
   for those, give output paths and source hashes. State assumptions, open
   questions and what changed. Label new prose `draft`; cite actual authorization
   for confirmed choices. A written cue is not playback or listening evidence.

## Outputs

For project artifacts, use `development/<unit>/` for versioned `sources.json`, `treatment-vNN.md`,
`outline-vNN.md`, `script-vNN.md` and `scene-list-vNN.md` as requested. A
legacy scope can use a documented stable label such as `main`; this does not
activate a production manifest or unit Studio. Omit redundant outputs when a
locked source already supplies them.

The calling orchestrator may compose scene-craft specialists for a separate
dramatic pass. This leaf returns material and questions, not instructions to
load another skill. Source fidelity is not proof of creative quality.

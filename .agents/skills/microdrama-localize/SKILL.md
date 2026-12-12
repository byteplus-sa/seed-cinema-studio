---
name: microdrama-localize
description: Orchestrator for localizing delivered micro-drama with preserved sources and honest lip-sync QA. Use for a new episode language or market version. Do not use for isolated subtitles or first production.
---

# Microdrama Localize

Use this orchestrator for a delivered micro-drama episode. Follow the
[shared localization protocol](../../contracts/production-localization.md)
directly. Keep the existing micro-drama entry and reference paths. Neither
orchestrator calls the other. For a translation draft or route comparison,
answer in chat and stop before production. Apply
[generation access](../../contracts/generation-access.md) before provider work.

## Prepare the version

1. **Identify the master.** Confirm the selected unit, source master and
   hash, locked lines, measured windows, canon and language locks. Reuse
   the brief, glossary and optional market card. Ask only for missing choices
   that affect the result. Preserve all source files and earlier versions.
2. **Translate.** Keep speaker, addressee, register, names, story beats and
   reveal placement. Preserve the actual ending and any selected hook timing.
   Use [translation and register](references/translation-and-register.md)
   for the sheet and natural-speed fit. Obtain text acceptance and keep
   cultural review separate. Mark `native_checked` only with actual
   native-speaker confirmation.
3. **Select the [route](references/routes.md).** Respect the requested route.
   Otherwise propose the least costly option that meets the goal. Never
   upgrade a subtitle request into a paid operation.

| Route | Change | Lip-sync evidence |
| --- | --- | --- |
| A. `subtitles` | Keep picture and audio. Use the existing master without rendering. | `not_applicable` |
| B. `revoice` | Replace authorized lines only. Preserve picture, timing, music, effects and room tone. | Source-language mouths remain. Record `approximate` only after inspection. |
| C. `regenerate` | Produce new clips with current canon and fresh reviews. Recheck continuity, wardrobe, geography and any selected hook window. | Record `native` only when playback demonstrates it. |

## Execute and inspect

- For B or C, verify the selected model, operation, language, voice and
  reference roles before generation. Use a dialogue or market specialist
  only for an applicable binding. Keep unsupported speech experimental or
  obtain a confirmed alternative. Never infer tool support from a language list.
- Follow the [production policy](../../contracts/production-policy.md) and
  shared protocol for review, approval, registration and reconciliation.
  Preserve user locks. Keep failed and pending operations in `task_ids.json`.
  A timeout is a recovery case, never permission to submit again.
- Studio renders a **new version** for B or C. Compare every spoken line
  against the locked target text with word-level speech-to-text, check order
  and speaker, and listen for pronunciation, accent, identity and continuity.
  Verify clean decoding, preserved audio tails and any requested delivery
  specification. Audio correction requires explicit scope.
- Once the delivered timeline is known, use `microdrama-subtitles` with
  locked target text and measured timing for each subtitle language. Check
  `<master-stem>.<language-code>.srt` beside that exact master, review
  warnings and view at least one line per language in a real player,
  including right-to-left and non-Latin scripts. Keep footage text-free.
- Run the shared QA checks. Label missing playback, listening and cultural
  evidence `unverified`. Provider success enters `review`. Return the
  translation sheet, versioned deliverables, preservation record, QA and
  open defects. Report estimated and confirmed costs separately when known.
  Validate with `production_post.py localization`, close applicable Studio
  stages and update `handoff.md`. Validation cannot certify listening,
  creative approval or applied Studio edits.

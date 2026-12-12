# Routes

Respect the requested route. Otherwise choose the least costly option that
meets the goal and record the reason in the localization note.

## Choosing

| Situation | Route |
| --- | --- |
| The audience accepts reading subtitles over the source audio | A |
| The audience needs spoken audio in their language and the picture must stay | B |
| Lip sync in the new language matters and the user accepts new clips | C |
| Target language is not on the native list and spoken audio is required | B with a verified audio tool, or C with annotation as an experiment, or an explicitly requested audio-first track |
| The language is unverified and subtitles meet the request | A first; upgrade later |

## A. Subtitles only

1. Translate and get the text accepted.
2. Run the subtitle script once for the requested languages using delivered timing.
3. Place the sidecars beside the master; no new render is needed. Note the
   master hash the timing was measured against.
4. If the master is later re-rendered or retimed, regenerate the sidecars.

## B. Line-scoped re-voice, source soundtrack kept

Keep the delivered video and its soundtrack (music, effects, room tone) and
replace only the spoken lines.

1. List the lines to change and their windows. A line cannot outlast its
   window; shorten the translation instead of stretching speech.
2. Verify the selected operation's language, input roles and output behavior
   with current capability evidence. Preserve the selected speaker. Choose
   one supported route under the [localization protocol](../../../contracts/production-localization.md).
   - For full-soundtrack video conditioning, verify `text_video_to_audio` or
     its actual binding accepts the original video with audio and returns
     the complete soundtrack with only the authorized speech changes.
   - For stem-based work, use verified separation, retain music, effects
     and room tone, and generate only the new lines within their windows.
     Verify the tool's voice-reference and duration controls. Text-to-audio
     alone never demonstrates video conditioning.
   - If neither route can preserve the soundtrack, report the gap. Offer
     subtitles without silently changing a spoken-language request.
3. Assemble the explicitly requested replacement audio in Studio and
   render a new master version. Audio preservation and scoped editing follow
   [video-to-video inputs](../../../contracts/video-to-video-inputs.md).
4. Report wrong words and agree a scoped repair before audio editing.
   Do not mandate word surgery, fades or pitch/gain matching. Compare actual
   voice and continuity after any approved edit; missing listening stays unresolved.
5. Preserve native audio without a finishing pass. Only an explicitly requested
   loudness specification scopes an approved correction under the
   [audio-video alignment](../../../contracts/audio-video-alignment.md)
   contract.

Mouths still move for the source language. Say so in the lip-sync verdict; it
is a known limit of route B, not a defect to hide.

## C. Full regenerate

New Seedance clips with dialogue in the target language.

1. Resolve the exact selected model, operation and transport before the language
   check. A 2.5 language list is not evidence for a different profile. Compose
   neutral craft with `seedance-prompt`; use `seedance-prompt-25-dialogue` only
   for its applicable 2.5 binding. Keep every canon binding, shot plan and
   reference from the source clips.
2. Exact standard 2.5/Premium require verified native `draft: true` at 480p,
   preparation, review, registration and submission. Select the successful exact
   task under the approval mode, then promote by `draft_task_id` within expiry
   using unchanged creative/reference identity and model/transport/profile.
   A verified ordinary preview is non-promotable: final generation is a new
   reviewed and registered paid request. It cannot substitute for mandatory
   native Draft; unknown support blocks execution, not dialogue writing.
3. Picture can change even with identical inputs. Treat the result as a new
   cut: re-run picture QA, continuity across clips, and any approved cold open window.
4. Same dialogue QA gate as the source episode: word-by-word speech-to-text
   diff against the locked target text before a take passes.

## Mixed language

Preserve approved names, forms of address, code-switching and emphasis.
For new lines, test placement and intelligibility in context. If playback
reveals a missed word, offer a delivery or timing change before proposing
new wording. Never rewrite locked dialogue to suit a language heuristic.

# Production Recipe

Read [the entrypoint](../SKILL.md). Use this reference from canon through
delivery. These are working practices, not provider guarantees. Confirmed
casting, medium, scene structure and timing override creative defaults here;
approval, review and submission gates remain unchanged.

`review_mode: default` (also when absent) uses minimal inline preflight and
final-output sanity, not the full QA gates below. Strict retains those gates.
Explicit required checks and supplied reports remain binding in either mode.
Approval authority is independent; never invent listening or user acceptance.

## Canon

- Character sheets: three-panel identity sheets on a neutral background with
  full wardrobe and every always-worn item visible in each panel. Reject a
  candidate whose accessories move between wrists or panels.
- Preserve the brief's approved age, features, expression and medium, including
  weary or weathered characters. Check identity and readability at delivery
  size; do not require bright eyes, soft faces or warm, endearing elders.
  Character morality does not prescribe attractiveness.
- Spread a natural range of complexions and hair silhouettes across the cast
  instead of one shared tone, so each character is distinct at thumbnail size.
- Location plates: empty establishing views that fix the landmarks the story
  needs (which side the stairs are on, where the door opens).
- Follow the [prop threshold](../../../contracts/element-identification.md#prop-threshold).
  Reuse an approved reference for a branded, recurring or story-critical
  object. Describe incidental items directly, including unmarked surfaces
  where appropriate.
- When new images are needed, request one per element in default, three
  in strict, unless the user specified a count. Inspect the actual results.

## Storyboards

Optional planning and review boards. For a scene board, derive the panel count
from its L1/L2/L3 level (L2 by default), rather than a fixed grid count. **Never bind a
storyboard grid or panel as a Seedance reference.** Boards with corner
numerals can leak digits into the top-left of shots even with a "do not copy
panel numbers" clause, and sketch or watercolour looks can bleed into the
footage. Translate each panel's framing, blocking
and end state into the clip prompt text instead. Skip the stage when the shot
plan already carries the staging.

## Clip prompt

Build an ordinary shot directly with `seedance-prompt` from the intended event and observable outcome. When a coverage plan exists, carry its selected framing, camera path and light direction. Optional
hook/turn/cliffhanger templates do not require distinct shots or close-ups.
Repeated `performance_hold` shots are valid when they serve the scene. Bind
element references (character sheets, location plates, threshold props), plus
a dedicated approved blocking map only when explicitly selected and
supported. Otherwise use it for analysis and translate staging into text. A
blocking map is a separate control artifact, never a board panel or overview.

State:

- Identity bindings for every character sheet, location plate and prop, with
  exact head counts and "each character keeps their own face, hair and
  wardrobe".
- For character sheets on plain studio backgrounds: "every shot takes place in
  <location>; the sheet's studio background is not part of the scene", because
  a gray sheet background has bled into close-ups.
- Hands by anatomy and frame side ("her right hand, frame-left"); the model
  reads left and right as the character's own side.
- Speaker attribution for every line, exact dialogue in `{braces}`, and the
  dialogue language and register.
- Sound design stated positively ("only room tone and footsteps under the
  dialogue"). Seedance often adds a score or sting anyway; review what arrives.
- A closing line that keeps the frame clean: plain surfaces, no captions,
  subtitles or on-screen text.

### Dialogue timing

Budget from measured delivery or a native-language-informed read:

- Fit each line in its intended window, including pauses and required response.
  About 2.2 words per second is a provisional English estimate, not a gate.
- Derive onset and tail from performance and the intended ending without fixed
  margins. Judge final action by readability, not a state-change quota.
- Preserve locked words; propose retiming or splitting before authorized
  rewrites. Additional generated clips require authorization.
- Choose hook words that speech-to-text transcribes cleanly; a garbled first
  word costs the hook.
- Trimming a clip's head does not lengthen the tail after the last word.
  A readable abrupt ending is valid; propose an edit or authorized retake
  when actual playback shows the required response is lost.

## Draft, review, promote

Use this native Draft sequence for exact standard 2.5 and Premium in both
review modes. Other models follow their verified [execution profile](../../../contracts/seedance-execution-profiles.md).
An ordinary preview is separately authorized and non-promotable. Unknown
controls block execution. Register every paid operation before submission.
Review depth does not waive draft selection, assembly or promotion source safety.

1. Submit each clip as a 480p native Draft (`draft: true`) with its frozen,
   reviewed request. Draft independent selected clips in parallel within
   authorization; an optional template never authorizes extra generations.
2. QA the Draft with the gates below and record a selection.
3. Record the draft task ID with `draft_ledger.py`, then promote the selected
   Draft with its `draft_task_id` within 7 days to the delivery resolution
   recorded in the brief. Follow the
   [draft and promotion contract](../../../contracts/draft-promotion.md). The promotion
   reuses every input; a prompt fix needs a new Draft.
4. Recheck the final at the selected depth. Repeat applicable dialogue
   checks because words and timing can change.

## QA gates per take

| Gate | Evidence |
| --- | --- |
| Technical | ffprobe: 480p draft or resolved delivery target, video-stream duration, audio stream |
| Picture | Frames about every 1 s plus top-left corner crops, viewed directly: identity, wardrobe, geography, anatomy, baked-in text or digits, black side bars |
| Dialogue | Word-timed speech-to-text diff against locked lines: every word, correct speaker, order, and the tail after the last word; listen to disputed words because ASR can be wrong |
| Temporal | Actual playback covering the full take when native video tools are available; otherwise supported video analysis such as `seed_understand` on an uploaded take. Check motion plausibility, unnatural head or body turns, duplicated props and visible lip sync; frame samples alone are insufficient |
| Listening | Listen through the full soundtrack when native audio tools are available. `seed_audio_understand` on an audio extract under 25 MB can flag leaked score or stings but can mislabel music; flagged or contested audio needs direct listening, and accent verdicts need a native listener |

Honor explicitly requested provider analysis. Record what each inspection covered;
unavailable temporal, dialogue or listening checks remain unresolved and cannot
be promoted to a passing take from frame samples or a summary.

Hard-gate failures: identity swap, wrong speaker, missing or wrong word in a
locked line, baked-in text, broken anatomy, impossible motion, wrong location,
and a missing declared critical event or performance response. Optional camera
or turn markers are not artistic gates. Use project-specific criteria with
timestamped actual playback/listening evidence for takes and the final edit. Soft
defects (small continuity slips, softness, a missing planned cut or move on
another shot) are recorded, not retaken.

## Retakes and repairs

- Correct hard-gate failures with a targeted prompt change as a new Draft.
  No budget-related retake count or generated-seconds cap applies.
- Prefer a deterministic post repair when it is invisible: crop or delogo for a
  leaked corner mark, a centre punch-in for black side bars, or removing a
  defective shot from inside a multi-shot clip and dissolving across the gap
  when no dialogue is lost.
- **Audio edits require explicit user scope.** Report heard defects and offer
  a scoped retake or audio edit. Do not prescribe word splicing, loudness
  matching, fades or re-voicing merely to finalize. Preserve picture and
  untargeted sound in any authorized edit; inspect actual voice and continuity.
  Unavailable listening remains unresolved.
- Record every repair beside the clip with its source hash and command.

## Cost reporting

Use verified pricing for the exact model, operation, resolution and billing
unit under [routing](../../../contracts/routing.md). Record the source.
Separate drafts, promotions, finals and retakes, and keep estimates distinct
from confirmed billing. A promotion is a paid operation. Missing prices stay
unknown and do not block generation. Do not impose per-episode spending caps.

## Assembly

- Default order, only when adopted by the brief: cold open (the first line of scene 1), title card, the rest of the
  scenes with 6-frame dissolves, a 12-frame dissolve into the to-be-continued
  card.
- No grade unless the brief records a look: keep the original Seedance colours. Probe the actual
  stream depth, range, primaries and transfer before conform. Never infer
  or relabel color from the codec. Obtain approval for required conversion.
- Preserve native audio unchanged through the confirmed picture assembly.
  No automatic padding, trimming, normalization, fades or gain matching.
  Preserve independent tails; a timing mismatch requires a scoped decision.
- Some FFmpeg builds lack `drawtext`. Render cards as deterministic PNGs and
  subtitles as a sidecar. Add no AI or fictional label unless required.
- Studio projects record shot-take selections with
  `studio_project.py record-selection` and picture and final-master
  locks with `studio_project.py record-lock`. For a revision after delivery,
  such as removing a shot the user dislikes, render a new master version with
  `studio_project.py render` (it never overwrites an earlier render).
  Separate audio locks are optional for explicitly requested audio work; native
  audio listening belongs in take/final reviews, not a separate mix artifact.
  Pre-Studio canvas projects record reviews and locks with the showcase-html
  `stage_lock.py` tool (`review`, `lock`, `advance`) and reopen with
  `stage_lock.py reopen --stage assembly-review`; the earlier version stays on
  disk either way.
- Some platforms play HEVC poorly. Use H.264 when appropriate for the
  confirmed delivery. Preserve originals and create compatible proxies for
  document playback when needed.

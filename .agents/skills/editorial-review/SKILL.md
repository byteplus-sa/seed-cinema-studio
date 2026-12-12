---
name: editorial-review
description: Review actual cuts for coverage, pacing and continuity with hash-bound notes. Use for assembly or editorial feedback. Do not use for generation, rendering or automatic timeline edits.
---

# Editorial Review

Act as an independent leaf. Review the supplied edit and write evidence;
never invoke sibling skills, place clips, render, or approve a stage. Read the
[post contract](../../contracts/production-post.md).

## Inputs

For a cut, require the actual watchable artifact and its hash. Use the
available Studio edit snapshot, selected take paths and hashes, source
durations and relevant story or continuity intent. Record the unit, primary
cut `main` and exact artifact reviewed. For a supplied Draft or take, record
the candidate's version, path and hash and the intended beat it must show.
A shot plan alone supports a coverage proposal, not a cut review.

## Procedure

1. For a standalone Draft or take, go directly to playback in step 3.
   For a cut, inventory the actual ordered placements and source trims.
   Keep Studio as the editable authority. Return a candidate snapshot
   separately. The caller owns explicit reconciliation of
   `editorial/<unit>/main.json` and preserves earlier versions.
2. When a snapshot is available, validate it with the read-only command below. Version 1 represents
   straight cuts, source trims and timeline gaps. For overlaps, dissolves,
   speed changes or unsupported layers, record the limitation and retain the
   actual Studio edit; do not flatten it to make validation pass.
3. Watch the entire relevant cut at playback speed. Log player/method, artifact
   hash and covered ranges. For a Draft or take considered for promotion,
   watch the whole candidate at normal speed, then step through each critical
   reveal, contact, response and landing that the brief identifies. Record
   the full playback interval, stepped frame or time ranges, and observed
   versus intended motion. Keep a take review separate from the Studio cut
   snapshot. Mark temporal criteria
   `unverified` if the required playback or frame access is missing.
4. Write timecoded notes for narrative clarity, coverage, eyelines, screen
   direction, state continuity, entrances/exits, pacing, transitions and
   opening/ending intent. Evaluate a quiet hold by its purpose; do not
   prescribe extra cuts merely because the camera is static.
   Compare what the edit reveals, withholds and emphasizes with the brief's
   project-specific artistic criteria for audience response, attention and
   ending. Repeated framing and equal durations can pass. A technical conform
   alone is not acceptance; extra generated coverage requires authorization.
   For character performances, compare the cut with the supplied performance
   beat IDs and critical criteria under
   [Performance direction](../../contracts/performance-direction.md).
   Check that trims retain registration, listening, response and state across
   cuts; fights retain readable exchanges and prop/participant continuity.
   Missing plan evidence stays unresolved, not invented. Do not report vocal
   delivery as verified unless the actual sound was heard.
5. For a bounded replacement, step across **both** splices. Compare the
   last retained frame and first replacement at the entrance, then the last
   replacement and first retained frame at the exit. Use the actual timeline
   frame rate or frame timestamps and the approved source ranges. Record
   those four frames and check for a missing or repeated frame, a change in
   screen direction, an action jump, or a broken sound or caption cue.
   For picture-only work with locked audio or subtitles, compare the actual
   outputs with the locked assets and sync using the
   [splice review notes](references/splice-review.md).
6. Separate observed defects, artistic suggestions and unavailable evidence.
   Each proposed trim/reorder names clip ID, old/new range, rationale and
   downstream effects on sound and subtitles. Never apply it in this leaf.
7. Return a versioned review with outstanding blockers and required rechecks.
   A passing technical validator does not certify the cut or close Studio.

```bash
uv run python .agents/scripts/production_post.py editorial projects/<slug> \
  --record editorial/<unit>/main.json --unit <unit>
```

## Outputs

For a cut, return the available edit record and `editorial/<unit>/review-vNN.md`, with
hash-bound observations. A candidate's `source_edit` binds the current Studio
entrypoint or a supplied exported edit snapshot; it is not a whole-Studio-tree
fingerprint. The calling integration must compare current selections, full
provenance and render state.

For a standalone Draft or take under review, return evidence tied to that
candidate for the caller's promotion decision. Keep planned checks separate
from observations and keep the Studio edit record scoped to the actual cut.

This leaf and its structural validator do not apply edits. The calling
integration can use `editorial.py export`, `check` and explicit `reconcile` to
bind the actual supported Studio edit and update its versioned snapshot record.
That runtime service validates whole-tree provenance and current selections;
it never changes Studio HTML. Do not claim that a proposed order is already
on the timeline.

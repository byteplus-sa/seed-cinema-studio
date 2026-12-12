---
name: subtitle-sidecars
description: Write multilingual SRT and WebVTT from locked text and measured timing. Use for film, short or episode sidecars. Do not use for translation, transcription or burned-in captions.
---

# Subtitle Sidecars

Act as an independent leaf. Write subtitle sidecars only; never invoke sibling
skills, translate, transcribe, generate media, alter a master or approve
delivery. Read the [shared subtitle contract](../../contracts/subtitle-sidecars.md).

## Inputs

Use the master stem, requested languages and one or more schema-version-1
dialogue files. Each line needs a speaker, measured `start_s`/`end_s`
and locked text keyed by language. Prefer stable, unique IDs. File
`offset_s` defaults to zero. Preserve all source files.

## Procedure

1. Confirm which exact master hash the timings describe and that the supplied
   text is locked or an approved translation. A heard wrong word is a take
   defect; never silently substitute it into subtitles.
2. Use measured placement offsets, not summed planned scene lengths. For
   a trimmed source, subtract the trim-in before adding the placement. For
   unit-local delivery, use that unit's clock. For an explicitly requested
   combined timeline, add each unit's measured start to its clip offsets once.
3. Use the brief or platform limits. Otherwise disclose the shared
   compatibility defaults. Aspect alone does not define the limits.
4. Run the retained `microdrama-subtitles` engine via this adapter. Supply
   all requested languages together for one preflight before any write.
5. Inspect every warning. Overlap trimming, short/fast cues and broken
   unspaced runs are defects to resolve or explicitly document. For strict
   timing, use `--overlap error`. Thai without spaces needs supplied U+200B
   word boundaries; the engine is not a dictionary segmenter.
6. Inspect the output against the exact master in the target player, including
   every non-Latin or mixed-direction language. Record real evidence or mark
   player review `unverified`. Script success is not listening or creative QA.

```bash
uv run python .agents/skills/subtitle-sidecars/scripts/make_subtitles.py \
  --input projects/<slug>/subtitles/scene-100.json \
  --master-stem short_master_v01 --language en --format both \
  --max-chars 42 --max-cps 20 --master-duration-s 7200 \
  --out-dir projects/<slug>/subtitles/out
```

## Outputs

Return `<master-stem>.<language-code>.srt` and optional `.vtt`, and the JSON
stdout report with hashes, cue counts and warnings. Never overwrite a sidecar
unless explicitly requested; use a new version stem normally. The writer
rejects source aliases and symlink/hardlink targets even with `--overwrite`.
Unavailable timing or missing language text blocks the relevant delivery;
never invent it. No-speech work has no dialogue sidecar unless another caption
requirement is supplied.

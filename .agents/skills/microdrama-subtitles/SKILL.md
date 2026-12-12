---
name: microdrama-subtitles
description: Write multilingual SRT and WebVTT for micro-drama from locked text and measured timing. Use for episode subtitle sidecars. Do not use for translation, generation or burned-in captions.
---

# Microdrama Subtitles

Write sidecars for the delivered episode. This independent compatibility
entry owns the shared engine. Follow the
[subtitle contract](../../contracts/subtitle-sidecars.md) for flags, timing,
language-specific limits and preservation checks. The generic
`subtitle-sidecars` adapter uses the same implementation. Neither leaf
loads the other. Translation, transcription, rendering and language selection
stay with the caller.

## Prepare the input

1. Confirm the exact episode master and hash, dialogue QA, requested languages
   and delivery limits. Use the optional market card's `subtitle_languages`
   if supplied. Never infer a translation language.
2. Use [dialogue JSON](references/input-format.md) per episode or clip.
   Keep locked words and accepted translations. A transcript supplies timing
   only. Report a spoken mismatch as a take defect.
3. Measure line times against the delivered edit. Apply placement offsets
   once, accounting for trims. A retimed or changed master needs a fresh
   check. Never add captions to generated footage.

## Generate and inspect

Pass all languages in one call from the repository root so the script can
preflight every translation and output before writing. The engine uses only
the Python standard library.

```bash
uv run python .agents/skills/microdrama-subtitles/scripts/make_subtitles.py \
  --input projects/<slug>/subtitles/scene-01.json \
  --input projects/<slug>/subtitles/scene-02.json \
  --master-stem <master-stem> --language en es --format both \
  --out-dir projects/<slug>/subtitles/out --master-duration-s <duration>
```

- Prefer a new version stem. Even explicit `--overwrite` rejects source
  aliases, symlink targets and hardlinked files. Exit 2 signals an error.
- Resolve or document warnings about fast or short cues, overlapping speech
  and split unspaced runs. Use supplied U+200B boundaries for scripts without
  word spaces. Never modify locked wording to silence a warning.
- Inspect at least one line per language against the master in the target
  player, especially RTL marks, mixed digits and non-Latin glyphs. Keep
  unavailable player checks `unverified`.
- Deliver `<master-stem>.<language-code>.srt` and any requested `.vtt`
  beside the master. Record the JSON report's cue counts, warnings and
  SHA-256 hashes. Sidecars stay outside the Studio render.

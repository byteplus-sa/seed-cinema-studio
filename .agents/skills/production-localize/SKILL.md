---
name: production-localize
description: Orchestrator for localizing delivered films, shorts and episodes with preserved sources. Use for new language or market versions. Do not use for first production or isolated subtitle files.
---

# Production Localize

This is an explicit orchestrator. Sequence only the specialists needed for
the chosen route; the leaves never invoke each other. Follow the shared
[localization protocol](../../contracts/production-localization.md) and
[production policy](../../contracts/production-policy.md).

## Scope and Preservation

**For translation drafts or route comparisons**, work from the available
material in chat. Mark missing inputs and stop before generation, registration
or Studio initialization. Apply [generation access](../../contracts/generation-access.md)
before provider work. For actual delivery, preserve the master, earlier renders,
scripts, locked lines, supplied audio and canon. Preserve the supplied ending,
quiet holds and wordless passages. Never invent dialogue or a subtitle gate.

## Sequence

1. Identify the selected unit, exact master and source hashes, measured line
   windows, target language, register and use limits. Reuse the supplied
   glossary and confirmed choices. Resolve only material gaps.
2. Prepare the shared translation sheet and obtain required text acceptance.
   Cultural claims remain `unverified` without native-speaker evidence.
3. Confirm the least costly [route](../../contracts/production-localization.md#explicit-routes)
   that meets the request. Respect an explicit choice. For subtitles only,
   keep the source master and skip directly to step 6.
4. Before spoken generation, verify exact model, operation, transport,
   language and input roles. Use `seedance-prompt-25-dialogue` only where
   applicable. The selected audio tool needs its own capability evidence.
   Apply the protocol's review, registration and recovery rules. Report
   missing support and propose alternatives without switching silently.
5. For re-voice, preserve speaker identity, source picture and background
   soundtrack. Replace only the authorized lines. For regeneration, use
   the existing video workflow with current canon, approved selections and
   separately inspected finals. Render a new version through Studio.
6. For each requested sidecar, use `subtitle-sidecars` with locked target
   text and measured timing from the **delivered version**. Recheck after
   a retime or master change.
7. Run the shared QA checks, including real playback, listening where
   audible, subtitle display and a route-specific lip-sync verdict. Return
   versioned outputs, translation sheet, preservation record and unresolved
   defects. The production owner retains Studio rendering and lock authority.

## Validation and Handoff

```bash
uv run python .agents/scripts/production_post.py localization projects/<slug> \
  --record localization/<unit>/<language>/record-v01.json --unit <unit>
```

The record validator is read-only. It checks current source/output hashes and
aliasing, not speech quality, identity, stream equality or approval authority.
Do not label a valid record a delivered or creatively approved production.
Retain `microdrama-localize` as the explicit micro-drama compatibility entry;
both entry points follow the same protocol, without recursively loading one
another.

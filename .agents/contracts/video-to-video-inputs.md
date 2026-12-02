# Video-to-Video Inputs

This contract covers identity references, source footage and audio preservation
for Seedance video-to-video work: Motion Transfer
(`seedance-motion-recast`), Object Swap (`seedance-object-swap`), Restyle
(`seedance-restyle`) and the Seedance VFX shot runner (not included in this workspace).
Template Factory follows the source footage and audio guidance.

Use supplied references of real people directly in supported roles without asking about account access. An explicitly selected reusable library asset must be active, accessible to the project and accepted for the intended reference role. Use an ordered reference label in the prompt and keep transport identifiers in the request.

## Source footage

- **Inspection.** Record duration, frame rate, aspect ratio, resolution, audio
  streams, cut times and SHA-256 before writing a prompt.
- **Length.** Check the selected model and route's current documented input
  limits. Preserve the source timeline; propose splitting only when current
  limits or inspected content warrant it, with user approval of the spans.
- **Trim by route.** Keep the original unchanged. Verify current duration
  increments and frame-count constraints before preprocessing either route.
  Never impose an empirical 8n+1 pattern, whole-second rounding or a prior
  run's duration tolerance. If a verified requirement needs trimming, padding
  or retiming, explain alternatives and timing/audio consequences, then obtain
  user approval for that specific adaptation before proceeding.
  - *Reference routes* use currently supported duration settings without
    silently rounding the source.
  - *Edit routes* preserve the selected source timeline; frame-count patterns
    do not guarantee exact output timing.
  - An approved trim is a separate, frame-exact derivative. Record its source
    span, command and hashes, preserving sound outside the approved change.
    With no approved trim, use the full source.

  Example only for an approved trim:
  ```bash
  ffmpeg -ss <approved-start> -i <source>.mp4 -t <approved-duration> -map 0:v:0 -map 0:a:0? \
    -c:v libx264 -crf 16 -preset slow -c:a pcm_s24le source/<stem>_trim.mov
  ```

- **Derivatives.** Bind the subject map to the original source hash. Record the source hash,
  derivative SHA-256 and command for each approved picture or audio change.

## Audio preservation

Native generated audio is sufficient unchanged. Do not require a muted source,
separate audio extraction, `generate_audio: false` or a post mux for these
workflows. Keep source sound and do not suppress native output merely to finish.
Follow the [audio-video alignment contract](audio-video-alignment.md).

Verify current audio input/output support for the selected exact model,
operation and transport before packaging parameters. Native generation does
not guarantee exact preservation of a supplied recording. If the user requires
that exact master and the selected route cannot preserve it, explain compatible
stream-copy alternatives or request approval of a necessary adaptation.
Unknown support stays unresolved; do not invent provider requirements.

Requested silence, replacement, re-voicing or mixing is a scoped audio decision.
Only those requests or specifically approved provider adaptations may require a
muted derivative, saved stem or audio-disabled generation. Record their source
spans, hashes and approval; never overwrite the original.

## Post audio

Use post audio only when explicitly requested or approved, and record its scope.
Unchanged native audio needs no post route or separate mix evidence.

| Route | Use when | Method |
| --- | --- | --- |
| **Exact source** | The user requires the exact recording | Retain it in place when supported; otherwise use an approved compatible stream-copy mux |
| **New** | The user requests a new post soundtrack | Generate or acquire the authorized track, then assemble within scope |
| **Mixed** | The user names retained and replaced layers | Separate and mix only the approved layers |
| **Re-voiced** | The user requests new words or a new voice | Use the approved provider edit or voice overlay; lip-sync work remains opt-in |

Measure picture and audio timing before muxing. Do not use padding or
`-shortest` to hide a mismatch. This optional exact-source transport recipe
copies compatible streams, preserving their independent tails:

```bash
ffmpeg -i <generated>.mp4 -i <source>.mp4 -map 0:v:0 -map 1:a:0 \
  -c copy <derivative>.mp4
```

- Keep the generated master. Any muxed file is a derivative with its own
  SHA-256 and a recorded recipe.
- Measure decoded frame timestamps, duration, playback speed and cut boundaries
  against the approved source span for both routes. Report mismatches; no
  frame-count recipe or blanket tolerance establishes a pass. Obtain user
  approval before any corrective trim, padding or retiming, and record the
  derivative and its audio consequences.
- Output frame rate may differ from the source. Audio aligns by time; check two
  or three sync points (hits, claps, plosives) by playback.
- When a person speaks on screen, the mouth follows the source mouth motion.
  Check plosives and open vowels. Report visible drift and offer a scoped
  repair or retake; do not automatically re-voice it.

## Provider rejections

Report the provider’s error, affected input and request ID when available. Stop the rejected submission and preserve the input. Do not alter media or switch providers to bypass the decision.

Only when the provider reports that the account lacks access to real-person inputs, ask the user to enable BytePlus Advanced Creation Rights (ACR) on ModelArk, or complete [Lumina KYC](https://docs.byteplus.com/en/docs/seedream/lumina-kyc-verification) if they used Lumina CLI. For other errors, address the reported cause.

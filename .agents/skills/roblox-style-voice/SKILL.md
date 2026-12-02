---
name: roblox-style-voice
description: Write Roblox-style narration and generate it with Seed TTS 3. Use for Roblox-style shorts, animations, storytimes, and “In this town” voiceovers, including script handoff, a voice test in this style, or speech using the bundled reference or an authorized voice.
---

# Roblox-Style Voice

Use [the bundled 39-second MP3](assets/voice-reference.mp3) as the delivery and voice reference for this style. The reference is speech-only Seed TTS 3 audio generated at a native speed of **1.05×**. Use that speed by default for this workflow. Honor an explicit speed override.

## Write the narration

Preserve exact wording when the user supplies a script. When writing from a premise, start with a clear hook, move quickly through actions the viewer can picture, and give the ending its own beat. “In this town…” works well when the premise hinges on a single unusual rule. Match the requested language, audience, and duration.

Keep the text ready to speak. Put titles, timestamps, and delivery settings outside the narration. The speed multiplier sets delivery pace. Actual duration depends on the text, voice, and pauses.

## Generate audio through MCP

For an audio request, check the connected MCP tool schema for Seed TTS 3 synthesis, native speed control, and an audio delivery method the client supports. Use model ID `dola-seed-tts-3.0` wherever the tool accepts a model. Run model discovery first when the server provides it.

Use the customer's authorized Seed TTS 3-compatible `voice_id` for the requested voice. The bundled MP3 can be enrolled once to get a compatible voice ID in the customer's account. Enrollment and synthesis are separate operations. Read [Seed TTS 3 setup](references/seed-tts-3.md) when the voice needs enrollment, when checking playback support, or when mapping the request to MCP fields.

Submit the narration once through the connected MCP server's supported workflow. Set native `voice_settings.speed` to `1.05`, or the user's specified value, and use MP3 by default. Save or attach the completed audio and report the measured duration when available. For a job-based server, track the existing job to completion. If the server rejects access or a required setting, use the script handoff. If submission or delivery is uncertain, report the status, retain its identifiers, and reconcile the existing request before any retry.

## Hand off the script

For a script-only request, return the narration and the native speed, honoring requests for bare text. If the user requests audio and the MCP connection, compatible voice ID, native speed setting, or export path is unavailable, return:

- The complete paste-ready narration text.
- **Model** Seed TTS 3.0 (`dola-seed-tts-3.0`).
- **Native speed** `1.05×` by default, or the explicit override.
- **Voice** The authorized voice ID, or the [bundled MP3](assets/voice-reference.mp3) and [enrollment instructions](references/seed-tts-3.md) when the user wants the reference voice.

State the missing prerequisite in one sentence. The user can paste the script and apply the speed in a Seed TTS 3 interface that exposes that control.

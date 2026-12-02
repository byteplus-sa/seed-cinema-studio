# Seed TTS 3 setup and delivery

## Enroll the bundled voice

1. Use the [bundled sample](../assets/voice-reference.mp3) when you have permission to enroll and use the voice. The recording is a 38.54-second English MP3. You can also use your own authorized reference.
2. Register the recording with [Seed TTS 3 Voice Registration](https://docs.byteplus.com/en/docs/byteplusvoice/seed-tts-3-0-voice-cloning-register) in your Seed Speech account. Follow the enrollment method supported by your account. For API registration, choose the recording language. US English uses `1`.
3. Check the preview and confirm that the voice is ready in [Voice Query](https://docs.byteplus.com/en/docs/byteplusvoice/seed-tts-3-0-voice-query). Reuse the returned speaker ID as `voice_id` for future synthesis calls from that account.

The standard BytePlus `seed_tts_generate` MCP tool takes a compatible voice ID. Run enrollment through the provider, or use a compatible enrollment tool when the customer requests it and the connected server exposes it. Use the customer's private client or server configuration for Seed Speech credentials.

## Synthesize with MCP

Use the connected tool's current schema. For a server that exposes BytePlus `seed_tts_generate` with an `input` wrapper, use:

~~~json
{
  "input": {
    "model": "dola-seed-tts-3.0",
    "voice_id": "<customer-authorized-voice-id>",
    "text": "<paste-ready narration>",
    "language_code": "en",
    "voice_settings": {
      "speed": 1.05,
      "similarity_boost": true
    },
    "output_format": {
      "format": "mp3",
      "sample_rate": 24000
    }
  }
}
~~~

Match the language code to the narration. Use `text_normalization: false` when the user requests literal readings of items such as numbers or dates and the tool supports this control. Use `similarity_boost` for an authorized cloned voice when the tool supports it. The [Seed TTS 3 API reference](https://docs.byteplus.com/en/docs/byteplusvoice/seed-tts-3-0-http-streaming) documents native speed control. Its supported range is `0.5–2.0`.

Before dispatch, confirm that the client can deliver the result as playable or savable audio. A hosted Seed MCP connection can return native audio inline. Other MCP implementations can provide an audio artifact or require starting and polling a job. Use the mechanism advertised by the connected server and client. Keep raw audio encodings and credentials out of logs and chat text.

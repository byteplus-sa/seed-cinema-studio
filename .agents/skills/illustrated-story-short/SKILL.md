---
name: illustrated-story-short
description: Orchestrate original narrated shorts in an editorial illustration style. Use for illustrated story shorts, including Zelva-inspired briefs, with Seedream art, Seed TTS 3 narration and Seedance motion.
---

# Illustrated Story Short

Use this format orchestrator when the brief asks for a narrated, editorial-illustration story or explicitly selects this workflow. It connects **what the narrator says** to **what the viewer discovers**. Use original characters, drawings, compositions and voice casting. A vertical frame, a voiceover or a request for a character sheet alone follows the existing general or specialist route. A brief to adapt a particular source film follows `template-factory`.

For planning, deliver the treatment, asset directions, voice direction and a shot-by-shot handoff in chat. Respect a narrower request such as voice only or revision of one reveal. Use supplied project or unit material when available. For an authorized production, hand the packet and scope to `film-production` **once**. That manager owns the existing scene and shot records, canon decisions, generation, recovery, review, Studio assembly and delivery. Keep planning free of provider calls and project setup. [Generation access](../../contracts/generation-access.md) · [Production policy](../../contracts/production-policy.md)

**For revisions**, go directly to the affected section. Reuse the selected
story, drawings, voice and timing unless their inputs change. A voice-only
request needs no art plan. A camera adjustment needs only the affected beat,
its adjoining continuity and any dependent edit cues. Preserve explicit
model choices and verify exact roles and controls before authorized use.

## Start with the story and the drawing

1. With `story-development`, preserve locked wording, language, ending and source status. Mark invented stories as fiction, fable or hypothetical as appropriate. For nonfiction, connect important claims to a specific source passage or timestamp and identify dramatized details. Flag an unsupported claim for a source or a wording decision before treating it as fact. If the line describes a change, show that change taking place and label the reconstruction. An object already in its final position may leave the claim invisible.
2. For each beat, quote the narration and name the discovery in visible terms. For example, “daylight shows through the hole in the ticket” tells the artist what the audience needs to see. Record the target runtime and aspect if supplied. Offer 9:16 as a starting point for a mobile brief with an open aspect. Let the story and recorded read determine the number and length of shots.
3. Set one reproducible drawing treatment with `seedream-prompt`. Start with a silhouette recognizable at phone size. Specify irregular ink contours, broad matte color shapes, a deliberate shadow shape, and sparse dashes or stipple for wear, cloth or skin. Give the foreground enough contrast to frame the action. Separate the middle distance by value and simplify linework and texture toward the background. Choose a palette, light direction and level of exaggeration for this story. Apply the treatment to two scales in the art prompts. Name one mark visible in close-up and the larger silhouette or value shape that carries the same identity in a wide view. Preserve an established treatment when revising.

For documented events or an identifiable historical cast, read [Historical reconstruction](references/historical-reconstruction.md) before writing the narration and staging. A record can establish that someone attended even when their appearance or seat is unknown.

## Build just the art the shots need

Default to Seedream 5.5 (`dola-seedream-5-5-261028`) for original art. Identify existing selected assets first. Mark each missing item as planned, give it a stable element ID and describe which shots depend on it. For production, obtain a selected reference before generating dependent shots. [Element identification](../../contracts/element-identification.md)

| Art | Specialist and direction |
| --- | --- |
| Recurring character | `seedream-character-sheet`. In neutral, even light, draw a full-body back view, full-body front view and face close-up. Match silhouette, facial proportions, garment construction, local colors and distinctive marks across views. Keep held props separate. Use `seedream-character-outfit` for a wardrobe state and `seedream-character-sheet-cleanup` when the downstream identity reference needs it. |
| Recurring or geography-critical location | `seedream-location-asset`. Describe an empty plate in the intended aspect, era, fixed landmarks, entrances, eyelines, light source and foreground, middle and far planes. Give a planned move an actual sightline. Derive other light or time states from the selected plate. Check the same door or window still leads to the same place. |
| Branded, recurring or story-critical prop | `seedream-prop-asset` for original prop art. Prefer an appropriate existing reference for a real product. Specify scale against a hand, construction, orientation, ownership and any visible change of state. Give incidental dressing in the shot prompt. |
| Opening or closing artwork | `seedream-prompt`. Use a selected, clean, full-frame production still if it already depicts the required state. Otherwise compose an independent still from selected elements. Record its source versions, aspect and endpoint role. Translate storyboard framing into words and leave boards, panel crops, grids and their derivatives out of all Seedance inputs. A cast sheet belongs in an eligible character reference role. Use a separately selected production still for an endpoint. |

For identity-sensitive artwork inside a scene, such as a recognizable portrait or statue, prepare and select a dedicated reference for the object from approved identity art or an eligible likeness source. For a framed portrait, use an approved likeness crop or illustration to prepare the actual wall artwork before composing the room. Record both versions, the object's scale and angle, and the surface it stays attached to during motion. Bind the artwork as a distinct element in a supported role when the shot uses separate element references. Check that its likeness stays recognizable through the shot.

## Carry the visual style across the sequence

For an insert, pickup, or extension, inspect the approved cut on both sides of each seam. Record the contour weight and shape, shadow values, palette, surface texture, and figure proportions that should carry through. Compare movement and camera rhythm at the intended playback speed. Account for changes in place, era and lighting within that treatment.

Reuse an eligible, approved clean production frame as a style reference when available. Record its source version and time, and specify which visible qualities to borrow. Use it as an endpoint only when its composition is the intended endpoint and the exact operation supports that role. For an identity-sensitive object in an endpoint shot, compose its selected artwork into the independent production still before animating. Translate the observed treatment into words when the frame has no supported role. Compare the replacement take against the actual adjacent shots at both seams before selecting it.

## Cast the narrator and time the read

Use `seed-tts-3` for **speech prompting** and Seed TTS 3.0 (`dola-seed-tts-3.0`) for authorized synthesis. Preserve a supplied performance or selected voice. Otherwise propose an authorized voice and language with a concrete read direction, such as telling one listener what the narrator has just noticed. Mark the stress or pause that earns a reveal. Keep exact spoken text, delivery instructions, pronunciation and caption display wording distinguishable.

- In planning, mark timing **provisional**. Name the word or pause that cues the picture. Show target windows only when useful. Leave measured times open until the selected recording is available.
- For authorized synthesis, request `enable_subtitle: true` when supported by the language and route. Bind the selected audio version and content hash to the word timings. In the Seed MCP response, read `alignments[].words[]` entries (`word`, `start_time`, `end_time` in seconds). Verify word order, monotonic in-range times, names and normalized numbers by listening to that recording. Distinguish a word's onset from its end.
- If timings are absent or inaccurate, align the **same saved audio** with an available authorized transcription or forced-alignment tool, or mark the cue manually in playback. Keep unresolved times provisional. When the voice take changes, invalidate its timing map, remeasure and recheck dependent edits and captions. Preserve the master and its tail. [Audio-video alignment](../../contracts/audio-video-alignment.md)

## Direct each reveal

For character-performance scenes, use `acting-direction` before coverage. Specify what the character notices, what the body does and what the viewer should read. Encode the relevant beats with `seedance-acting-console`. Use `seedance-prompt` for motion, `seedance-shot-design` for difficult staging or requested coverage, and `seedance-camera-presets` for a requested move. Use `series-continuity` when a state carries across shots. [Performance direction](../../contracts/performance-direction.md)

Give each beat a shot ID, narration cue, timing status, opening composition, actor action, camera path or hold, visible end state, asset IDs and reference roles. Mark cuts separately from within-shot moves. A pull-back can uncover the extent of a room, a lateral track can clear a doorway, a push can isolate a clue, and a locked camera can let a small hand movement carry the reveal. Specify the starting scale, fixed landmark or occluder, direction, destination and where to hold. When stillness carries the beat, hold the illustration and animate only the tell, such as a stopped hand or a glance. Trace the camera’s path through the actual space, including the side of a threshold it starts and finishes on. Preserve screen direction and track what stays visible during and after an occlusion.

Default to regular Seedance 2.5 (`dreamina-seedance-2-5-260628`). Choose the input mode per shot. Use a selected first frame, or first/last pair, when a precise endpoint matters. For several character, location or prop references, use supported omni-reference roles and describe the opening and ending in words. Keep these modes distinct. If both identity and an exact endpoint matter, compose the elements into an independent Seedream endpoint first. For either mode, write what the viewer sees first, the specific action connecting the states, and what the viewer sees last. Where a supplied painting or board is unavailable to inspect, give conditional staging in words and identify the detail to confirm. Verify the exact operation, roles and controls before submission. For authorized regular 2.5 work, the production manager registers the request and uses native Draft with `resolution: "480p"` and `draft: true`, then inspects and selects before promotion. [Reference and keyframe policy](../seedance-prompt/references/keyframes-storyboards-blockouts.md) · [Draft and promotion](../../contracts/draft-promotion.md)

## Finish in the edit

For an exact word reveal, give the editor a concealed state, a revealed state and enough hold on each side. Align the first **readable** frame to the chosen word in the selected narration. If the generated move discloses the clue early, use the approved coverage for a cut on the cue or flag the missing coverage. A timing instruction in a model prompt is a target until checked in playback.

Use HyperFrames Studio for the cut, `editorial-review` for the picture and `sound-post` for listening. Inspect the opening, hardest reveal or occlusion, and closing state. At phone size, check identity, spatial and prop continuity, legibility and any requested captions. When the brief wants the reference caption treatment, use short bold yellow phrases with a dark outline, positioned within the safe area and clear of the clue. For speech captions, give the exact approved display words for the cue. Keep the reveal word out of any earlier caption, and check placement with the platform controls visible. Add captions in post and use `subtitle-sidecars` for requested SRT/VTT. Preserve approved speech and native audio according to the requested mix. Record the cut time and what was actually seen and heard. Report proposed checks as pending until a take or cut exists.

Use the [worked shot handoff](references/shot-handoff.md) for a filled example and a copyable beat row. In a full handoff, label the Seedream art prompts, Seed TTS 3 read, Seedance shot prompts and Studio edit cues so the next specialist knows what to use. Return the next unresolved decision only if it affects the requested scope.

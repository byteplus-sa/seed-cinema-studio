# Shot Staging

Focused reference for `seedance-prompt`. Read [the entrypoint](../SKILL.md) for
mode selection and caller responsibilities.

- [Shots or stages](#shots-or-stages)
- [Building a spot from sequences](#building-a-spot-from-sequences)
- [Per-shot template](#per-shot-template)
- [Carrying a shot plan](#carrying-a-shot-plan)
- [Dialogue inside shots](#dialogue-inside-shots)
- [Examples](#examples)
- [Checks](#checks)

## Shots or stages

Use shot lines for requested cuts and [stages](scene-action.md#scene-staging) when they clarify a continuous take. An ordinary shot can be a sentence naming its subject, ordered actions or sustained state, and what should be visible or audible. Carry supplied camera paths, source locks or lighting decisions wherever they apply.

## Building a spot from sequences

Coverage follows the approved idea and audience attention, not a duration
recipe. A held setup or repeated framing is not evidence of flatness.

- Choose natural clip boundaries from performance, editorial intent and verified
  model limits. Short sequences are optional; no five-second or shot-count quota.
- Add lens, light, movement or depth when they resolve a specific need.
- A standout image is optional, not a required substitute for an effective scene.
  Additional generated clips require creative authorization.
- Density estimates are provisional; preserve requested rhythm within verified
  request limits. Exact cuts or demonstrated merging may need assembly using
  suitable footage, not automatic additional generation.

Presets refine timing and holds; they do not create energy on their own.

## Per-shot template

For a cutting plan, introduce the subjects, selected references and shared scene once. At each cut, describe the next event and carry the approved facts that make it legible. Preserve source direction, prop ownership, wardrobe and agreed timings when relevant. Scope a brief-derived look transition to its specified shots or interval. Preserve a locked palette throughout its approved scope.

A camera move can give its start and endpoint. If a light cue matters, give its source and trigger. Consecutive time ranges can express a requested rhythm; they remain provisional until checked in playback. Keep generation parameters in the request.

## Carrying a shot plan

### Visual Style composition

When several selected presets contribute to one look, a readable convention is
lighting, then lens character, color grade and sensor/film look in one sentence.
This is not a mandatory order or permission to fill missing slots with defaults.
For example: "The visuals feature warm window light from frame-right, shallow
depth of field with compressed bokeh, and the brief's cool muted grade."
In a cutting clip, keep shared treatment in the opening and local light facts
on the relevant shot; scope look changes to their approved intervals.

For a selected handcrafted or animated medium, name its material behavior in
the style and preservation constraints. An appearance reference supplements
only its selected role. A music-led treatment retains its supplied section map
and rhythm; using a song as conditioning requires explicit selection and verified
audio-role support.

### Plan handoff

When a shot plan exists for the scene, copy each shot's size, angle, move and
light facts into its shot line without softening them. If the prompt cannot hold
a planned fact, report the conflict to the plan owner instead of dropping it. A
confirmed project axis appears in the shot lines or carries a scene override.
Storyboard grids and blockout images are planning aids; the plan's facts go in
the prompt text.

If no shot plan is supplied, write directly from the brief. Add a coverage plan when requested or when the intended event would otherwise be hard to see.

## Dialogue inside shots

Place a spoken line inside the shot that frames the speaker, and budget it
(`dialogue.speech_budget`) from delivery and required response:

- Derive onset from the performed cue and action, not a compulsory delay.
  Busy action is valid when speech and the required response remain readable.
- About 2.2 words per second is an English planning estimate, not a universal
  gate. Budget measured delivery or a native-language-informed read, including
  pauses, onset and tail; without delivery evidence, timing is provisional.
- Derive the tail from the intended ending and required response, without a
  fixed margin or final-state-change quota. A readable abrupt ending is valid.
- Opening hook words are short and transcribe cleanly; a mumbled first word
  costs the hook.
- Trimming the clip head in assembly does not lengthen the tail. Resolve
  demonstrated timing conflicts while preserving requested language and locked
  words; propose retiming or splitting before an authorized wording revision.
  Additional generated clips require authorization.

Choose framing and movement for readable words, speaking assignments and
performance at the intended speed. Speech does not impose a kinetic cap;
actor energy, camera energy and edit rhythm remain separate. For non-English or multilingual lines, compose with the dialogue partner skill
(`seedance-prompt-25-dialogue`, or an explicitly selected market pack) for
the delivery direction.

## Examples

### Four-shot kitchen beat

```text
@Image 1 defines the mother, @Image 2 the visiting aunt and @Image 3 her
seven-year-old son; each appears once. @Image 4 defines the kitchen: window and
stove at screen-left when facing the front door, table at center-right, front
door at screen-right. The room has two light sources: low late-afternoon sun
through the window, and daylight from outside once the door opens.
The visuals feature a natural warm grade with soft contrast.

Shot 1 (0-3 s): wide shot, high angle; slow crane down from ceiling height to
table height, left to right. The mother crosses the kitchen to the front door.
Light: the window sun from camera-left, long soft shadows across the table.
Shot 2 (3-5.5 s): medium close-up, eye level; slow push-in on the door handle,
ending on the mother's right hand, frame-left, as she opens the door inward. Light: the same window
sun from camera-left, her face half in shade.
Shot 3 (5.5-9 s): close-up, low angle; static hold on the son leaning out from
behind the aunt's near leg to tap the door frame once with his fingertips.
Light: contre-jour from the open door behind him, a warm halo on his hair, his
face kept readable by window fill.
Shot 4 (9-12 s): medium shot, eye level; slow drift right as the mother glances
once at the four-place table, turns back and smiles, the aunt answering with an
easy smile. Light: the window sun from camera-left with a warm rim from the open
door.

Audio includes a door latch, one light tap on wood and quiet kitchen ambience.
```

### One continuous take

```text
One-take shot with no cuts. The camera starts at a medium wide on the courier
at the street door while the doorman waves her in, tracks beside her through the
lobby at walking pace, and ends on a close-up of her hand pressing the lift
button. Light: street daylight at the door, cooler lobby fill at the end.
```

## Checks

Make sure the viewer can follow the event, the supplied cuts and locks survive, and any dialogue fits. Check a selected camera path for incompatible directions.

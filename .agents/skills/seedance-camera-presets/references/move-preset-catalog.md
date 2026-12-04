# Move presets

Focused reference for `seedance-camera-presets`. Read the entrypoint
([`../SKILL.md`](../SKILL.md)) for routing, brief-led choice, the Camera-block
output grammar, and guardrails; this catalog supplies the named move and
technique templates.

## Basic moves

Adapt the phrase to the intended pace. Each basic move maps to the official
Seedance vocabulary (`push in`, `pull out`, `pan`, `lateral move`, `follow
shot`, `orbit`, `dolly out`, `tilt up`, `handheld shake`). Where a frame has
several subjects, still state **which subject** the camera follows, **where**
the movement begins, and **where** it ends.

Choose speed from the action, audience effect and readable reveal, not the
move name or genre. Preserve explicit slow, quiet, static and source-motion
locks. With delegated camera direction, propose a custom path without requiring
the user to name its technical components. These are authoring choices, not
new provider parameters or guarantees of execution.

| Preset | Canonical phrase template |
|---|---|
| Pan left | `Pan to the left across <subject or scene> at <speed>.` |
| Pan right | `Pan to the right across <subject or scene> at <speed>.` |
| Tilt up | `Tilt up from <subject or ground element> to <subject, ceiling, or skyline>.` |
| Tilt down | `Tilt down from <subject or high element> to <subject, floor, or ground>.` |
| Dolly in | `Dolly in toward <subject> at <speed>, ending at <shot size>.` |
| Dolly out | `Dolly out from <subject> at <speed>, pulling back to <shot size>.` |
| Optical zoom in | `Purely optical zoom in on <subject> from <starting shot size> to <ending shot size>; the camera stays in the same position on a locked-off tripod as the subject grows larger in frame.` |
| Optical zoom out | `Purely optical zoom out from <subject> from <starting shot size> to <ending shot size>; the camera stays in the same position on a locked-off tripod as more of the scene enters the frame.` |
| Dolly left / right | `Dolly laterally to the left/right, keeping <subject>'s <feature> framed.` |
| Truck left / right | `Truck laterally to the left/right at the same speed as <subject>, keeping <subject> sharp while <background> streaks past.` |
| Track / follow shot | `Tracking shot: move horizontally at the same speed as <subject>, keeping <subject> sharp while <background> forms motion blur.` |
| Orbit | `Orbit around <subject> <clockwise/counterclockwise> over <N> degrees, at <height or level>.` |
| Dive | `Dive toward <subject or ground feature> from <starting height>, plunging fast and pulling up before <impact point>.` |
| Crane up | `Crane up from a <low angle> on <subject> to a <high angle or overhead> view of <scene>.` |
| Crane down | `Crane down from a <high angle or overhead> view of <scene> to <subject level>.` |
| Jib up | `Jib arc up over <subject>, <left-to-right or right-to-left>.` |
| Jib down | `Jib arc down over <subject>, <left-to-right or right-to-left>.` |
| Static / locked-off | `Locked-off static camera on a tripod, no camera movement — only <subject> moves within the frame.` |

## Technique presets

These are the named cinematic techniques. Each row states the official
"What to Specify" contract from the `seedance-prompt` popular-techniques
table, then gives a canonical phrase template that satisfies it.

| Preset | What to specify | Canonical phrase template |
|---|---|---|
| Dolly zoom | Subject size to preserve; whether background moves closer or farther | `Dolly zoom on <subject>: keep <subject>'s size constant while the background <moves closer / compresses behind them> (or <pulls farther away / expands>).` |
| Crash zoom / rapid zoom | Target subject; sudden speed; optional timestamp | `At <N>s, crash-zoom rapidly in on <subject>, the frame snapping inward in one aggressive push.` |
| Continuous whip pan | Trigger, direction, landing, hold | `On the chime, whip right from the clock to the bell, settle on the bell and hold in the same take.` |
| Whip-pan transition | Trigger time, direction, occluding element, continuation | `Whip-pan transition: at <N>s, move the camera rapidly to the <left/right>. Cut when the foreground <occluding element> fully covers the frame, then continue moving <direction> at a similar speed in the next scene.` |
| Aerial reveal | Viewing height, movement direction, area to reveal | `High aerial view at <height> above <scene>; the camera <moves direction> and gradually reveals <area>.` |
| FPV path | First-person flight/traversal path, speed, turns | `First-person view flying <path>, at <speed>, banking <left/right> through <turns or waypoints>.` |
| Bullet time | Camera orbit direction around the frozen subject | `Bullet time: the camera orbits <clockwise/counterclockwise> around <subject> while the action is frozen. Timing (freeze duration, end state) belongs to seedance-pacing-presets.` |
| Handheld | Subject being followed; amount of shake | `Handheld camera following <subject>, with <slight/moderate/heavy> shake.` |
| One-take | Subjects, spaces, and events the camera passes through in order | `One-take shot: the camera passes through <subject or space A> as <event A>, then <subject or space B> as <event B>, then <subject or space C> as <event C>, with no cuts.` |

Rack focus is a focus change, not a camera move: the lens preset skill owns its
wording and its scoped evidence. Preserve requested focus intent; a demonstrated
failure may justify an authorized post repair, not a family-wide restriction.

For a technique not in the table, follow the uncommon-cinematography-terms
recipe from `seedance-prompt`:

> **Cinematography Term + Target Subject + Visual Change + Foreground/Background Relationship + Direction or Speed**

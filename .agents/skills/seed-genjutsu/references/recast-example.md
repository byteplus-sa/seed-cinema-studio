## Worked example: two dancers, new cast, new location

Hypothetical **explicit scene_image off** direct-reference example; no result
evidence is attached. The default-on version adds a source-frame-led still
stage with these five refs at Image2..6, then a selected scene at downstream
Image6 while keeping the original video and supplied refs at Image1..5.

Source: 8.0 s, 9:16, 30 fps, one continuous shot with a slow push-in and a
half orbit to the right at about 0:05. Two dancers on a concrete parking-garage
rooftop at dusk. Screen-left: red windbreaker, white sneakers, starts an arm
wave. Screen-right: black hoodie, grey cap, mirrors the wave, then both spin at
about 0:04. No other people. Source audio: a pop track, no dialogue, retained
in the source; `@Video 1` is the original master. Verify audio preservation support.

Targets (all approved, hashed):

| Binding | Element | View |
| --- | --- | --- |
| `@Video 1` | original source master | motion and retained sound |
| `@Image 1` | selected portrait of Mara | front |
| `@Image 2` | selected portrait of Mara | left profile |
| `@Image 3` | selected portrait of Theo | front |
| `@Image 4` | selected portrait of Theo | right profile |
| `@Image 5` | `loc-night-market` | wide establishing view |

Dispositions: screen-left dancer → Mara; screen-right dancer → Theo; rooftop
cars and railings → replaced by the market location. Count: two subjects, five
images; within the recommended range.

```text
[Recast Goal]
Rebuild @Video 1 with a new cast and world. Keep its motion; replace its
appearance.

[Motion Authority]
@Video 1 defines only body motion, pose sequence, screen positions, the slow
push-in, the half orbit to the right, and timing. Use none of its people,
faces, clothing, rooftop, cars, colors, or sky.

[Subject Mapping]
The dancer on the left in the red windbreaker who starts the arm wave becomes
Mara: @Image 1 (front) and @Image 2 (left profile) define Mara's face, braided
hair, build, and cropped olive jacket with wide cargo trousers.
The dancer on the right in the black hoodie and grey cap who mirrors the wave
becomes Theo: @Image 3 (front) and @Image 4 (right profile) define Theo's face,
short curls, build, and cream knit vest over a white shirt.
@Image 5 defines the location: a narrow night market street, wet stone paving,
food stalls on both sides with warm string lights, steam drifting from a
noodle stall, key light from warm lamps screen-left. Use none of the people in
@Image 5.

[Guards]
Mara and Theo each wear only the outfit in their own references; no cap, hood,
or windbreaker appears. Exactly two people appear in every frame; the stalls
are unattended. The output contains only one Mara and only one Theo
throughout. Mara stays screen-left and Theo screen-right until the spin,
and each keeps their own face and outfit through the spin and the orbit. Stall
signs show abstract shapes and color only.

[Style]
The visuals feature warm practical light from the string lights with cool
blue fill from the sky, and reflections on the wet paving.

[Audio]
Preserve the source soundtrack and its timing; change only the requested picture.
```

Parameters for the first ladder rung: default R2V route,
`omni_reference_task_type: auto`, `resolution: 480p`, `ratio: 9:16`,
`duration` set to the full measured source using supported controls,
`draft: true`, `watermark: false` where supported, and verified audio settings
that preserve intent. A partial probe requires explicit approval of its span
and does not authorize shortening audio for delivery. Inspect native sound
unchanged; add market ambience only when explicitly requested.

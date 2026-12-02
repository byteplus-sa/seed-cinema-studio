## Worked example: terrace clip to claymation

Hypothetical **explicit scene_image off** direct-video example, not prior-run
evidence or the default generated-scene recipe. Assume the
current edit route supports the selected 480p draft rung and the user has
requested and approved one same-place environment image. The full original source
is bound as the video reference without frame-count preprocessing.

Source: a 5 s, 16:9 locked-off clip. A woman with shoulder-length dark hair, a
navy jacket over a cream top and a small gold hoop earring sits at a small round
café table with a Paris street, a green plant and a wooden bench behind her.
She holds a red can in her right hand beside a white espresso cup, lifts it to
her lips at about 0:01, drinks until about 0:03, and sets it down by about
0:04.5. Audio intent: preserve the source sound.

Optional environment-image brief (2048x1152, empty set, same place). Generation
belongs to the caller and requires authorization; inspect and hash the approved
result before binding. Reject any geometry or layout conflict:

```text
Task:
Text-to-Image (T2I)

Subject:
Empty plasticine claymation miniature set of a Parisian café terrace seen from a fixed medium-distance camera: a small round café table with a thin brass rim in the lower-left foreground with one white espresso cup on it, a long curved wooden café bench behind the table, a potted green shrub pressed from clay leaves at the right edge, and a street of cream-coloured stone buildings with balconies, windows and shop fronts receding behind. Shop signs are coloured clay shapes. The set holds no people and no cans.

Style:
Handmade plasticine claymation: every surface, including the street, buildings, sky, shrub, bench and table, is modelled clay with visible thumbprints, fingerprint ridges and tool marks, a matte clay sheen and slightly uneven hand-shaped edges.

Lighting:
Soft warm daylight key from frame left with gentle shadows, like a small tabletop set.

Composition:
Wide 16:9 frame matching a locked-off medium shot: table in the lower left, shrub at the right edge, street receding behind, pale clay sky above.

Constraints:
Quality: crisp sculpted clay detail
Negative: no people, no photograph, no live-action look, no readable text, no logos, no watermarks
```

Edit prompt, with the image bound as `@Image 1`:

```text
[Edit Goal]
Edit @Video 1. Redraw the entire café terrace, the woman and her props as plasticine claymation, using @Image 1 only for same-place surface treatment. Keep every subject, action, prop, set layout, camera and timing from @Video 1.

[Source Video Role]
@Video 1 is the sole editing master. It defines the woman with shoulder-length dark hair in a navy jacket over a cream top, the red aluminium can in her right hand, the white espresso cup, the small round café table, the static camera, her poses and actions, and event order.

[Environment Reference Role]
@Image 1 supplies only the clay surface treatment, palette and texture for the source's street, buildings, sky, bench, shrub and table. Source geometry, layout and camera parallax remain authoritative. Use no people or extra props from the image. The only objects on the table are the white espresso cup and the red can from @Video 1, one of each, never a second or duplicated copy.

[Edit Scope]
Redraw the source street, buildings, sky, wooden bench, shrub and table as modelled clay with visible thumbprints and tool marks, keeping their source geometry and positions. The woman, her navy jacket and cream top, her small gold hoop earring, the red can and the white espresso cup are also modelled in plasticine. One person appears in the foreground; any source passers-by stay as tiny blurred clay figures, with no added people. No lettering appears anywhere, including on the can.

[Timeline Inheritance]
Every pose, gesture and contact keeps the timing and screen position of @Video 1: the can held at the start, lifted to her lips at about 0:01, drunk from until about 0:03, and set on the table by about 0:04.5. A slightly stepped stop-motion cadence still hits each of those poses on the beat.

[Content to Preserve]
Keep her identity cues, the can, the cup, the table position, the static camera and the whole performance from @Video 1.

[Style]
Plasticine claymation throughout: visible thumbprints, fingerprint ridges and tool marks, a matte clay sheen, soft warm key light on a small tabletop set, and slightly stepped stop-motion cadence.

[Audio]
Preserve the source soundtrack and its timing; change only the requested picture.
```

Parameters: `omni_reference_task_type: edit`, verified audio-preserving controls,
`resolution: 480p`, `watermark: false`, with native Draft and promotion parameters
verified under Cinema's policy. Omit `ratio` and `duration` only when the current
edit schema locks them to the source. Unsupported capabilities remain open for
an approved alternative. A short probe is optional, justified by a current
difficulty and approved source span, never required by this example.

Expected QA, not an observed result: all surfaces take the clay medium while
the source place, geometry, people, props, motion and timing remain intact.
Measure decoded timestamps, duration, playback speed and cuts; frame counts do
not guarantee a timing pass. Report mismatches before any approved correction.
Inspect actual native sound and sync without an automatic post pass. For a words-only version,
omit the Environment Reference Role and image mentions, retaining the same
full-frame clay scope.

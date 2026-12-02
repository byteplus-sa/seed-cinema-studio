# Restyle Grammar

Focused reference for `seed-genjutsu` (restyle mode). Read [the mode guide](restyle.md) and [the entrypoint](../SKILL.md) for
routing, rules and caller responsibilities.

- [Authority split](#authority-split)
- [Scene image policy](#scene-image-policy)
- [Route A: full-frame edit](#route-a-full-frame-edit)
- [Route B: reference](#route-b-reference)
- [Different-place requests](#different-place-requests)
- [Style reference images](#style-reference-images)
- [Identity anchors](#identity-anchors)
- [Worked example: terrace clip to claymation](#worked-example-terrace-clip-to-claymation)

## Authority split

| Input | Owns | Supplies none of |
| --- | --- | --- |
| `@Video 1` original master | Subjects and their count, their screen positions, actions, poses, props, the furniture they use, camera path, cuts, timing, sound, and which place the scene is in | Rendering medium, surface texture, grade |
| Optional environment `@Image N` | Same-place surface treatment, palette and texture in the target medium | People, source geometry or layout, camera parallax, timing, props the shot lacks |
| Style `@Image N` | Medium, palette, line quality, texture, light quality | Subjects, layout, characters, text |
| Identity anchor `@Image N` | One character's design in the target medium | Pose, background, lighting of the sheet |
| Selected generated scene `@ImageN+1` (Image1 with no supplied refs) | Full-scene appearance under source identity/place and approved style locks | Motion, timing, camera, replacement identity, first-frame control |
| Text | The style block, content inventory, guards | Motion already in `@Video 1` |

Describe content only as an inventory that pins who and what must survive.
Retelling every move conflicts with the video.

**The place stays the same.** The background is restyled, never replaced with a
different location. Words alone may specify its medium. Select an environment
donor only when supplied or selected for the current brief. Missing uploads
are not opt-out from the default generated full-scene still and do not
authorize generation. Reject a donor that conflicts with source geometry or
layout. Omit absent supplied roles, not the on scene slot.

Preserve the original source and full timeline on either route. Verify current
duration constraints before preparing media or setting parameters; do not
automatically trim to 8n+1, round to whole seconds, pad or retime. Any adaptation
requires current capability evidence and specific user approval. Record its
source span, derivative hashes and audio consequences. Neither route guarantees
exact duration or exact recording preservation. Verify audio support; native
sound needs no mute, extraction or mux. Exact-master transport remains scoped.

## Scene image policy

Follow [visual reference](visual-reference.md) for default policy, frame lineage,
both-stage capability gates and matching-still reuse. Stage one binds the actual
full source frame as Image1 and optional supplied refs as Image2 onward.
Stage two binds supplied refs as Image1..N, generated scene as ImageN+1.
The raw frame is not automatically included downstream.

### Scene image on (default)

Return the still prompt from that guide plus Route A or B below, adding this
block for the pending or selected scene (use Image1 with no supplied refs):

```text
[Scene Appearance Role]
@ImageN+1 is the selected generated full-scene restyle of the actual source
frame. Use only its approved medium and surface appearance.
@Video1 owns the source identities, layout, place, motion, timing, camera and
cuts; supplied refs retain only their declared style/identity/scene roles.
Do not import style-reference people or composition.
The generated scene is never first_frame, an editing master, mask or motion
authority; its frozen pose cannot freeze the original performance.
```

Mark `@ImageN+1: PENDING selected scene still` in the handoff until the caller
inspects/selects it; a pending slot is not an executable input.

### Scene image off (explicit)

Explicit off, words-only or no-image-generation wins. Return only the direct
Route A or B video prompt, omitting the Scene Appearance Role and still stage.
Keep actual supplied refs, if any, numbered by declared order. The whole
source frame still takes the medium, including every background surface.

## Route A: full-frame edit

```text
[Edit Goal]
Edit @Video 1. Redraw the entire <the source's place>, including <background
surfaces>, <people> and <props>, as <style name>. Keep every subject, action,
prop, set layout, camera path, cut and timing from @Video 1.

[Source Video Role]
@Video 1 is the sole editing master. It defines <subject inventory>, <key
props>, <the furniture the subject uses>, the source camera path, <their> poses and
actions, and event order.

[Edit Scope]
Redraw <each background element> in <medium>, keeping the source geometry,
layout and camera parallax. <Subject>, <wardrobe
and accessories> and <props> are also rendered in <medium>. Exactly <N> people
appear in the foreground; <background extras>. <Source text surface> shows
<abstract shapes>; no lettering appears anywhere.

[Timeline Inheritance]
Every pose, gesture and contact keeps the timing and screen position of
@Video 1: <beats with times>. <Cadence note for stepped styles.>

[Content to Preserve]
Keep <identity cues>, <props>, <furniture position>, the source camera path and the
whole performance from @Video 1.

[Style]
<catalog fragment or custom recipe>

[Audio]
Preserve the source soundtrack and its timing; change only the requested picture.
```

Optional blocks, added before `[Edit Scope]`:

```text
[Environment Reference Role]    (only with a selected environment image)
@Image <N> supplies only <same-place surfaces, palette and texture> in <medium>.
Keep source geometry, layout, camera parallax and timing authoritative. Use
none of the image's people or extra props. The only objects on <surface> are
<the source's objects>, one of each.

[Style Reference Role]          (only with style images)
@Image <N> defines only the visual style: <medium, palette, line, texture,
light quality>. Use none of its subjects, layout or characters.

[Identity Anchors]              (only with anchors)
@Image <N> defines <Name>'s design in <style>: <hair shape, wardrobe colours>.
<Name> is <observable descriptor in @Video 1>.
```

## Route B: reference

Select this route from the current brief or an observed failure, after checking
the currently accepted task type, reference budget and parameters. Preserve
source ratio and timeline; do not promise exact duration or silently round a
non-integer source. If current constraints cannot accept it unchanged, explain
alternatives and leave the adaptation open until approved.

```text
Create a new video using @Video 1 as the strict visual and temporal reference.
Follow the output dimensions and duration selected in the generation settings.

[Timeline fidelity: highest priority]
Each output moment corresponds to the same moment in @Video 1 at the same
playback speed, from the first frame to the last. Keep the source camera path, the
screen positions, and every pose, gesture and contact in the same order and at
the same time as in @Video 1.

[Reference content]
@Video 1 defines the subjects, identity cues, wardrobe, props, place, layout,
motion, timing, screen positions, cuts and camera. Redraw their surfaces in
the target medium without importing different people, clothing or locations.
- 0:00 to 0:NN: <what happens>
- 0:NN to 0:NN: <what happens>

[World]
Redraw <the source's place and each background surface> in <medium>, preserving
source geometry, layout and camera parallax. The only objects on <surface> are <the source's
objects>, one of each, never a second or duplicated copy.

[Characters and props]
<The subject> is a <medium> figure with <hair>, <accessories>, <wardrobe>, and a
hand-modelled face. <Props> are <medium>. Exactly <N> people appear in the
foreground; <background extras>. No lettering appears anywhere.

[Style]
<catalog fragment or custom recipe>

[Audio]
Preserve the source soundtrack and its timing; change only the requested picture.
```

Add optional supplied-reference and anchor blocks only for selected bindings.
When scene image is on, also add the Scene Appearance Role above. Explicit
words-only/off and source-authority rules apply on both routes.

## Different-place requests

A different place changes content, not just its rendering. Use
[Motion recast mode](motion-recast.md) for a new world around the same
performance, or [Object swap mode](object-swap.md) for a location-only swap
behind kept subjects. Confirm the requested scope instead of adding a
location-change block to a same-place restyle.

## Style reference images

- One to three images, user-owned or approved generated frames, each with
  SHA-256. One image per frame; no collage or mood board.
- Prefer frames whose content differs from the source, so the model reads them
  as style rather than layout.
- For a style image containing people, transfer the requested visual qualities. Bind a separate identity reference only when the brief calls for its subject.
- Never use frames from copyrighted productions or name a studio, artist or
  franchise.
- When the style images and the catalog fragment disagree, the images win;
  shorten the fragment to the medium only.

## Identity anchors

Restyle keeps identity as shapes and colours. For a recurring character that
must look the same across takes:

1. Prefer supplied or selected medium-matched views.
   The caller owns any new reference generation and its explicit authorization,
   review and persistence;
   a missing anchor does not authorize creating one.
2. Select the approved views for the reference roles accepted by the chosen route, per the
   [video-to-video inputs contract](../../../contracts/video-to-video-inputs.md).
3. Bind it after the style images and map it to the source subject by
   observable descriptor.

A single-take restyle without recurring characters needs no anchors.

## Worked example: terrace clip to claymation

Optional: read the [full worked example](restyle-example.md) only when a
concrete restyle illustration is useful.

# Multi-Subject Mapping

Focused reference for `seed-genjutsu` (motion-recast mode). Read [the mode guide](motion-recast.md) and [the entrypoint](../SKILL.md)
for mode selection, gates and caller responsibilities.

- [Source analysis](#source-analysis)
- [Descriptor rules](#descriptor-rules)
- [Dispositions](#dispositions)
- [Crowds and background extras](#crowds-and-background-extras)
- [Reference budget](#reference-budget)
- [More than eight subjects](#more-than-eight-subjects)
- [Multi-cut consistency](#multi-cut-consistency)

## Source analysis

### With a subject map

When a `subject_map.json` exists beside the source:

1. Use the map only when its top-level `status` is `ready`. A `draft` or
   `blocked` map, or any `ambiguities` entry with `resolution: null`, stops prompt writing until
   each open item is resolved with the user or by re-inspection.
2. Check that its `source.sha256` matches the clip you will bind as `@Video 1`.
   A trimmed probe clip needs its own map or a recorded time offset.
3. Use its `cuts`, subject descriptors, object counts, occlusions,
   `contact_windows` and speech windows as the source of truth. Do not retype
   them from memory; copy the descriptors and keep the IDs in review metadata.
4. Record any `text_logos` entries as items to replace with text-free design.
5. Record each decision in the package's disposition table. When the caller
   keeps decisions in the map's optional `dispositions` object, use its
   vocabulary: **Map** is `replace` with a `with` element tag, **Remove** is
   `remove`, and **Background extra** or **Generic object** is `keep` (restyled
   for the new world in text, with no locked identity). The mapping step never
   writes that object; a consumer adds it.

### Without a subject map

Inspect the source yourself before writing a mapping:

1. Probe duration, fps, resolution, aspect ratio and audio streams.
2. Ask a video-understanding pass for the cuts with timestamps; every person
   and swappable object per cut, with screen position, clothing and action;
   occlusion and hand-contact windows; who speaks when; any on-screen text or
   logos.
3. Extract at least one keyframe per cut and look at the frames. Confirm every
   descriptor against the pixels and count people in each cut.
4. Flag any two subjects that one descriptor could match. Resolve them before
   prompting.

Never name real people from the footage, and never infer identity, age,
ethnicity or gender from appearance. Describe only what is visible.

## Descriptor rules

A descriptor picks exactly one source subject for the whole clip. Build it from
three observable parts:

| Part | Good | Weak |
| --- | --- | --- |
| Screen position | screen-left, foreground center, far right by the door | "the main one" |
| Clothing | red windbreaker, grey cap | "casual clothes" |
| Action | starts the arm wave, carries the tray, jumps the rail | "dancing" when both dance |

- Use the position where the subject first appears, and add the action that
  separates them from similar subjects.
- When two subjects wear similar clothing, lean on position and action.
- When subjects swap sides, name the start position and the crossing:
  `the skater who starts screen-right and crosses to the left at about 0:03`.
- Keep the descriptor identical in every block and every cut.
- Objects get descriptors too: `the white ceramic mug in the right-hand
  performer's hand`, with a count per cut.

## Dispositions

Every visible source subject and every swappable object gets exactly one.

| Disposition | Use when | Mapping line |
| --- | --- | --- |
| **Map** | The subject becomes a named new character or product | `<descriptor> becomes <Name>: @Image N ...` |
| **Remove** | The subject should not exist in the new world | `<descriptor> is removed; that space shows <location detail>.` |
| **Background extra** | The subject stays as an unnamed person, restyled for the new world, with no locked identity | `<descriptor> remains as a background extra in <wardrobe for the new world>.` |
| **Generic object** | An incidental object restyled in text, under the prop threshold | `<descriptor> becomes a plain <object> matching the location.` |

For no-ref frame-led preparation, Map may instead name an **explicit approved
text target** with sufficient identity/design, build and wardrobe. Required
canon still needs current approved refs; do not invent targets or use donor
identity as a fallback. Each subject retains a separate mapping even when
the generated scene contains several targets. Apply
[visual reference](visual-reference.md), not the character identity-first recipe.

Notes:

- Removing a subject whose motion drives contact (a partner lift, a handoff)
  leaves the other subject's motion unexplained. Prefer mapping or background
  extra. A timing adaptation requires current requirement evidence and specific
  user approval; never trim the clip as an automatic repair.
- A background extra has no reference image and no identity continuity across
  shots. If the same extra recurs or matters to the story, map them instead.
- Branded, recurring or story-critical objects need a locked reference; generic
  one-off objects can be described in text, following the prop threshold in
  the [element-identification contract](../../../contracts/element-identification.md).
- Real brand products and logos in the new world come from authorized
  downloads, not invented look-alikes.

## Crowds and background extras

A crowd may take one group disposition when no member is individually
featured:

```text
The spectators behind the barrier remain as background extras: about twenty
people in rain jackets and knit hats, standing and clapping.
```

Rules:

- Map every featured subject individually first; the group line covers only
  the remainder.
- State an approximate count and a region, so the crowd neither grows nor
  empties.
- Anyone who enters the foreground, speaks, touches a mapped subject or holds a
  mapped product is not "crowd". Give them their own disposition.
- Crowded sources are where extra people appear most. Pair the group line with
  the people-count guard in the guards reference.

## Reference budget

Count before writing. Historical planning ranges are not provider limits or
account-access evidence. Verify current reference roles, counts and source
constraints for the exact model, operation and transport before packaging
parameters; preserve the full measured fractional source timeline.

| Item | Historical planning range |
| --- | --- |
| Distinct mapped subjects (R2V) | 1-8 |
| Reference images per subject | 1-3 selected views, when needed |
| Reference images in edit mode (plan B) | 1-5 |
| Source video and total materials | Current verified operation limits only |

Background extras, removed subjects and generic objects add no supplied images.
The location may use one supplied scene image or approved text within canon
constraints. With scene_image on, count **N supplied refs plus one selected
generated scene** downstream, and **1 source frame plus N refs** at Seedream.
With no supplied refs, verify one-frame synthesis and original-video plus
one-generated-image support before any dependent assets. With explicit off,
omit the generated scene. Individual modality support does not establish the
full simultaneous combination; no silent count reduction or role substitution.

When a count exceeds the recommended range, the package carries a warning:

```text
Reference-count warning: 9 mapped subjects and 16 images exceed the
recommended 1–8 subjects. Stability decreases as the count grows. Proposed
split: shots A (0:00–0:06, subjects 1–4) and B (0:06–0:12, subjects 5–9),
assembled in post. Alternatively, move subjects 7–9 to background extras.
```

The warning goes to the user; the agent does not silently proceed above the
range or silently drop subjects.

## More than eight subjects

When more than eight subjects must keep individual identities, propose options,
not automatic derivatives or generation:

1. **Split by time.** Propose spans at source cuts or changes in the featured
   group, with separate mappings and unchanged source masters. Timing
   adaptations need current requirement evidence and specific user approval.
2. **Split by priority.** Propose which subjects could become background
   extras; do not change an approved disposition without authorization.
3. **Assemble.** The caller owns any authorized generation and assembly.
   Preserve each approved fractional span and its audio tails, record hashes
   and inspect seams for identity, wardrobe, timing and lighting continuity.

Never fold several subjects into one collage image to save slots.

## Multi-cut consistency

Hard cuts in the source are inherited, so the recast must keep who-is-where
across them.

- List per-cut presence in the Guards block when it varies:
  `In the first shot (about 0:00–0:04) Mara and Theo appear; in the close-up
  (about 0:04–0:06) only Mara appears; in the wide (about 0:06–0:09) both.`
- A subject keeps one name and one reference set across every cut, even when
  framing changes from wide to close-up. Add a close-up-friendly front view if
  the source cuts to a close-up of that subject.
- Keep one location reference for all cuts that happen in one place. If the
  source cuts between places, map each place to its own location reference and
  name which cuts use it.
- Timestamps allocate time; they are not frame-accurate edit points. Use the
  source cut times as approximate anchors.

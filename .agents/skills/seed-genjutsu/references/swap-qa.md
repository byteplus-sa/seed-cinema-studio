# Swap QA

Focused reference for `seed-genjutsu` (object-swap mode). Read [the mode guide](object-swap.md) and [the entrypoint](../SKILL.md)
for routing and caller responsibilities.

- [Picture checks](#picture-checks)
- [Audio checks](#audio-checks)
- [Failures and repairs](#failures-and-repairs)

## Picture checks

Inspect the actual output side by side with the source, frame by frame around
each contact window and cut. Record each item as pass, fail or not applicable.

- **Residual original.** No frame shows the original element, a blend of old
  and new, or a second copy of the target. Check the first and last frames and
  every re-entry.
- **Tracking on every appearance.** The target follows the original's path,
  timing, occlusions and exits across every cut; it does not drift, freeze or
  lag behind.
- **Hands and contact points.** Finger count, grip and knuckle placement match
  the source; lips, teeth and skin meet the target cleanly; no melted or
  merged edges at contact.
- **Logo and text fidelity.** Label layout, wordmark shape and colour match the
  reference. Small printed text is not guaranteed; flag drift for a fix pass or
  a post correction, and never accept invented copy.
- **Scale and lighting.** The target sits at the intended scale with the
  surroundings' key direction, reflections and contact shadow.
- **Character identity.** A swapped character matches the selected reference on
  every appearance, including profiles and after occlusions. Target body
  proportions and referenced wardrobe win unless the brief keeps source
  clothing; do not accept a source silhouette or outfit leaking back.
- **Character scene-image on.** Apply [scene-image selection checks](scene-image.md#handoff-and-selection)
  to the actual still before dependent video use. Verify original-frame
  lineage, current identity/scene hashes, simultaneous capabilities and scene
  appearance-only authority. A pending, failed or stale scene is not selected.
  Source video still owns motion/camera/timing; no `first_frame`, mask or
  editing-master substitution. Explicit off has no scene-image requirement.
- **Location integration.** The new environment holds its layout across the
  camera move, parallax is plausible, and kept subjects show no cut-out edge or
  halo.
- **Everything else untouched.** Faces, wardrobe, accessories, other props,
  background, camera, cuts and mouth movement match `@Video 1`.
- **Technical.** The output decodes cleanly with streams matching audio intent. Measure
  decoded timestamps, duration, playback speed and cut boundaries against the
  full source or specifically approved span. Neither 8n+1 nor a blanket duration
  tolerance establishes a timing pass. Report mismatches; any trim, padding,
  rounding or retiming requires current capability evidence, specific user
  approval and a separate derivative record with source span, hashes and audio
  consequences. Check for black side bars the source did not have.

Follow Cinema's draft and promotion policy using current route capabilities.
An unsupported native Draft or promotion capability stays open for an approved
alternative. A contact-window probe requires a difficulty in the current source
or result and user approval of its span. Prior runs are not gates.

## Audio checks

Apply to the actual native or explicitly edited output, following the
[video-to-video inputs contract](../../../contracts/video-to-video-inputs.md#audio-preservation).

- Measure picture and audio without requiring a mux; do not hide a mismatch with padding
  or `-shortest`. Any corrective padding, trim or retiming needs specific user
  approval and a recorded derivative. Preserve independent audio tails.
- Two or three sync points (set-downs, hits, plosives) land on the picture.
- On-screen speech stays on the mouths. Report a visible offset and offer a
  scoped repair or retake, never automatic re-voicing.
- Listen in full; waveforms and loudness readings do not replace listening.

## Failures and repairs

Change one variable per retry: wording, reference or route.

| Symptom | Likely cause | Repair |
| --- | --- | --- |
| Original reappears at an entry or after a cut | Missing per-cut count or Timeline Inheritance gap | State the count per cut and name the re-entry time |
| Two targets appear | Several views read as several objects | Add `The output contains only one <target> throughout.` or drop a view |
| Hand rescales to fit the target | Scale change not stated | State the new scale and how the grip adapts |
| Target copies the packshot's lighting | Reference role did not exclude lighting | Exclude background, surface and lighting in the reference role |
| Source accessories return on a swapped character | Accessories not named | Name each source accessory that must not appear |
| Source build or outfit leaks into the replacement | Character precedence or scene binding lost | Reassert target proportions/clothing, honor explicit source-clothing locks, and reconcile scene selection; no automatic regeneration |
| Generated scene freezes motion or restages the shot | Scene image given source authority | Restore original video motion/camera/timing and scene appearance-only role |
| Location halo or floating feet | Grounding not stated | Add the grounding line and contact shadows |
| Label text garbles | Small print beyond model fidelity | Keep the layout; correct in post if exact copy matters |
| Lettering appears on a plain target | Generic surfaces invite invented text | Describe the surface positively ("smooth solid surface, nothing printed") |
| Wrong hand holds the target | Left and right read as the character's own side | Name the hand by anatomy and frame side |
| `PrivacyInformation` on `@Video 1` before a task exists | The provider declined the submitted input | Stop and report the flagged input and request ID |

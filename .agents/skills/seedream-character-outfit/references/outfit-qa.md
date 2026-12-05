# Outfit QA

Inspect every sample next to the parent sheet. A tool answer from
`seed_understand` is evidence to review, not the verdict.

## Checklist

| Check | Pass condition |
| --- | --- |
| Identity | Close-up face matches the parent: eyes, brows, nose, mouth, skin tone, mark placement |
| Hair | Same style, length and color; only a stated hat hides it |
| Build | Same height-to-head ratio and shoulders; clothing may change silhouette, not the body |
| Outfit | Every listed item present, correct colors and lengths |
| Residual original | No fragment of replaced garments; unchanged garments and accessories remain |
| View agreement | Same layers, sleeve length, construction and colors across all selected parent views |
| Accessories | Glasses lenses clear with eyes visible; hat covers only what was stated; jewelry on the stated side |
| Medium | Same photographic, painted, cel-shaded, crafted or custom treatment; retain line work, shading and intended material response |
| Layout | Parent view count, order, angles, spacing, framing, background and lighting unchanged; gray and three views are not universal gates |
| Expression | Parent expression and view-appropriate gaze preserved |
| Hands/anatomy | Empty hands with the parent's approved finger count, limb structure and proportions; no correction of stylized anatomy |
| Text | No lettering, labels or watermarks |
| Single face | Body panels show no second readable face when the downstream policy needs one |

## Drift triage

| Symptom | Likely cause | Fix |
| --- | --- | --- |
| Face or hair changed | Outfit text overpowered the identity binding | Move the identity descriptor and `@Image 1` binding first; shorten the outfit text |
| Old garment still visible | Residual-original guard too weak | Name each old item under REMOVE and in the prompt; describe the new item's exact area |
| Back panel differs from front | Layers or sleeves not stated | State layers and sleeve lengths for both |
| Glasses reflect or hide the eyes | No clear-lens phrase | Add the clear non-reflective lens wording |
| Hair shorter or hidden under a shawl or scarf | Wrap covers the shoulders | State the hair length and that it falls over the wrap in both body panels |
| Invented label, logo or lettering on a garment | Garment not described as plain | Add "plain fabric, no visible label or print" for that garment |
| Extra readable face in a body panel | Parent behavior or new pose | Use `seedream-character-sheet-cleanup` on the new version |
| Panels merged or reordered | Layout description too brief | Copy the parent Composition text verbatim |
| Surface color shifted | New clothing introduced a color cast | Restore the parent's approved surface color and lighting; do not neutralize an intentionally colored parent |
| Four fingers become five, or painted surfaces become skin | Generic anatomy or photographic cues conflict with the parent | Restore the parent's anatomy and medium locks; remove contradictory generic cues |
| White background or requested profile changed to the default | Template defaults replaced parent evidence | Restore the actual parent background and complete view plan |

## Retry order

1. Tighten the prompt and return the retry to the caller: one sample in default
   review, three in strict where applicable, unless a count was requested.
   Keep the parent as `@Image 1`; prompt-only work authorizes no calls.
2. Change seeds only when supported and the failure is random across samples.
3. For one small item on one panel, prepare `seedream_generate_image` with the
   source sample first in `images` and a structured `bbox` in integer 0-999
   coordinates, without raw tags in the prompt. Use HTTPS or schema-supported
   base64, never a local filepath. The caller verifies selected-model support
   and submits through `ark_job_submit`; never overwrite the source sample.
4. If identity cannot be held, report it. Do not approve a drifted sheet.

Every retry is a new version. Preserve earlier samples and their prompts.

## Records

Record each sample's file, SHA-256, supported seed, artifact or task ID, bytes, and the
parent sheet hash. Provider success sets `review`. Selection follows the project
`approval_mode` after QA passes.

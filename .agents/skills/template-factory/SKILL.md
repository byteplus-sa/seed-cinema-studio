---
name: template-factory
description: Orchestrate reference-led adaptations and remakes with Seedance. Use the source video as the primary reference by default. Use storyboard mode when explicitly requested, and prepare supporting assets for the user's changes in either mode.
---

# Template Factory

Work from one source video and the user's requested changes. Default to
**direct video reference**. Choose **storyboard mode** only when the user
explicitly asks for a storyboard. Keep the selected cinema unit, supplied
script, and confirmed creative choices. Follow
[generation access](../../contracts/generation-access.md) to select the route.
Use Lumina for an explicitly requested standalone Lumina run. For Studio work,
follow the [production policy](../../contracts/production-policy.md).
For prompt-only work, inspect locally and return the requested storyboard plan
or generation prompt with proposed ordered references and settings.

For character swaps, restyle and motion transfer, consume `seed-genjutsu`'s
two-stage prompt package: [character scene image](../seed-genjutsu/references/scene-image.md)
retains its identity-first recipe; [visual reference](../seed-genjutsu/references/visual-reference.md)
uses an actual full source frame first, then optional declared refs for Seedream
5.5. Scene image is default-on; explicit off/words-only/no-image-generation wins,
and missing supplied imagery is not opt-out. Keep other changes scoped to their
existing recipes. This orchestrator owns execution, not the prompt leaf.

1. **Inspect the source and define the change.** Obtain a decodable copy and
   record its source, hash, duration, frame rate, resolution, aspect ratio,
   audio streams, and relevant cuts. Inspect timestamped frames with native
   multimodal perception, using adjacent frames or direct playback to clarify
   motion. Record what the user wants changed and what the take should
   preserve. When source sound matters, use native or documented human
   listening to locate the relevant cues. Record unverified sound or motion
   as unresolved.
2. **Plan the inputs and verify the route.** Identify the supporting assets
   needed for the requested changes and deliverable. Before creating them for
   video, verify that the exact model, operation, and tool support the full
   input combination, including roles, counts, formats, and durations.
   In direct mode, include the source video in that check and follow the
   [source footage contract](../../contracts/video-to-video-inputs.md#source-footage)
   for preservation and approval of any required adaptation. For a
   storyboard-only request, check the inputs for the board. Use direct uploads
   for images and videos when supported, including media showing real people.
   On Lumina, use its native upload. Surface any provider rejection.
   For restyle/motion, check both complete combinations before dependent
   assets: Seedream frame plus N supplied refs (including N = 0 frame-only),
   then original video plus N refs and one selected generated still. Preserve
   the Seedream `dola-seedream-5-5-261028` pin and explicit conflicts, downstream
   pins, conditional/modality limits and native Draft/promotion gates.
   Unknown/unsupported support remains pending, never implicit off or downgrade.
   For character swaps, check the character guide's separate combinations and
   identity-first recipe without applying the restyle/motion binding order.
3. **Prepare the supporting references.** Reuse approved assets or acquire or
   create the ones needed within the authorized scope. An image can define a
   replacement character, product, wardrobe, or location. Audio can supply a
   voice, score, or timing cue. Follow
   [element identification](../../contracts/element-identification.md) and
   [audio-video alignment](../../contracts/audio-video-alignment.md). Apply
   the applicable preflight and registration before submitting each asset,
   storyboard, or video generation. Select the references under the project's
   approval mode before using them and stage the supporting files through the
   verified route.
   For scene image on, reuse a matching selected still or prepare the actual
   frame and declared refs within existing scope, generate/review/persist/select
   the full-scene still before video use. Apply the linked guide's freshness
   key and invalidate dependent requests/reviews/decisions on changes without
   deleting history. Do not create unclear targets or bypass required canon.
   Default review/count and strict review/count follow production policy.
   Prompt-only returns both prompts and a pending scene, with no extraction,
   upload, generation or registration.
4. **Prepare the selected mode.**
   - **Direct video reference.** For authorized generation, preserve the source
     master and select the original or approved derivative. In Studio, persist
     that file with hash-bound selection evidence. Upload the selected file
     through the verified route and bind it as the primary reference for
     timing, motion, or staging. In Studio, record a reason to skip
     `storyboard-visual-plan` when the stage is open (`pending` or `review`),
     out of scope, and its prerequisites are complete.
     For restyle/motion, scene image on keeps supplied refs as Image1..N and the selected generated
     image as ImageN+1 (Image1 if none); the raw frame is not automatically bound.
     The original video owns timing/motion/camera. Restyle preserves source
     identities/layout/place; motion retains explicit target mappings and target
     anatomy over donor with no donor identity/scenery where replaced. Style refs
     never import people/composition. The still is appearance-only, never
     first_frame, editing master, mask or motion authority.
     Character bindings retain the separate character guide's reserved scene
     slot and identity-first recipe, including any extra target views.
   - **Storyboard.** Use `seedream-storyboard` to map at least one panel to each
     source scene. Add panels for significant action, framing, or staging
     changes. Compare the board with the source from opening to ending, fix
     gaps, and record any required selection under the project approval mode.
     Deliver the reviewed board if that is the requested endpoint. For video,
     translate the selected board's staging and transitions into prompt text
     and keep the board and source footage as planning and review material.
     For source-preserving character/restyle/motion transformations, the
     original video still owns timing/motion/camera; boards never replace the
     actual frame or become generation references. Board-only requests stop
     at the board and do not acquire scene-image or video generation stages.
5. **Generate the take.** Use the selected `seed-genjutsu` mode's downstream
   prompt for its transformations, or `seedance-prompt` for other changes,
   preserving what each input controls. Bind the approved supporting
   assets in order with the selected tool's syntax. Follow the
   [execution profile](../../contracts/seedance-execution-profiles.md) for
   native Draft or verified preview mechanics.
6. **Review and refine the take.** Compare the source and the take side by
   side, using the board when storyboard mode was selected. Check that the
   requested changes landed and that the intended cuts, motion, transitions,
   and continuity carried through. Check visible text or branding against the
   brief. Use verified native or documented human listening to review audible
   results, checking requested sound and comparing cue timing against the
   source where relevant. Leave unchecked audio unresolved. Refine the affected
   direction or references, review the next take, and record the decision.

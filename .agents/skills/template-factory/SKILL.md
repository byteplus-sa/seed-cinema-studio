---
name: template-factory
description: Orchestrate reference-led adaptations and remakes with Seedance. Use the source video as the primary reference by default. Use storyboard mode when explicitly requested, and prepare supporting assets for the user's changes in either mode.
---

# Template Factory

Work from one source video and the user's requested changes. Default to
**direct video reference**. Choose **storyboard mode** only when the user
explicitly asks for a storyboard. Keep the selected cinema unit, supplied
script, and confirmed creative choices. For production, follow
[generation access](../../contracts/generation-access.md) and the
[production policy](../../contracts/production-policy.md). For prompt-only work,
inspect locally and return the requested storyboard plan or generation prompt
with proposed ordered references and settings.

1. **Inspect the source and define the change.** Obtain a decodable copy and
   record its source, hash, duration, frame rate, aspect ratio, audio streams,
   and relevant cuts. Inspect timestamped frames with native multimodal
   perception, using adjacent frames or direct playback to clarify motion.
   Record what the user wants changed and what the take should preserve,
   including timing, framing, continuity, or sound when relevant. Record
   unverified sound or motion as unresolved.
2. **Prepare supporting references as needed.** Use the user's prompt to
   decide which assets the change needs. Check that the selected operation
   supports their input roles. For authorized generation, reuse approved assets
   or create or acquire the required references. An image can define a
   replacement character, product, wardrobe, or location. Audio can supply an
   authorized voice, score, or timing cue. Follow the
   [element identification](../../contracts/element-identification.md) and
   [audio-video alignment](../../contracts/audio-video-alignment.md) contracts.
3. **Prepare the selected mode.**
   - **Direct video reference.** Verify the exact input combination, duration,
     and roles. Follow [source footage](../../contracts/video-to-video-inputs.md#source-footage)
     for rights, preservation, and any required adaptation. For authorized
     generation, stage the original video through the provider's accepted
     upload or asset route. Bind it as the primary reference for the timing,
     motion, or staging to preserve. In Studio, skip `storyboard-visual-plan`
     with a reason for this mode.
   - **Storyboard.** Use `seedream-storyboard` to map at least one panel to each
     source scene. Add panels for significant action, framing, or staging
     changes. Compare the board with the source from opening to ending, fix
     gaps, and record any required selection under the project approval mode.
     Deliver the reviewed board if that is the requested endpoint. For video,
     translate the selected board's staging and transitions into prompt text
     and keep the board and source footage as planning and review material.
4. **Generate the take.** Use `seedance-prompt` to describe what changes, what
   to preserve, and what each input controls. Bind the approved supporting
   assets in order with the selected tool's syntax. Apply preflight and
   registration before submission. Follow the
   [execution profile](../../contracts/seedance-execution-profiles.md) for
   native Draft or verified preview mechanics.
5. **Review and refine the take.** Compare the source and the take side by
   side, using the board when storyboard mode was selected. Check that the
   requested changes landed and that the intended cuts, motion, transitions,
   and continuity carried through. Check visible text or branding against the
   brief. For audible results, use verified native or documented human
   listening and leave unchecked audio open. Refine the affected direction or
   references, review the next take, and record the decision.

# Draft and promotion

In both review modes, Seedance 2.5 generates a native 480p **Draft** first and renders the approved Draft
as the higher-resolution **final** later, reusing the Draft's seed and inputs. The
Draft task ID is the handle for that later render, so it is recorded the moment
the provider acknowledges it. Review depth does not waive native Draft-first
generation, source selection or promotion checks. This contract applies to
every new Seedance 2.5 generation;
`production-policy.md` owns approval, review and registry rules.

## Native Draft mechanics

Historical source: the `seedance_2_5_create_task` and `seedance_2_5_premium_create_task`
tool schemas in `ark-mcp`, read through `ark_job_capabilities` on 2026-10-14,
where both listed `draft` and `draft_task_id`. Check it again through
`ark_job_capabilities` before the first submission of a project and record the
result as capability evidence.

| Step | Request | Result |
| --- | --- | --- |
| 1. Draft | `draft: true`; explicit `resolution: "480p"`; prompt, references, duration, ratio, `generate_audio` as for a normal request | A 480p preview, billed as a normal 480p video. Its provider `task_id` is the **draft ID** |
| 2. Final | `draft_task_id: "<draft ID>"` only, plus optional `resolution`, `return_last_frame`, `watermark`, `execution_expires_after`, `priority`, `safety_identifier` | The approved Draft at the verified promotion resolution on that exact binding, billed independently. Ordinary generation resolutions do not establish promotion support |

- `draft` and `draft_task_id` are mutually exclusive.
- The final reuses the Draft's model, prompt, media, duration, ratio, seed,
  `generate_audio` and `omni_reference_task_type`. Do not send `prompt`, `images`,
  `videos`, `audios`, `duration`, `ratio`, `generate_audio` or
  `omni_reference_task_type` with `draft_task_id`.
- Omitted optional settings (for example `watermark`) use the model defaults, not
  the Draft's values; set them again deliberately.
- The Draft must have succeeded, been created by the same tool, and be **at most
  7 days old**. After that the Draft cannot be promoted; the shot needs a new
  generation, which can change picture, timing and audio.
- Because the final reuses the prompt, **edit the prompt only before the Draft**.
  A changed prompt is a new Draft.

## Recording the draft ID

1. Prepare and register the Draft as its own operation (`prepare_request.py
   --register`) with params `draft: true` and `resolution: "480p"`. Save the
   returned provider task ID at once through `operation_store.transition_operation`
   (`provider_task_id`). Never edit registry JSON directly.
2. For future registered attempts, the registry writer automatically adds the
   native 480p Draft to `projects/<project>/drafts.json` on first acknowledgment
   or terminal response with an ID, including failed responses. Revision-checked
   registry updates also capture a late first ID on a terminal operation.
   Capture copies the registered asset/operation, **draft task ID**, prompt/request
   hashes and any context/execution profile. It starts as `drafted`, with no take
   or final operation; it does not imply success, selection or approval.
3. Use `draft_ledger.py record` to attach the take, record a valid approval or
   link the final. Automatic capture uses the UTC acknowledgment date and the
   existing date-based seven-day expiry. It does not rewrite dates on polling.
   Delayed acknowledgment is not evidence of the provider's creation time:
   verify the actual provider deadline before promotion, especially across days.
   Existing acknowledged IDs are not backfilled. Historical adoption stays
   manual with `record --submitted YYYY-MM-DD` using the actual submission date,
   never today's date merely because the job was recovered today.
4. Status moves `drafted` to `approved` (the Draft passed review and a mode-valid
   selection) to `promoted` (a final operation exists). A Draft past its expiry
   that was never promoted is reported as `expired`, without deleting history.
5. Keep the ledger in step with the registry: the registry is authoritative for
   provider IDs and submission state, the ledger for expiry and promotion state.
   `draft_ledger.py list` reports provider/review states and all registered
   `promotion_attempts` linked by `params.draft_task_id`, including unsuccessful
   finals. These are observations, not promotion authorization.

### Retention And Recovery

- **Retain every returned ID**, not just the selected take. Failed, cancelled,
  rejected, superseded and expired attempts remain in the registry and ledger.
  Provider state, review state and ledger state are separate; do not add ad hoc
  ledger statuses or remove an entry because it is no longer useful.
- A returned provider ID cannot be cleared, replaced or assigned to another
  operation. A retry or changed prompt needs a separately authorized operation
  and versioned asset identity. Preserve the old request, ID and result.
  Unknown acceptance requires recovery of that operation, not another submission.
- Registry persistence precedes ledger capture under the existing writer lock.
  **The two files are not one atomic transaction.** If capture fails or the
  process stops between writes, the registry retains the ID. Inspect it, repair
  the ledger problem and use `draft_ledger.py record` with the registered asset,
  operation, provider ID and actual submission date. Do not resubmit, reset the
  registry or delete unrelated ledger entries. Polling does not backfill history.
- Retention cannot extend provider availability. Expired, failed or unselected
  drafts remain auditable but cannot be promoted merely because their IDs exist.

## Promoting a Draft

1. Confirm the registered native 480p Draft completed successfully, has a
   passing review and a selection authorized by the current approval mode, is
   `approved` in the draft ledger, is within 7 days, and its take is the one
   placed in Studio. A provider task ID or an unverified `approved` flag alone
   is insufficient.
2. Prepare a new operation for the final: params `draft_task_id`, `resolution`
   (final resolution) and the settings to repeat (`watermark: false` unless the
   user wants it). Put the Draft operation ID, draft task ID and Draft request hash
   in the request's `extensions.draft_promotion` so the link is auditable. The
   request carries no prompt or references; the prompt snapshot stays the Draft's.
3. Preflight and register it like any other paid request (complete request hash,
   capability evidence listing `draft_task_id`). Strict or explicit required rules need a matching report;
   default needs minimal inline preflight. Any supplied report must pass.
   Report estimated cost at final resolution when available; a missing estimate
   does not block promotion. Then submit through the same transport. Never submit a final
   through a second transport.
4. Save the final's provider task ID, run `draft_ledger.py record` to mark the
   Draft `promoted` with the final operation ID, and download the final.
   The final's ID never replaces the source draft ID. `promoted` records a
   linked attempt, not a successful or approved final. The existing singular
   `final_operation_id` is immutable; this retention change does not authorize
   replacing it or retrying a linked promotion. A new native Draft and final
   require their own authorization when that existing gate blocks reuse.
5. Inspect the final output (picture, audio, timing) before it replaces the Draft
   take in Studio; a promotion does not skip QA, and a different output is a new
   take with its own selection.

## Cost and planning

- Draft cost is a normal 480p generation. The final is billed again at its own
  resolution. Estimate both with the pricing formula in the production recipe and
  report estimated and confirmed costs separately.
- When using drafts, promote in batches within the 7-day window. Run
  `draft_ledger.py list` at session start; plan promotions before expiry.
- If the user explicitly asks for 480p delivery, the Draft can be the delivery
  take after delivery QA and no promotion is needed.

## When native promotion is unavailable

For the exact standard or Premium bindings requiring native Draft, missing controls or an expired Draft block promotion. Resolve the capability mismatch or create a newly authorized native Draft. Preserve the selected model.

For other exact operation profiles, follow [execution profiles](seedance-execution-profiles.md). A verified ordinary preview uses the evidenced resolution and cannot be promoted. Any fresh final requires its own authorization, review and registration.

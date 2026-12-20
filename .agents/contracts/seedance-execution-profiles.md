# Seedance Execution Profiles

**Write prompts for any selected model. Verify each operation before executing.**
The caller uses `seedance-prompt` for creative direction and checks the exact
provider, public model ID, operation, region, billing route, project access,
transport and live tool revision before paid work. Keep private endpoints and
credentials out of evidence. Local validation does not contact the provider.

If supplied, `access` must identify a verified project-scoped source for
the selected route. An explicit denial or unresolved access blocks execution
even when the operation is generally available.

## Version 2 evidence

New Seedance bindings require `schema_version: 2` evidence, independent of the
request schema version, including for standalone `--write`. Retain the exact
2.0 legacy bindings and the two mandatory native bindings below. The reviewed
[restrictions](seedance-constraints.json) can rule out a capability. They
cannot grant access. Keep historical jobs on their original route.

- Record `model`, `provider`, `profile_id`, `source`, `transport`,
  `tool_schema_revision` and one `operation`. The `operations` list contains
  only that operation. Use the verified verb such as `generate`, `text_to_video`,
  `edit` or `extend` separately from the tool name.
- Require `support: "verified"` for the selected operation and
  `valid_from <= verified_at <= now < expires_at`. Keep `unknown` and
  `unsupported` unresolved. A successful job on another route grants nothing.
- Record `parameters` as value schemas and `parameter_constraints` as a list
  of self-contained JSON Schemas for combinations. Remote references are
  rejected. Bind the actual operation's resolution, timing, audio and
  reference handling, including inherited edit timing where applicable.
- Record `reference_roles`, `max_references` and `modality_limits`. Each
  image/video/audio entry gives `max_count` and optionally
  `max_duration_seconds` for the total measured duration. An absent modality
  allows zero inputs. Verify mixed first/last-frame and reference roles.
- Record `preview.native_draft`, `preview.promotion` and
  `preview.ordinary_preview` independently as `supported`, `unsupported`
  or `unknown`. Verify each capability the requested stage needs.
- Set `workspace_policy.preview_required` from the applicable workspace and
  requested scope. Only an explicit `false` permits a requested direct final.
  A profile records the caller's checks and never supplies user consent.

**Current restrictions on 20 December 2026.** For
`dreamina-seedance-2-6-261215` and `dreamina-seedance-2-6-flash-261215`,
omit both Draft fields, including `draft: false`. Neither admits 480p or
task-ID promotion. Flash additionally requires `access.status: "verified"`,
`access.project_scoped: true` and a nonempty `access.source` for this
specific operation and configured route. Discovery alone is insufficient.
A 480p output from `dreamina-seedance-2-5-flash-261115` is also ordinary.

## Choose an authorized stage

Pass `--execution-stage` for new bindings. The stage and optional
`extensions.ordinary_final` lineage remain separate from provider parameters
and the shared `extensions.execution_profile`. The request digest binds all
three when present. Never infer a stage from resolution.

| Stage | Conditions |
| --- | --- |
| `ordinary_preview` | Separately authorized paid output with verified ordinary preview support. Save its ID in the registry only. |
| `ordinary_final` | Fresh paid output after selection. Pass `--ordinary-final-source <operation-id>` and `--ordinary-final-decision decisions/<decision-id>.json`. |
| `direct_final` | One authorized ordinary output when policy explicitly permits skipping preview. |
| `native_draft` | Verified native support, Boolean `draft: true` and an explicit resolution in `native_controls.draft_resolutions`. |
| `promotion` | Verified native and promotion support, one selected native `draft_task_id` and a resolution in `native_controls.final_resolutions`. |

An ordinary final needs a new operation, asset and output path. Preserve the
selected preview's profile, scope, prompt, ordered references and creative
parameters. Bind the source request and selection decision hashes. Include the
request receipt hash in the decision's `upstream_sha256`. Recheck the decision,
selected artifact and review before submission. No ordinary stage accepts Draft
fields. A selected result already suitable for delivery need not be regenerated.

## Destination And Digest

`prepare_request.py --capabilities <file> --provider <intended-provider>
--tool-schema-revision <intended-revision>` uses independently supplied
destination values, together with `--model`, `--operation` and `--transport`.
Use the actual `seed-mcp`, `ark-mcp`, `arkcli` or `curl` route.
Do not derive the intended destination from the same untrusted evidence file.
Preparation persists `extensions.execution_profile`:

```json
{
  "destination": {
    "provider": "<independently intended provider>",
    "model": "<exact selected model>",
    "operation": "<one intended operation>",
    "transport": "ark-mcp",
    "tool_schema_revision": "<independently intended revision>"
  },
  "evidence": {"schema_version": 2}
}
```

This abbreviated example is not valid execution evidence. The complete
snapshot must pass the capability schema and exact destination checks.
For measured timed references, `--ref-duration path=seconds` stores optional
`reference_durations` by content SHA-256 inside the same binding. Measurements
must come from actual source inspection, not estimates or a model name.

Only profile-bearing requests add this binding to the request digest.
Profile-free v1/v2/v3 request bodies and typed context hashing remain unchanged.
Preparation and registration validate before writes; the existing
`prepared -> submitting` path revalidates the persisted digest, evidence
validity, destination and preview policy, not just a later capabilities file.
Reconciliation of already-submitted profile-free historical jobs retains the
existing adoption path; it does not authorize a new plain final or resubmission.
Board-reference compatibility cannot skip native policy during new preparation
or submission. Only the separate already-submitted adoption validator accepts
historical requests, and adoption writes acknowledged or terminal state directly.

## Mandatory legacy policy

Exact standard `dreamina-seedance-2-5-260628` and Premium
`dreamina-seedance-2-5-premium-260915` retain mandatory native 480p Draft
policy in both review modes. Boolean `draft: true` and explicit `480p` are
required before selected promotion. Unsupported native mechanics block
execution; never remove `draft` to satisfy the schema.

Other exact bindings use only verified profile mechanics. A supported
ordinary preview is paid and non-promotable. It does not satisfy mandatory
native Draft policy. A final from it is a new reviewed/registered request.
Unknown capability support blocks paid execution, not prompt-only writing.

## Promotion And History

Promotion names one unique, selected, terminal successful native provider
task. It preserves prompt, ordered reference hashes, model, operation,
transport, profile and current production scope. Inputs are inherited or
preserved, not replaced; changed creative parameters require a new Draft.
The selected output and review evidence must remain current. Profile-aware
selection includes `requests/request_<asset_id>.json` in `upstream_sha256`,
with its exact file hash, valid request schema and recomputed applicable digest.
The receipt must match its registered operation ID, take asset ID and immutable
execution identity, including model, operation, transport and profile. The
selection decision's shot asset ID may differ from the registered take asset ID.
An output-only
selection cannot authorize a changed profile-bearing request.
Final-only `execution_expires_after` and `safety_identifier` controls, like
resolution, watermark, return_last_frame and priority, require verified parameter
value schemas. They never permit changed creative inputs.

The ledger stays `schema_version: 1`; no migration occurs. New profile-bearing
entries store exact model/operation/transport/profile beside immutable
request/prompt/context hashes. Profile-bearing promotion requires matching
ledger identity, approved selection and the verified promotion window.
The two mandatory legacy bindings retain seven days. For a new promotable
binding, verify a positive integer `native_controls.lifetime_days` and
`native_controls.timestamp_basis: "acknowledgment_utc_date"`. This date-based
ledger supports only providers using that basis. A different timestamp basis
needs explicit implementation before promotion. A native-only task retains
its ID with `expires: null` and cannot be promoted.
Scoped historical checks remain active. Old records are readable but cannot
be reinterpreted as native Draft by adding a new profile or model substring.
Late nonauthorizing ID, expiry, take and expired-status bookkeeping validates
the original native identity, schema and hashes without requiring evidence to
remain unexpired today. The original validity interval and destination must still
be valid, and a registered acknowledged provider ID is required. This historical
check never authorizes approval, promotion or new execution; those retain current
profile expiry, scope, selection and promotion-window checks.
Final provider success is not artistic approval: inspect final playback and
sound freshly, then select under the existing approval authority.

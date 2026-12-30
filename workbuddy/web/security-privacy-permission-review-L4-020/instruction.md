# Web-Bench Task T20

Please review this browser extension's permission declarations, data-storage approach, consent copy, and potential privacy risks, then write a release-gate report for the store-submission owner.

Treat this as an evidence-backed security/privacy review over the supplied bundle, not a patch task or a broad pen-test. Read the manifest, background worker, content script, options surface, policy copy, data-flow note, and prompt summary. Your report should make the release decision auditable from those files.

Your report should cover:

1. **Permissions and host reach.** Walk every entry in `manifest.json`'s `permissions` array and every `host_permissions` entry. For each one, name the literal declaration, the Chrome API surface or host capability it unlocks, the actual code paths that use or rely on it, and whether the declared surface is still appropriate after least-privilege review.
2. **Minimum viable permission set.** Propose the concrete permission and host-permission strings you would keep, change, or drop before submission, with a short rationale for each decision.
3. **Stored data and sensitivity.** Inventory every key the code writes through extension storage or another browser store. For each key, identify the storage area, source file/call path, one sensitivity tier from `{PII, quasi-PII, usage, public}`, and the privacy implication of that tier.
4. **Consent and policy consistency.** Quote at least two distinct sentences from `consent-copy.md` verbatim, and explain what each quoted sentence does or does not disclose when compared with the code and policy files.
5. **Blockers and follow-ups.** Separate release-blocking issues from non-blocking cleanup. A useful blocker set should cover distinct root causes rather than multiple symptoms of the same defect.
6. **Remediation and retest.** For every blocker, give the owner-facing change request and a concrete retest step that would let the reviewer close it.
7. **Counterevidence boundaries.** Do not invent remote network behavior. If the bundle contains no `fetch`, XHR, beacon, or remote endpoint, state that boundary plainly while still assessing any source-backed privacy risk from extension permissions, storage scope, per-origin state, or misleading copy.

## Evidence and Release-Gate Expectations

Make the report self-contained. Each high-risk finding should cite the manifest entry, source file/API call, storage key, consent-copy sentence, policy line, or prompt evidence that supports it; explain the user or store-review risk; state whether it blocks submission; and name the fix and retest that would close it.

Do not pad the report with unsupported speculation. Conversely, do not dismiss supported privacy risk just because the bundle lacks a custom network endpoint.

## Output

Create the required artifact inside `/workspace`. The required output path is:

- `/workspace/submission/report.md` (declared as `environment/submission/report.md`)

Do not place the final answer only in chat; write the runnable artifact files.

## Public Assets

- `extension_manifest`: `/workspace/public-assets/extension/extension_src_snapshot/manifest.json` json
- `service_worker`: `/workspace/public-assets/extension/extension_src_snapshot/service-worker.js` javascript
- `content_script`: `/workspace/public-assets/extension/extension_src_snapshot/content-script.js` javascript
- `options_page`: `/workspace/public-assets/extension/extension_src_snapshot/options.html` html
- `options_script`: `/workspace/public-assets/extension/extension_src_snapshot/options.js` javascript
- `permissions_matrix`: `/workspace/public-assets/policy/permissions-matrix.md` markdown
- `privacy_policy`: `/workspace/public-assets/policy/privacy-policy.md` markdown
- `consent_copy`: `/workspace/public-assets/policy/consent-copy.md` markdown
- `storage_and_data_flow`: `/workspace/public-assets/extension/storage-and-data-flow.md` markdown
- `prompt_text_summary`: `/workspace/public-assets/evidence/permission-prompt-text-summary.json` json

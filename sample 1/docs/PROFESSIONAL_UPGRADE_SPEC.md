# XENITH – FieldGuard AI: Professional Upgrade Specification

## Product goal

A multilingual, evidence-led field-work inspection and reporting platform for workers, experts, supervisors and administrators. AI provides assistance and identifies uncertainty; qualified people retain responsibility for consequential decisions.

## Product principles

1. Worker-first: simple language, large touch targets, short steps and voice support.
2. Evidence-led: every finding links to the worker's observation and available evidence.
3. Human-supervised: AI must never certify a workplace, machine, electrical installation or structure as safe.
4. Accessible: regional languages, keyboard support, readable contrast and clear error messages.
5. Secure by default: server-side authorisation, private evidence, secret management and auditable decisions.
6. Honest status: never show demo data, fake AI output or unconfirmed sync as real results.

## Roles and permissions

| Capability | Worker | Expert | Supervisor | Admin |
|---|---:|---:|---:|---:|
| Create and edit own draft | Yes | No | Optional | Yes |
| Submit own inspection | Yes | No | Optional | Yes |
| View assigned review queue | No | Yes | Team summary | Yes |
| Request more evidence | No | Yes | Optional | Yes |
| Record expert decision | No | Yes | No | Restricted override with audit |
| View team analytics | No | Assigned scope | Yes | Yes |
| Manage users and task templates | No | No | No | Yes |

All permission checks must run on the backend. Frontend visibility is not authorisation.

## Worker workflow

1. Sign in and select preferred language.
2. Select occupation and task.
3. Read task-specific instructions and safety caveats.
4. Complete checklist and add observations.
5. Capture or upload evidence.
6. Validate file type, size, readability and relevance; explain any issue to the worker.
7. Request AI assistance when configured. Return `possible_issue`, `no_obvious_issue_observed` or `unable_to_determine` with evidence and confidence.
8. Review and correct all transcriptions and AI-generated text.
9. Save draft or submit.
10. Track review status and respond to evidence requests.

## Report status model

- Draft
- Pending Evidence
- Submitted
- Under Review
- More Evidence Required
- Documentation Approved
- Rejected
- Escalated

A documentation approval is not a safety certification. Preserve status changes and comments in an append-only audit trail.

## Filter design

Use contextual filters rather than placing every filter on every page.

- Worker: occupation, task, status, date range, site, priority (6).
- Expert: worker, report ID, occupation, task, status, severity, date range, evidence availability (8).
- Administrator: worker, expert, department, occupation, site, task, status, severity, date range, AI review state (10).

All filters need clear/reset controls, accessible labels, predictable combinations, server-side pagination and stable sorting.

## AI service contract

Return validated structured data with:

- outcome: `possible_issue` | `no_obvious_issue_observed` | `unable_to_determine`
- visible_finding
- evidence_observed
- confidence: `low` | `medium` | `high`
- limitations
- missing_information
- suggested_next_step
- expert_review_required

Never infer unseen conditions. Never use `no_obvious_issue_observed` as proof of safety. If the model fails, times out or returns invalid data, mark the AI result unavailable and preserve the worker's original submission.

## Evidence storage

Store binary files in private object/file storage and metadata in the database. Enforce file size, MIME type and actual content checks; generate random storage keys; prevent path traversal; authorise every download. Keep originals unchanged and record derived previews separately. Do not store large base64 image payloads in report JSON for the production architecture.

## Database entities

At minimum: users, roles/permissions, worker_profiles, occupations, task_templates, inspections, checklist_responses, evidence_files, ai_assessments, reports, review_actions, notifications, audit_events and sync_jobs.

Use migrations, foreign keys, indexes, transaction boundaries, backup/restore procedures and retention rules. Do not silently discard existing SQLite data during migration.

## Security requirements

- Use a maintained password hashing implementation (Argon2id preferred) in the production backend.
- Use secure, HttpOnly, SameSite cookies over HTTPS; add CSRF protection where cookie-authenticated mutations require it.
- Apply server-side role and object-level access checks.
- Validate all inputs and uploaded file contents.
- Add request size limits, rate limiting and safe error responses.
- Keep provider keys only on the server in environment/secret storage.
- Avoid logging passwords, tokens, private documents or image contents.
- Add audit events for login, evidence access where appropriate, submissions, reviews and administrative changes.
- Add data export, retention and deletion policies.

## Offline and sync requirements

Use a PWA with IndexedDB for queued drafts and evidence metadata. Encrypt or minimise sensitive local data where feasible. Assign client-generated idempotency keys, detect conflicts, retry with backoff and display explicit queued/syncing/synced/failed states. The UI must not claim a report was submitted until the server acknowledges it.

## Design system

- Brand: XENITH / FIELDGUARD AI.
- Primary dark navy: `#0B1220`.
- Accent cyan: `#22D3EE`.
- Light background: `#F5F7FB`.
- Success: `#16A34A`; warning: `#F59E0B`; danger: `#DC2626`.
- Typography: Inter or a readable system fallback.
- Icons: Lucide.
- Cards: 14–18px radius, restrained shadow, consistent spacing.
- Provide light and dark themes, visible focus states, semantic labels and WCAG-conscious contrast.
- Avoid excessive gradients, motion and decorative glass effects.

## Delivery gates

1. Baseline tests pass before refactoring.
2. Every API endpoint has request/response validation and permission tests.
3. Worker, expert and admin journeys pass end-to-end tests.
4. Upload and download access-control tests pass.
5. AI unavailable/timeout/invalid-response cases pass.
6. Migration and backup/restore are demonstrated on a copy of existing data.
7. Mobile, keyboard and language switching are tested.
8. Deployment documentation lists required credentials and known limitations.

## Definition of done

A feature is complete only when it is implemented, connected to real persistence or clearly labelled as demo, permission-protected, tested, documented and usable on mobile. A polished screen with inert controls does not count as implementation.

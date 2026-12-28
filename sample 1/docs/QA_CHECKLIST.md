# Release QA checklist

## Current v3 baseline
- [ ] Run `python -m unittest discover -v`.
- [ ] Confirm the local server starts and `/api/status` responds.
- [ ] Test worker registration, login and logout.
- [ ] Test inspection check, report submission and expert review.
- [ ] Verify AI-disabled mode is clearly communicated.

## Upgrade acceptance
- [ ] Worker cannot read another worker's private report or evidence.
- [ ] Worker cannot call expert/admin actions directly through the API.
- [ ] Expert can only review permitted reports.
- [ ] Uploaded files are validated by actual content and size.
- [ ] AI results are schema-validated and include uncertainty.
- [ ] No AI result claims a system is safe or certified.
- [ ] PDF contains correct report data and evidence references.
- [ ] Filters work together and pagination is server-side.
- [ ] Language switch preserves unsaved form state.
- [ ] Offline queue handles retries and duplicate submissions.
- [ ] Database migration and backup restoration are tested.
- [ ] Secrets and local databases are excluded from Git.
- [ ] Mobile layout, keyboard navigation and contrast are checked.

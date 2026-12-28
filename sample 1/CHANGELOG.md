# V8
- Camera opens a live preview (laptop and phone). Live preview needs localhost or HTTPS; otherwise the device's own picker opens.
- Branded PDF report with photos, findings and review history. Choose "Save as PDF" in the print dialog. Indian-language text uses the device's fonts.

# V7
Setup is unchanged: `python backend/app/main.py`, then open http://localhost:8000.
Create staff accounts with `python backend/app/main.py add-expert NAME` or `add-admin NAME`.
An admin changes a user's role to supervisor on the dashboard. Existing data is kept.

## Added
- Supervisor/admin task assignment with site, team progress, site and workload summaries.
- Workers see assigned work.
- 7-day and 6-month charts and recent activity for staff.
- Photo replace, submit confirmation, offline submission queue with retry and sync status.

## Not finished
- Checking a step still needs the server; reloading the page while offline does not work.
- Complete translations (new screens are English only).
- Dedicated expert queue page, separate evidence-request tracking, AI limitations field.
- Push-style review notifications.

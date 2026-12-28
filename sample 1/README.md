# XENITH – FieldGuard AI

**Intelligent Field Workforce Platform** — multilingual, evidence-led inspections with AI assistance and expert review.

## Presentation demo
Double-click `START_DEMO.bat` (Windows) or run `python demo.py`, then open http://localhost:8000. Accounts: `worker`, `expert`, `admin`, password `demo12345`. All demo reports are sample data. Use for local demos only.

## Run
    pip install -r backend/requirements.txt   # only needed for PDF export
    python backend/app/main.py                # http://localhost:8000
    python backend/app/main.py add-expert NAME
    python backend/app/main.py add-admin NAME
    python -m unittest discover -s tests -v

Set `ANTHROPIC_API_KEY` to turn AI on (`.env` is not loaded automatically). Data is stored in `storage/fieldguard.db`; to keep old data, copy your previous `fieldguard.db` there. Behind HTTPS, set `COOKIE_SECURE=1`. With Docker, mount a volume at `/srv/storage`.

## Not built yet
React/Vite and FastAPI rewrite, PostgreSQL and migrations, offline sync (PWA), notifications, analytics charts, supervisor task assignment, expert assignment, separate photo file storage, full translation of new screens. Server PDFs use Latin fonts only, so use browser print for Indian-language reports. Photo blur and brightness values come from the browser and are not verified by the server. `docs/` describes the target design, not the current state.

# XENITH FieldGuard AI

**Every worker. Every language. Every task.**

A field inspection app with a voxel-style interface. Workers record observations and photo evidence, AI can suggest findings, and a human expert makes the decision.

Built by Team XENITH for Hack the Winter 2027, Challenge II.

> AI findings are suggestions for documentation. They are not a safety certification.

## Features

- **Workers:** 15 occupation types, step-by-step checklists, live camera, voice input, saved drafts and submission status
- **Experts:** report review with evidence, comments, decisions and history
- **Supervisors:** task assignments, site summaries and team progress
- **Admins:** custom tasks and user roles
- **Reports:** branded PDF with photos and review history
- **Offline submission:** a checked report waits on the device and retries when the connection returns
- **Interface:** animated block-world backgrounds, light and dark themes, mobile and desktop layouts

## Tech stack

Python standard library server, SQLite, plain HTML, CSS and JavaScript. ReportLab is used for server-side PDF export. AI features use the Anthropic API.

## Quick start

You need Python 3 installed.

```bash
git clone https://github.com/subhodip012345-jpg/XENITH-FieldGuard-AI.git
cd XENITH-FieldGuard-AI
pip install -r backend/requirements.txt
python backend/app/main.py
```

Open http://localhost:8000 and create a worker account.

### Demo with sample data

```bash
python demo.py
```

On Windows you can double-click `START_DEMO.bat`. The accounts are `worker`, `expert` and `admin`, all with password `demo12345`. Use these for local demos only.

### Staff accounts

```bash
python backend/app/main.py add-expert NAME
python backend/app/main.py add-admin NAME
```

To make a supervisor, create a normal account, then change its role from the admin dashboard.

## Configuration

Set these as environment variables. `.env` files are not loaded automatically.

| Variable | Purpose |
|---|---|
| `ANTHROPIC_API_KEY` | Turns on AI checks and AI translation. Without it the app runs in demo mode. |
| `AI_MODEL` | Optional model override |
| `HOST`, `PORT` | Defaults are `127.0.0.1` and `8000` |
| `FG_DB` | Database path. Default is `storage/fieldguard.db` |
| `COOKIE_SECURE` | Set to `1` when serving over HTTPS |

## Docker

```bash
docker build -t fieldguard .
docker run -p 8000:8000 -v fieldguard-data:/srv/storage fieldguard
```

The live camera preview works on `localhost` or over HTTPS.

## Challenge II focus

The main journey is **Leakage documentation**, with a spoken guide, evidence table and expert review. Run `python tests/evaluate.py` and see `docs/EVALUATION.md` for results and failures.

## Tests

```bash
python -m unittest discover -s tests -v
```

## Current limitations

- Checking a step needs a server connection, and the app cannot reload while offline.
- Newer screens are in English only.
- Server PDF export supports Latin text only. The in-app **Download PDF** button uses the browser and supports Indian scripts.
- Checklists are demonstration templates, not verified inspection rules.
- There is no password reset or push notification.
- Files in `docs/` describe the target design, not the current app.

## Team

Subhodip Khan, Debartha Saha, Soumajit Dhara, Rajdeep Bhattacharyya

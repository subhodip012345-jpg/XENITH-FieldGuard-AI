# Recommended professional structure

The supplied application is currently a small, dependency-free Python HTTP server. The following is the target structure for a staged migration. Do not move files into this structure until the replacement modules exist and the tests pass.

```text
xenith-fieldguard/
├── frontend/                       # React + Vite client (migration phase)
│   ├── public/                     # logo, favicon, static assets
│   └── src/
│       ├── components/             # reusable UI components
│       ├── pages/                  # route-level screens
│       ├── services/               # API clients
│       ├── hooks/                  # reusable React hooks
│       ├── i18n/                   # translation dictionaries
│       ├── utils/                  # validation and formatting
│       ├── App.jsx
│       └── main.jsx
├── backend/                        # FastAPI service (migration phase)
│   └── app/
│       ├── api/                    # versioned HTTP endpoints
│       ├── core/                   # config, auth, permissions
│       ├── db/                     # models, sessions, migrations
│       ├── schemas/                # request/response validation
│       ├── services/               # business logic
│       └── main.py
├── fieldguard/                     # current runnable v3 implementation
│   ├── static/
│   ├── app.py
│   ├── db.py
│   └── rules.py
├── tests/                          # expanded unit, API and end-to-end tests
├── docs/                           # architecture, API, security and user guides
├── storage/                        # runtime files; never commit user evidence
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## File-count guidance

Start with approximately 25–40 meaningful source files after the React/FastAPI migration. Do not create empty modules just to reach a file count. Add a file when it owns a clear responsibility or is independently testable.

## Existing v3 files

- `app.py`: HTTP routing and AI provider calls.
- `db.py`: SQLite persistence, sessions, report workflow and audit records.
- `rules.py`: deterministic checklist validation.
- `static/index.html` and `static/portal.js`: current browser interface.
- `test_rules.py` and `test_portal.py`: existing regression tests.

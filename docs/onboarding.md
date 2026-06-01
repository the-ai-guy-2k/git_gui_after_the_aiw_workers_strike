# Git GUI — Onboarding

## Who this documentation is for

| Audience | Start here |
|----------|------------|
| **DevOps / IT engineers** | This page → `architecture.md` → `operations.md` |
| **Nebula operators** | `docs/nebula/terminology.md` → `docs/nebula/current_state.md` → `docs/nebula/telemetry/` |

You do not need to learn Nebula terminology to run or maintain the application. You do not need traditional DevOps depth to read Nebula passdowns and telemetry.

## Quick start (5 minutes)

1. Clone `https://github.com/the-ai-guy-2k/git_gui_after_the_aiw_workers_strike.git`
2. Create and activate a virtual environment
3. `pip install -r requirements.txt`
4. `python app.py`
5. Open `http://127.0.0.1:5000` and upload a sample repository ZIP

## Repository layout (essentials)

```
app.py              # Flask entry point
core/               # Extract, discover, assess
templates/          # HTML
static/             # CSS
docs/               # Documentation (this tree)
uploads/            # Runtime uploads (gitignored)
extracted_repos/    # Runtime extractions (gitignored)
```

## What Git GUI does today

Answers **“What is the operational state of this repository?”** using evidence detection and rule-based assessment—without AI.

## What Git GUI does not do today

- Host repositories permanently
- Replace git hosting or CI systems
- Provide AI-generated recommendations

## Next reading

- `docs/architecture.md` — system design
- `docs/deployment.md` — PA and local setup
- `docs/troubleshooting.md` — common failures
- `docs/changelog.md` — shakedown history

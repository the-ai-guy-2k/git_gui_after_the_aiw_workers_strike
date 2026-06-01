# Git GUI — Deployment

## Production artifact (PA)

The Git GUI shakedown MVP was packaged as a Production Artifact (PA) and pushed to:

`https://github.com/the-ai-guy-2k/git_gui_after_the_aiw_workers_strike.git`

Branch: `main`

## What is deployed in the repository

Source code for the Flask application, core modules, templates, static files, documentation, and Nebula operational artifacts under `docs/nebula/`.

Runtime upload and extraction directories are **not** committed; they are created locally and ignored via `.gitignore`.

## Local deployment (development)

From the repository root:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python app.py
```

Application URL: `http://127.0.0.1:5000`

## Dependencies

- Python 3.x
- Flask (see `requirements.txt`)

## Not in scope for this artifact

- Docker / container packaging for Git GUI itself
- CI/CD pipeline for Git GUI itself
- Cloud hosting or production WSGI configuration
- Environment-specific secrets management (no `.env` committed)

## Production execution (PE)

PE (running Git GUI as a managed production service) is **not achieved** in the current shakedown loop. See `docs/nebula/current_state.md` for Nebula status tracking.

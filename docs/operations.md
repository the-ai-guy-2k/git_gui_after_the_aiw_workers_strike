# Git GUI — Operations

## Starting the service

```powershell
.\.venv\Scripts\Activate.ps1
python app.py
```

The development server binds to `127.0.0.1:5000` with debug mode enabled in `app.py`.

## Normal operation

1. Open the homepage at `http://127.0.0.1:5000`
2. Select a repository `.zip` file
3. Submit **Upload Repository ZIP**
4. Review the assessment results page

## Operational directories

| Directory | Purpose |
|-----------|---------|
| `uploads/` | Saved ZIP archives |
| `extracted_repos/` | Extracted repository contents |
| `reports/` | Human-readable operational reports |

These directories may accumulate data during use. `.gitignore` excludes runtime contents except `.gitkeep` placeholders.

## Evidence discovery

The discovery engine scans extracted repositories for:

- README variants
- `Dockerfile`
- Docker Compose files
- Terraform (`.tf`)
- GitHub Actions workflows under `.github/workflows/`
- `current_state.md`

## Assessment output

Each upload produces:

- Repository state (e.g. Early, DevOps-Aware)
- Delivery readiness (Not Ready, Needs Work, Candidate)
- Confidence score (0–100, rule-based)
- Strengths, weaknesses, and a single recommended next action
- Evidence summary and file paths

## Nebula operational state

Current Nebula loop status and PA/PE/PAPE tracking live in:

`docs/nebula/current_state.md`

AIW execution reports live in:

`docs/nebula/telemetry/`

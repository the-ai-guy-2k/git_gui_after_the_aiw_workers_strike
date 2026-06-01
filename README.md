# Git GUI After The AIW Workers Strike

## Project purpose

Git GUI is a repository operational awareness tool. Its long-term purpose is to answer: **What is the operational state of this project?**

## Current status

ACI-04 Assessment Engine — uploads ZIP archives, extracts them, discovers evidence with paths, builds a knowledge object, and displays rule-based assessments.

## Current loop

Loop 1 — Local MVP Build

## How to run locally

From the repository root:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python app.py
```

Open [http://127.0.0.1:5000](http://127.0.0.1:5000) in your browser.

## Upload workflow

1. Save ZIP to `uploads/`
2. Extract safely into `extracted_repos/` (`core/repo_extractor.py`)
3. Discover evidence and paths (`core/repository_discovery.py`)
4. Build knowledge object (`core/knowledge_object.py`)
5. Run assessment (`core/assessment_engine.py`)
6. Render `templates/assessment_results.html`

## Knowledge object

`core/knowledge_object.py` converts discovery output into structured evidence and signals:

- `has_documentation` — README present
- `has_containerization` — Docker or Docker Compose present
- `has_cicd` — GitHub Actions workflows present
- `has_infrastructure_as_code` — Terraform present
- `has_current_state` — `current_state.md` present

## Assessment engine

`core/assessment_engine.py` produces rule-based operational meaning from the knowledge object:

- **Repository state** — Unknown, Early, Structured, DevOps-Aware, Delivery-Ready Candidate
- **Delivery readiness** — Not Ready, Needs Work, Candidate
- **Confidence score** — deterministic points from detected evidence (max 100)
- **Strengths / weaknesses** — simple rule-based lists
- **Recommended next action** — deterministic guidance (no AI)

### Confidence scoring

| Evidence | Points |
|----------|--------|
| README | +20 |
| Docker or Docker Compose | +20 |
| GitHub Actions | +20 |
| Terraform | +15 |
| current_state.md | +15 |
| Files scanned > 0 | +10 |

## Assessment output

The assessment results page shows repository state, delivery readiness, confidence score, strengths, weaknesses, recommended next action, evidence summary, and evidence paths for each detected artifact type.

## Evidence discovery

Discovery captures boolean flags and relative paths for:

- README
- Dockerfile
- Docker Compose
- Terraform (`.tf`)
- GitHub Actions (`.github/workflows/*.yml` / `*.yaml`)
- `current_state.md`

## What ACI-04 does NOT do

- OpenAI, LLM, vector database, or semantic search integration
- AI-generated narratives or recommendations beyond simple rules
- PAPE calculations, commit, push, or deploy

## Telemetry / teltree folder purpose

The `telemetry/` folder stores Nebula operational teltrees for AIW execution results:

- `telemetry/aiw_success_reports/` — reports after successful ACI completion
- `telemetry/aiw_error_reports/` — reports for blockers, errors, or failed validation
- `telemetry/README.md` — definitions and usage guidance

See `telemetry/README.md` for full details.

## Prior ACIs (summary)

- **ACI-01** — Flask foundation and homepage
- **ACI-02** — ZIP upload intake, `.gitignore`, telemetry folders
- **ACI-03** — Safe extraction and evidence discovery
- **ACI-04** — Evidence paths, knowledge object, assessment engine, assessment UI

# Git GUI After The AIW Workers Strike

## Project purpose

Git GUI is a repository operational awareness tool. Its long-term purpose is to answer: **What is the operational state of this project?**

## Current status

ACI-06 Documentation Bootstrap — Nebula Documentation Standard v2 under `docs/`. Application capability unchanged since ACI-04 (upload, extract, discover, assess).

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

## Documentation layout

Dual-audience documentation lives under `docs/`:

```
docs/
├── nebula/              # Nebula operators (telemetry, state, terminology)
│   ├── telemetry/       # AIW success/error reports
│   ├── guidance/        # Operational guidance (reserved)
│   ├── passdowns/       # Operator passdowns (reserved)
│   ├── assessments/     # Nebula assessments (reserved)
│   ├── noc_art/         # N.O.C. Art (reserved)
│   ├── terminology.md   # Nebula glossary
│   └── current_state.md # Live PA/PE/PAPE and loop status
├── architecture.md      # System design (DevOps / IT)
├── deployment.md        # PA and local setup
├── operations.md        # Day-to-day usage
├── troubleshooting.md
├── known_issues.md
├── onboarding.md
├── changelog.md
└── adr/                 # Architecture decision records
```

| Audience | Start here |
|----------|------------|
| DevOps / IT | `docs/onboarding.md` |
| Nebula operators | `docs/nebula/terminology.md` |

## Telemetry / teltree

Nebula operational teltrees are under `docs/nebula/telemetry/`:

- `docs/nebula/telemetry/aiw_success_reports/` — successful ACI completion
- `docs/nebula/telemetry/aiw_error_reports/` — errors and blockers
- `docs/nebula/telemetry/README.md` — usage guidance

See `docs/nebula/telemetry/README.md` for details.

## Prior ACIs (summary)

- **ACI-01** — Flask foundation and homepage
- **ACI-02** — ZIP upload intake, `.gitignore`, telemetry folders
- **ACI-03** — Safe extraction and evidence discovery
- **ACI-04** — Evidence paths, knowledge object, assessment engine, assessment UI
- **ACI-05 / ACI-05R** — PA package, version control verification
- **ACI-06** — Documentation Standard v2 under `docs/`

# Git GUI — Architecture

## Overview

Git GUI is a local Flask web application that accepts a repository ZIP archive, extracts it safely, discovers operational evidence, builds a knowledge object, and produces a rule-based assessment.

## Components

| Component | Location | Role |
|-----------|----------|------|
| Web application | `app.py` | Routes, upload handling, workflow orchestration |
| Repository extractor | `core/repo_extractor.py` | Safe ZIP extraction into `extracted_repos/` |
| Repository discovery | `core/repository_discovery.py` | Filesystem walk; evidence flags and paths |
| Knowledge object | `core/knowledge_object.py` | Structured evidence and operational signals |
| Assessment engine | `core/assessment_engine.py` | Deterministic scoring and recommendations |
| Templates | `templates/` | HTML UI (homepage, assessment results, messages) |
| Static assets | `static/style.css` | Layout and styling |

## Request flow

```
Browser → POST /upload → Save ZIP (uploads/)
       → Extract (extracted_repos/)
       → Discover evidence + paths
       → Build knowledge object
       → Run assessment
       → Render assessment_results.html
```

## Data storage

- **Uploads:** `uploads/` — incoming ZIP files (gitignored at runtime)
- **Extractions:** `extracted_repos/` — extracted repository trees (gitignored at runtime)
- **Reports:** `reports/` — deployment and operational reports (selected files tracked in git)

No database is used. All processing is filesystem-based.

## Security notes

ZIP extraction uses path traversal checks before extract. Uploaded filenames are sanitized with `secure_filename`.

## Deferred design choices

- OpenAI / LLM integration — not implemented
- Production WSGI server — not configured in this artifact
- Authentication — not implemented

See `docs/adr/ADR-0001-Git-GUI-Foundation.md` for decision records.

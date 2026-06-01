# Git GUI — Known Issues

## Product limitations

- **Local dev server only** — No production WSGI configuration ships with this artifact.
- **No authentication** — Any user with network access to the bound host can upload ZIPs.
- **No persistence layer** — Upload and extraction data remain on local disk only.
- **Rule-based assessment only** — No LLM, semantic analysis, or confidence calibration beyond fixed scoring rules.
- **Single-file upload** — One ZIP per request; no batch or repository URL import.
- **No ZIP extraction into assessment of nested git metadata** — Discovery is filename/path based, not git-aware.

## Documentation

- Nebula terminology is isolated under `docs/nebula/terminology.md` for operators; industry docs avoid requiring Nebula vocabulary.
- `current_state.md` moved to `docs/nebula/` as of ACI-06; references in older telemetry reports may use historical paths.

## Nebula status

- **PA:** Achieved (source artifact in deployment repository)
- **PE:** Not achieved
- **PAPE:** Not achieved

## Out of scope (not bugs)

- OpenAI integration
- Docker packaging for Git GUI
- CI/CD for Git GUI repository
- Automated deployment to a hosting target

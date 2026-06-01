# ADR-0001: Git GUI Foundation

**Status:** Accepted  
**Date:** 2026-06-01  
**Context:** Git GUI After The AIW Workers Strike — Loop 1 Local MVP

## Decision

Establish the Git GUI shakedown MVP using Flask, local filesystem storage, and rule-based assessment—deferring AI integration.

## Options considered

| Area | Chosen | Alternatives considered |
|------|--------|-------------------------|
| Web framework | Flask | FastAPI, Django |
| Storage | Local filesystem (`uploads/`, `extracted_repos/`) | Database, object store |
| Assessment | Rule-based scoring engine | OpenAI / LLM analysis |
| Deployment artifact | Source repo on GitHub | Container image (deferred) |

## Rationale

### Flask

- Minimal surface area for a shakedown MVP
- Simple template rendering for upload and assessment pages
- Single-file entry point (`app.py`) easy to validate in Nebula ACIs

### Local file storage

- No database setup required for operators
- Matches upload → extract → discover workflow
- `.gitignore` excludes runtime artifacts from PA commits

### Rule-based assessment

- Deterministic, testable outputs for shakedown validation
- Answers operational questions without external API dependencies
- Transparent scoring aligned with detected evidence paths

### OpenAI deferred

- Out of scope for Loop 1 MVP and PA package
- Avoids API keys, cost, and non-deterministic outputs during shakedown
- Documented as future consideration only

## Consequences

- Positive: Fast local setup, clear validation criteria, no external AI dependency
- Negative: Assessment depth limited to filesystem evidence; no semantic code understanding
- Neutral: PE and PAPE require separate ACIs beyond this foundation

## Compliance

This ADR reflects implemented behavior through ACI-04. No speculative features are recorded here.

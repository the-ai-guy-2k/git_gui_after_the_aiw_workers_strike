# Nebula Terminology

Reference for Nebula operators. Traditional DevOps / IT documentation under `docs/` does not require these terms.

## Roles and entities

| Term | Meaning |
|------|---------|
| **DWN** | Directive issuing authority (e.g. CYKADELI DWN) |
| **DMN** | Decision / mission navigation role in Nebula operations |
| **OG** | Oversight or governing context in Nebula command flow |
| **AIW** | AI Worker — execution agent (e.g. Cursor AI Editor / CAE) |

## Work packaging

| Term | Meaning |
|------|---------|
| **ACI** | Agent Change Instruction — scoped unit of work for an AIW |
| **PA** | Production Artifact — validated source deliverable in the deployment repository |
| **PE** | Production Execution — running the artifact as a managed production service |
| **PAPE** | Production Artifact + Production Execution — full operational delivery |

## Operations

| Term | Meaning |
|------|---------|
| **N.O.C. Art** | Nebula operational communication artifact (visual or narrative ops material) |
| **Telemetry / teltree** | Structured record of AIW execution outcomes under `docs/nebula/telemetry/` |
| **Passdown** | Operator-to-operator continuity notes (`docs/nebula/passdowns/`) |
| **Guidance** | Nebula operational guidance (`docs/nebula/guidance/`) |

## Status usage in Git GUI

- **PA Achieved:** Source artifact verified in `git_gui_after_the_aiw_workers_strike` remote repository
- **PE Not Achieved:** No managed production deployment of Git GUI in this loop
- **PAPE Not Achieved:** PA without PE does not satisfy PAPE

See `docs/nebula/current_state.md` for live status fields.

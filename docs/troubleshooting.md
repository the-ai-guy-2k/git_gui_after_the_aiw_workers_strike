# Git GUI — Troubleshooting

## Application will not start

**Symptom:** `python app.py` fails with import errors.

**Checks:**

- Virtual environment activated: `.\.venv\Scripts\Activate.ps1`
- Dependencies installed: `pip install -r requirements.txt`
- Running from repository root

## Upload returns an error page

| Message | Likely cause | Action |
|---------|--------------|--------|
| No file was provided | Empty POST | Select a file before submit |
| Only .zip files are accepted | Non-ZIP selected | Upload a `.zip` archive |
| Could not extract the ZIP safely | Zip slip or corrupt archive | Use a trusted ZIP; avoid path traversal entries |
| Could not process the repository archive | Corrupt or invalid ZIP | Recreate the archive |

## Assessment score seems low

The confidence score is **rule-based**, not AI-derived. Points are awarded only for detected evidence (README, containerization, CI/CD, Terraform, `current_state.md`, and files scanned).

Upload a ZIP that contains the artifacts you expect to be detected.

## Evidence paths missing on results page

Discovery records paths only when files match known patterns (see `docs/operations.md`). Verify the ZIP structure after extraction under `extracted_repos/`.

## Port already in use

**Symptom:** Address already in use on port 5000.

**Action:** Stop the other process using port 5000, or change the port in `app.py` (local development only).

## Debug mode

`app.py` runs Flask with `debug=True`. Do not use this setting for internet-facing production deployments.

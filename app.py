import os
from pathlib import Path

from flask import Flask, render_template, request
from werkzeug.utils import secure_filename

from core.assessment_engine import assess_repository
from core.knowledge_object import build_knowledge_object
from core.repo_extractor import extract_repository_zip
from core.repository_discovery import discover_repository

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
UPLOAD_FOLDER = os.path.join(BASE_DIR, "uploads")
EXTRACT_FOLDER = os.path.join(BASE_DIR, "extracted_repos")
ALLOWED_EXTENSION = ".zip"

EVIDENCE_LABELS = [
    ("README", "readme"),
    ("Docker", "docker"),
    ("Docker Compose", "docker_compose"),
    ("Terraform", "terraform"),
    ("GitHub Actions", "github_actions"),
    ("current_state.md", "current_state"),
]


def _upload_message_page(title: str, message: str) -> str:
    return render_template("upload_message.html", title=title, message=message)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/upload", methods=["POST"])
def upload():
    if "repo_zip" not in request.files:
        return _upload_message_page(
            "Upload Error",
            "No file was provided. Please choose a repository ZIP file and try again.",
        )

    file = request.files["repo_zip"]

    if not file or file.filename == "":
        return _upload_message_page(
            "Upload Error",
            "No file was selected. Please choose a repository ZIP file and try again.",
        )

    filename = secure_filename(file.filename)
    if not filename:
        return _upload_message_page(
            "Upload Error",
            "The selected filename is not valid. Please try again with a .zip file.",
        )

    _, ext = os.path.splitext(filename)
    if ext.lower() != ALLOWED_EXTENSION:
        return _upload_message_page(
            "Upload Error",
            "Only .zip files are accepted. Please upload a repository ZIP archive.",
        )

    os.makedirs(UPLOAD_FOLDER, exist_ok=True)
    save_path = os.path.join(UPLOAD_FOLDER, filename)
    file.save(save_path)

    try:
        extracted_path = extract_repository_zip(save_path, EXTRACT_FOLDER)
        repo_name = Path(filename).stem
        discovery = discover_repository(extracted_path, repo_name=repo_name)
        knowledge = build_knowledge_object(discovery)
        assessment = assess_repository(knowledge, discovery)
    except ValueError as exc:
        return _upload_message_page(
            "Extraction Error",
            f"Could not extract the ZIP safely: {exc}",
        )
    except Exception as exc:
        return _upload_message_page(
            "Processing Error",
            f"Could not process the repository archive: {exc}",
        )

    return render_template(
        "assessment_results.html",
        knowledge=knowledge,
        assessment=assessment,
        uploaded_filename=filename,
        evidence_labels=EVIDENCE_LABELS,
    )


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)

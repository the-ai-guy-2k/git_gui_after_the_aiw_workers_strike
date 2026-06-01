import os
from pathlib import Path


README_NAMES = {"readme.md", "readme", "readme.txt", "readme.rst"}
DOCKER_COMPOSE_NAMES = {
    "docker-compose.yml",
    "docker-compose.yaml",
    "compose.yml",
    "compose.yaml",
}


def _detect_evidence(repo_path: str) -> dict:
    readme_paths: list[str] = []
    docker_paths: list[str] = []
    docker_compose_paths: list[str] = []
    terraform_paths: list[str] = []
    github_actions_paths: list[str] = []
    current_state_paths: list[str] = []
    files_scanned = 0

    for root, _dirs, files in os.walk(repo_path):
        for filename in files:
            files_scanned += 1
            lower_name = filename.lower()
            full_path = Path(root) / filename
            rel_path = full_path.relative_to(repo_path).as_posix()
            rel_parts = full_path.relative_to(repo_path).parts
            rel_lower = [part.lower() for part in rel_parts]

            if lower_name in README_NAMES:
                readme_paths.append(rel_path)

            if lower_name == "dockerfile":
                docker_paths.append(rel_path)

            if lower_name in DOCKER_COMPOSE_NAMES:
                docker_compose_paths.append(rel_path)

            if lower_name.endswith(".tf"):
                terraform_paths.append(rel_path)

            if lower_name == "current_state.md":
                current_state_paths.append(rel_path)

            if (
                len(rel_lower) >= 3
                and rel_lower[0] == ".github"
                and rel_lower[1] == "workflows"
                and lower_name.endswith((".yml", ".yaml"))
            ):
                github_actions_paths.append(rel_path)

    readme_paths = sorted(set(readme_paths))
    docker_paths = sorted(set(docker_paths))
    docker_compose_paths = sorted(set(docker_compose_paths))
    terraform_paths = sorted(set(terraform_paths))
    github_actions_paths = sorted(set(github_actions_paths))
    current_state_paths = sorted(set(current_state_paths))

    return {
        "readme_found": bool(readme_paths),
        "readme_paths": readme_paths,
        "docker_found": bool(docker_paths),
        "docker_paths": docker_paths,
        "docker_compose_found": bool(docker_compose_paths),
        "docker_compose_paths": docker_compose_paths,
        "terraform_found": bool(terraform_paths),
        "terraform_paths": terraform_paths,
        "github_actions_found": bool(github_actions_paths),
        "github_actions_paths": github_actions_paths,
        "current_state_found": bool(current_state_paths),
        "current_state_paths": current_state_paths,
        "files_scanned": files_scanned,
    }


def discover_repository(repo_path: str, repo_name: str | None = None) -> dict:
    """
    Walk an extracted repository and collect operational evidence with paths.
    """
    repo_path = os.path.abspath(repo_path)
    resolved_name = repo_name or os.path.basename(repo_path)

    evidence = _detect_evidence(repo_path)
    return {
        "repo_name": resolved_name,
        "extracted_path": repo_path,
        **evidence,
    }

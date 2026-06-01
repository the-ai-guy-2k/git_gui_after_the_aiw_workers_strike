def build_knowledge_object(discovery: dict) -> dict:
    """
    Transform a discovery object into a repository knowledge object with signals.
    """
    evidence = {
        "readme": {
            "found": discovery.get("readme_found", False),
            "paths": discovery.get("readme_paths", []),
        },
        "docker": {
            "found": discovery.get("docker_found", False),
            "paths": discovery.get("docker_paths", []),
        },
        "docker_compose": {
            "found": discovery.get("docker_compose_found", False),
            "paths": discovery.get("docker_compose_paths", []),
        },
        "terraform": {
            "found": discovery.get("terraform_found", False),
            "paths": discovery.get("terraform_paths", []),
        },
        "github_actions": {
            "found": discovery.get("github_actions_found", False),
            "paths": discovery.get("github_actions_paths", []),
        },
        "current_state": {
            "found": discovery.get("current_state_found", False),
            "paths": discovery.get("current_state_paths", []),
        },
    }

    has_containerization = evidence["docker"]["found"] or evidence["docker_compose"]["found"]

    signals = {
        "has_documentation": evidence["readme"]["found"],
        "has_containerization": has_containerization,
        "has_cicd": evidence["github_actions"]["found"],
        "has_infrastructure_as_code": evidence["terraform"]["found"],
        "has_current_state": evidence["current_state"]["found"],
    }

    return {
        "repo_name": discovery.get("repo_name", ""),
        "files_scanned": discovery.get("files_scanned", 0),
        "extracted_path": discovery.get("extracted_path", ""),
        "evidence": evidence,
        "signals": signals,
    }

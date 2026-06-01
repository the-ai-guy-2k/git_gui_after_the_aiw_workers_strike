def _calculate_confidence_score(discovery: dict) -> int:
    score = 0
    if discovery.get("readme_found"):
        score += 20
    if discovery.get("docker_found") or discovery.get("docker_compose_found"):
        score += 20
    if discovery.get("github_actions_found"):
        score += 20
    if discovery.get("terraform_found"):
        score += 15
    if discovery.get("current_state_found"):
        score += 15
    if discovery.get("files_scanned", 0) > 0:
        score += 10
    return min(score, 100)


def _repository_state(score: int) -> str:
    if score <= 20:
        return "Unknown"
    if score <= 40:
        return "Early"
    if score <= 60:
        return "Structured"
    if score <= 80:
        return "DevOps-Aware"
    return "Delivery-Ready Candidate"


def _delivery_readiness(score: int) -> str:
    if score <= 40:
        return "Not Ready"
    if score <= 70:
        return "Needs Work"
    return "Candidate"


def _strengths(signals: dict) -> list[str]:
    strengths = []
    if signals.get("has_documentation"):
        strengths.append("Documentation Present")
    if signals.get("has_containerization"):
        strengths.append("Containerization Present")
    if signals.get("has_cicd"):
        strengths.append("CI/CD Present")
    if signals.get("has_infrastructure_as_code"):
        strengths.append("Infrastructure as Code Present")
    if signals.get("has_current_state"):
        strengths.append("Operational Tracking Present")
    return strengths


def _weaknesses(signals: dict) -> list[str]:
    weaknesses = []
    if not signals.get("has_documentation"):
        weaknesses.append("No Documentation Detected")
    if not signals.get("has_containerization"):
        weaknesses.append("No Containerization Detected")
    if not signals.get("has_cicd"):
        weaknesses.append("No CI/CD Detected")
    if not signals.get("has_infrastructure_as_code"):
        weaknesses.append("No Infrastructure as Code Detected")
    if not signals.get("has_current_state"):
        weaknesses.append("No current_state.md Detected")
    return weaknesses


def _recommended_next_action(signals: dict) -> str:
    if not signals.get("has_documentation"):
        return "No README detected. Add project documentation."
    if not signals.get("has_cicd"):
        return "No CI/CD detected. Add GitHub Actions workflow."
    if not signals.get("has_current_state"):
        return "No operational tracking detected. Add current_state.md."
    if not signals.get("has_containerization"):
        return "No containerization detected. Add Dockerfile or Docker Compose."
    if not signals.get("has_infrastructure_as_code"):
        return "No infrastructure as code detected. Add Terraform configuration."
    return "Repository shows baseline operational signals. Continue hardening delivery practices."


def assess_repository(knowledge: dict, discovery: dict) -> dict:
    """
    Produce a rule-based operational assessment from a knowledge object.
    """
    signals = knowledge.get("signals", {})
    score = _calculate_confidence_score(discovery)

    return {
        "repository_state": _repository_state(score),
        "delivery_readiness": _delivery_readiness(score),
        "confidence_score": score,
        "strengths": _strengths(signals),
        "weaknesses": _weaknesses(signals),
        "recommended_next_action": _recommended_next_action(signals),
    }

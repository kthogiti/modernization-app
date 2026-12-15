def determine_decision(risk: str) -> str:
    decisions = {
        "LOW": "APPROVED",
        "MEDIUM": "APPROVED",
        "HIGH": "PENDING_APPROVAL",
        "CRITICAL": "ENHANCED_REVIEW",
    }
    try:
        return decisions[risk]
    except KeyError as exc:
        raise ValueError(f"Unsupported risk category: {risk}") from exc

def advise(alert, vitals):
    """Stub advisor. Returns suggestions only, never commands.
    Placeholder text for an educational simulator; a real LLM replaces this later."""
    return {
        "alert_id": alert["id"],
        "summary": (
            f"MAP is {vitals['map']} mmHg and heart rate is {vitals['hr']} bpm. "
            "A steady fall in pressure with a rising heart rate fits ongoing blood loss."
        ),
        "checks": [
            "Inspect the access site for bleeding or swelling",
            "Review recent trend in MAP and heart rate",
            "Consider whether to pause and reassess",
        ],
    }

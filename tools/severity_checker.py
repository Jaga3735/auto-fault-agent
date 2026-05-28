def check_severity(severity: str, system: str) -> dict:
    """
    Tool 2: Determines if vehicle is safe to drive.
    Args:
        severity (str): "high", "medium", "low", or "unknown"
        system (str): Affected vehicle system e.g. "Engine"
    Returns:
        dict: safe_to_drive (bool), urgency, action (str advice)
    """
    # Systems where even "medium" severity = high urgency
    critical_systems = ["Engine", "Transmission", "Brakes", "Engine Timing"]

    # Advice dictionary: maps severity → advice
    advice = {
        "high": {
            "safe_to_drive": False,
            "urgency": "IMMEDIATE",
            "action": ("Stop driving. Schedule repair immediately. "
                       "Continuing may cause serious damage or safety risk.")
        },
        "medium": {
            "safe_to_drive": True,
            "urgency": "SOON",
            "action": "Drive carefully. Schedule service within this week."
        },
        "low": {
            "safe_to_drive": True,
            "urgency": "MONITOR",
            "action": "Monitor issue. Schedule routine service at next opportunity."
        },
        "unknown": {
            "safe_to_drive": False,
            "urgency": "UNKNOWN",
            "action": "Unknown code. Consult a certified mechanic for diagnosis."
        }
    }

    # Get base advice for this severity level
    result = advice.get(severity, advice["unknown"]).copy()

    # Special override: critical systems with medium severity = HIGH urgency
    if system in critical_systems and severity == "medium":
        result["urgency"] = "HIGH"
        result["action"] = ("Critical system affected. "
                            "Do not delay repair beyond 2-3 days.")

    return result


# Test block
if __name__ == "__main__":
    print(check_severity("high", "Engine"))
    print(check_severity("medium", "Exhaust"))
    print(check_severity("medium", "Transmission"))  # Should be HIGH urgency
def estimate_repair_cost(system: str, severity: str) -> dict:
    """
    Tool 3: Estimates repair cost range in INR.
    Args:
        system (str): Affected vehicle system
        severity (str): Fault severity level
    Returns:
        dict: min cost, max cost, note, disclaimer
    """
    # Cost ranges in INR by system and severity
    cost_map = {
        "Engine": {
            "high": {"min": 15000, "max": 80000, "note": "May require parts replacement"},
            "medium": {"min": 5000, "max": 25000, "note": "Sensor or minor component repair"},
            "low": {"min": 1000, "max": 5000, "note": "Routine maintenance likely sufficient"},
        },
        "Fuel System": {
            "high": {"min": 8000, "max": 30000, "note": "Injector or pump replacement"},
            "medium": {"min": 2000, "max": 10000, "note": "Cleaning or sensor replacement"},
            "low": {"min": 500, "max": 3000, "note": "Tune-up or filter change"},
        },
        "Exhaust": {
            "high": {"min": 20000, "max": 60000, "note": "Catalytic converter replacement"},
            "medium": {"min": 3000, "max": 15000, "note": "O2 sensor or minor repair"},
            "low": {"min": 500, "max": 3000, "note": "Inspection and cleaning"},
        },
        "Transmission": {
            "high": {"min": 25000, "max": 120000, "note": "Major transmission work required"},
            "medium": {"min": 5000, "max": 30000, "note": "Solenoid or fluid service"},
            "low": {"min": 1000, "max": 8000, "note": "Fluid change and inspection"},
        },
        "Engine Timing": {
            "high": {"min": 20000, "max": 70000, "note": "Timing chain/belt replacement"},
            "medium": {"min": 5000, "max": 20000, "note": "VVT solenoid or oil service"},
            "low": {"min": 1000, "max": 5000, "note": "Oil change and inspection"},
        },
    }

    # Default if system not in map
    default = {"min": 2000, "max": 20000, "note": "Requires professional diagnosis"}

    # Get the cost map for the system, or default if system not found
    system_costs = cost_map.get(system, {})
    cost = system_costs.get(severity, default)

    return {
        "system": system,
        "estimated_min_inr": cost["min"],
        "estimated_max_inr": cost["max"],
        "note": cost["note"],
        "disclaimer": "Actual cost varies by vehicle make/model and service center."
    }


# Test block
if __name__ == "__main__":
    print(estimate_repair_cost("Engine", "high"))
    print(estimate_repair_cost("Transmission", "medium"))
    print(estimate_repair_cost("Unknown System", "low"))  # Should use default
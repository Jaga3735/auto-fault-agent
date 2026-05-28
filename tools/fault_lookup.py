import json
import os

def lookup_fault_code(code: str) -> dict:
    """
    Tool 1: Looks up a fault code in the local database.
    Args:
        code (str): The OBD-II fault code, e.g. "P0300"
    Returns:
        dict: Fault information including description, system,
        causes, severity. Returns "not found" dict if unknown.
    """
    # Normalize: uppercase and strip spaces
    code = code.upper().strip()

    # Build the path to the JSON file
    # __file__ = this file's location (tools/fault_lookup.py)
    # .. means go one level up (to project root)
    data_path = os.path.join(
        os.path.dirname(__file__),
        "../data/fault_codes.json"
    )

    # Open and load the JSON
    with open(data_path, "r") as f:
        fault_db = json.load(f)

    # Check if code exists in database
    if code in fault_db:
        result = fault_db[code]
        result["code"] = code  # Add the code itself to result
        result["found"] = True
        return result
    else:
        # Return a structured "not found" response
        return {
            "code": code,
            "found": False,
            "description": "Unknown fault code",
            "system": "Unknown",
            "common_causes": [],
            "severity": "unknown"
        }
    
# Test block — at the very bottom of fault_lookup.py
if __name__ == "__main__":
    result = lookup_fault_code("P0300")
    print(result)
    print("---")
result2 = lookup_fault_code("P9999") # Unknown code
print(result2)

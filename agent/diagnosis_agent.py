import os
import sys
from dotenv import load_dotenv
from google.genai import Client

# Load .env file
load_dotenv()

# Get API Key
api_key = os.getenv("GOOGLE_API_KEY")

if not api_key:
    raise ValueError("GOOGLE_API_KEY is not set in environment variables.")

# Initialize Gemini Client
client = Client(api_key=api_key)

# Print available methods
print("Available methods in client:", dir(client))

# Print available Gemini models
print("\nAVAILABLE MODELS:\n")

try:
    for model in client.models.list():
        print(model.name)
except Exception as e:
    print("Error fetching models:", e)

# Add project root to path
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

# Import tools
from tools.fault_lookup import lookup_fault_code
from tools.severity_checker import check_severity
from tools.cost_estimator import estimate_repair_cost


def run_diagnosis_agent(fault_code: str, user_symptoms: str = "") -> dict:
    """
    Main Agentic AI orchestrator
    """

    print(f"\n[Agent] Starting diagnosis for: {fault_code}")

    # STEP 1 - Fault Lookup
    print("[Agent] Tool 1: Looking up fault code...")

    fault_info = lookup_fault_code(fault_code)

    print(f"[Agent] Found: {fault_info['description']}")

    # STEP 2 - Severity Check
    print("[Agent] Tool 2: Checking severity...")

    severity_info = check_severity(
        fault_info["severity"],
        fault_info["system"]
    )

    print(f"[Agent] Urgency: {severity_info['urgency']}")

    # STEP 3 - Cost Estimation
    print("[Agent] Tool 3: Estimating repair cost...")

    cost_info = estimate_repair_cost(
        fault_info["system"],
        fault_info["severity"]
    )

    print(
        f"[Agent] Cost range: Rs.{cost_info['estimated_min_inr']} - Rs.{cost_info['estimated_max_inr']}"
    )

    # STEP 4 - Build Prompt
    print("[Agent] Calling Gemini LLM for final diagnosis...")

    symptoms_text = user_symptoms if user_symptoms else "None reported"

    causes_text = ", ".join(fault_info["common_causes"])

    prompt = f"""
You are an expert automotive diagnostic AI assistant.

A vehicle has triggered a fault code.

FAULT CODE: {fault_code}

DESCRIPTION: {fault_info["description"]}

AFFECTED SYSTEM: {fault_info["system"]}

COMMON CAUSES: {causes_text}

SEVERITY: {fault_info["severity"]}

USER SYMPTOMS: {symptoms_text}

SAFETY ASSESSMENT:
- Safe to drive: {severity_info["safe_to_drive"]}
- Urgency: {severity_info["urgency"]}
- Recommended action: {severity_info["action"]}

REPAIR COST ESTIMATE:
- Range: Rs.{cost_info["estimated_min_inr"]:,} to Rs.{cost_info["estimated_max_inr"]:,}
- Note: {cost_info["note"]}

Write a clear, friendly diagnostic report.

Include:
1. Fault explanation
2. Possible causes
3. Immediate action
4. Service center expectations
5. Prevention tip

Use bullet points.
Keep it simple and non-technical.
"""

    # STEP 5 - Gemini Call
    try:

        # Replace this model after checking printed available models
        MODEL_NAME = "models/gemini-2.5-flash"

        response = client.models.generate_content(
            model=MODEL_NAME,
            contents=prompt
        )

        llm_text = response.text

        print("[Agent] LLM response received.")

    except Exception as e:

        print("\n[ERROR] Gemini API Error:")
        print(e)

        llm_text = f"Gemini API Error: {str(e)}"

    # STEP 6 - Final Report
    final_report = {
        "fault_code": fault_code,
        "fault_info": fault_info,
        "severity_info": severity_info,
        "cost_info": cost_info,
        "ai_diagnosis": llm_text,
    }

    print("[Agent] Diagnosis complete!\n")

    return final_report


# MAIN TEST
if __name__ == "__main__":

    report = run_diagnosis_agent(
        "P0300",
        "Car shaking at idle"
    )

    print("=" * 60)
    print("AI DIAGNOSIS")
    print("=" * 60)

    print(report["ai_diagnosis"])
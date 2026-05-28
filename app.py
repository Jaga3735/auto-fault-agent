import streamlit as st
import sys
import os

# Make sure Python can find our agent module
sys.path.append(os.path.dirname(__file__))

from agent.diagnosis_agent import run_diagnosis_agent

# ■■ Page Configuration ■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■
# Must be the FIRST streamlit command in the file
st.set_page_config(
    page_title="Auto Fault Diagnosis AI",
    page_icon="🚗",
    layout="centered",
)

# ■■ Page Title & Header ■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■
st.title("Automotive Fault Diagnosis AI Agent")
st.markdown("*Powered by Agentic AI + Google Gemini*")
st.divider()

# ■■ Input Section ■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■
st.subheader("Enter Fault Details")

# Two-column layout for inputs
col1, col2 = st.columns(2)

with col1:
    fault_code = (
        st.text_input(
            "OBD-II Fault Code",
            placeholder="e.g. P0300",
            help="Enter the fault code from your OBD scanner",
        )
        .upper()
        .strip()
    )

with col2:
    st.markdown("**Sample codes to try:**")
    st.code("P0300\nP0171\nP0420\nP0700\nP0011")

# Symptoms input
symptoms = st.text_area(
    "Describe symptoms (optional)",
    placeholder="e.g. Car shaking, rough idle, check engine light on...",
    height=80,
)

# ■■ Diagnose Button ■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■
if st.button("Diagnose Now", type="primary", use_container_width=True):

    if not fault_code:
        st.warning("Please enter a fault code first.")

    else:
        # Show spinner while agent runs
        with st.spinner("AI Agent running diagnosis... please wait..."):

            try:
                report = run_diagnosis_agent(fault_code, symptoms)

                # ■■ Severity Badge ■■■■■■■■■■■■■■■■■■■■■■■■■
                severity = report["fault_info"]["severity"]
                urgency = report["severity_info"]["urgency"]
                action = report["severity_info"]["action"]

                if severity == "high":
                    st.error(f"HIGH SEVERITY | {urgency}: {action}")

                elif severity == "medium":
                    st.warning(f"MEDIUM SEVERITY | {urgency}: {action}")

                else:
                    st.success(f"LOW SEVERITY | {urgency}: {action}")

                # ■■ Metric Cards ■■■■■■■■■■■■■■■■■■■■■■■■■■■
                st.divider()

                c1, c2, c3 = st.columns(3)

                c1.metric("Fault Code", report["fault_code"])

                c2.metric(
                    "System",
                    report["fault_info"]["system"]
                )

                c3.metric(
                    "Est. Cost (INR)",
                    f"Rs.{report['cost_info']['estimated_min_inr']:,} - "
                    f"Rs.{report['cost_info']['estimated_max_inr']:,}"
                )

                # ■■ Fault Details ■■■■■■■■■■■■■■■■■■■■■■■■■■
                st.divider()
                st.subheader("Fault Details")

                st.write(
                    f"**Description:** "
                    f"{report['fault_info']['description']}"
                )

                st.write("**Common Causes:**")

                for cause in report["fault_info"]["common_causes"]:
                    st.write(f"• {cause}")

                # ■■ AI Diagnosis ■■■■■■■■■■■■■■■■■■■■■■■■■■■
                st.divider()
                st.subheader("AI Diagnosis Report")

                st.markdown(report["ai_diagnosis"])

                # ■■ Disclaimer ■■■■■■■■■■■■■■■■■■■■■■■■■■■■■
                st.divider()

                st.caption(
                    "Disclaimer: AI-assisted tool for educational/demo purposes. "
                    "Always consult a certified mechanic for actual repairs."
                )

            except Exception as e:
                st.error(f"Error: {str(e)}")
                st.info(
                    "Check that GOOGLE_API_KEY is set in your .env file"
                )

# ■■ Footer ■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■
st.divider()

st.markdown(
    "Built with Agentic AI | Google Gemini + Streamlit | Automotive Domain"
)
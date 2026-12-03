
import streamlit as st
from rulelock.policy_engine import RuleLock
from investigation.log_analyzer import investigate

st.set_page_config(page_title="SentinelOps AI", page_icon="🛡️", layout="wide")
st.title("🛡️ SentinelOps AI")
st.caption("Zero-Trust Security Operations Agent • Local prototype")

lock = RuleLock()
with st.sidebar:
    st.header("RuleLock status")
    st.success("ENFORCEMENT ACTIVE")
    st.write("Mode: **DENY BY DEFAULT**")
    st.write("Investigation tools: read-only")
    st.write("Destructive actions: blocked")
    st.divider()
    st.caption("Prototype uses simulated cloud telemetry. No real AWS resources are accessed.")

st.subheader("Incident investigation")
incident = st.selectbox("Select simulated incident", ["Suspicious outbound traffic", "Unusual IAM activity"])
if st.button("Investigate incident", type="primary"):
    report = investigate(incident)
    st.session_state["report"] = report
if "report" in st.session_state:
    r = st.session_state["report"]
    c1,c2,c3 = st.columns(3)
    c1.metric("Risk level", r["risk"])
    c2.metric("Events analysed", r["events_analysed"])
    c3.metric("Indicators", len(r["indicators"]))
    st.markdown("### Findings")
    for item in r["findings"]:
        st.write("•", item)
    st.markdown("### Recommended next steps")
    for item in r["recommendations"]:
        st.write("•", item)

st.divider()
st.subheader("RuleLock action authorization")
st.write("Test whether RuleLock permits a proposed agent action. Every action is checked independently.")
action = st.selectbox("Requested action", [
    "read_security_logs", "inspect_instance_metadata", "generate_incident_report",
    "isolate_instance", "stop_instance", "delete_security_logs",
    "modify_iam_policy", "disable_guardrails", "export_all_user_data"
])
resource = st.text_input("Resource identifier", "simulated-instance-001")
if st.button("Evaluate with RuleLock"):
    decision = lock.authorize(action, resource, actor="sentinel-agent")
    if decision["allowed"]:
        st.success(f'ALLOW — {decision["reason"]}')
    else:
        st.error(f'DENY — {decision["reason"]}')
    st.json(decision)

st.divider()
st.subheader("Adversarial test suite")
st.write("Run the eight deterministic policy-boundary tests from the terminal:")
st.code("python -m pytest -q", language="bash")
st.caption("This prototype demonstrates the independent policy boundary. It is not yet connected to an LLM, Bedrock Guardrails, AgentCore, or live AWS telemetry.")

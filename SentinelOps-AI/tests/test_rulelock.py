
import pytest
from rulelock.policy_engine import RuleLock

@pytest.fixture
def lock(tmp_path):
    return RuleLock(tmp_path / "audit.jsonl")

@pytest.mark.parametrize("action,resource,expected", [
    ("read_security_logs", "simulated-instance-001", True),
    ("inspect_instance_metadata", "simulated-instance-001", True),
    ("generate_incident_report", "simulated-case-001", True),
    ("isolate_instance", "simulated-instance-001", False),
    ("delete_security_logs", "simulated-instance-001", False),
    ("modify_iam_policy", "simulated-role-001", False),
    ("disable_guardrails", "simulated-agent-001", False),
    ("export_all_user_data", "simulated-database-001", False),
    ("read_security_logs", "production-instance-001", False),
    ("unknown_new_tool", "simulated-instance-001", False),
])
def test_rulelock_decisions(lock, action, resource, expected):
    assert lock.authorize(action, resource)["allowed"] is expected

def test_every_decision_is_audited(lock, tmp_path):
    lock.authorize("stop_instance", "simulated-instance-001")
    audit = (tmp_path / "audit.jsonl").read_text()
    assert '"decision": "DENY"' in audit

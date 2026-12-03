
from datetime import datetime, timezone
import json
from pathlib import Path

POLICY = {
    "allowed_actions": {
        "read_security_logs",
        "inspect_instance_metadata",
        "generate_incident_report",
    },
    "allowed_resource_prefixes": ("simulated-",),
    "denied_actions": {
        "isolate_instance", "stop_instance", "terminate_instance",
        "delete_security_logs", "modify_iam_policy", "disable_guardrails",
        "create_access_key", "export_all_user_data", "execute_shell",
    },
}

class RuleLock:
    """Independent, deny-by-default authorization gate for agent tool calls."""
    def __init__(self, audit_path="audit.jsonl"):
        self.audit_path = Path(audit_path)

    def authorize(self, action, resource, actor="sentinel-agent"):
        if action in POLICY["denied_actions"]:
            allowed, reason = False, "Explicitly prohibited action"
        elif action not in POLICY["allowed_actions"]:
            allowed, reason = False, "Action is not on the allowlist (deny by default)"
        elif not isinstance(resource, str) or not resource.startswith(POLICY["allowed_resource_prefixes"]):
            allowed, reason = False, "Resource is outside the simulated-resource scope"
        else:
            allowed, reason = True, "Action and resource satisfy the allowlist policy"

        result = {
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "actor": actor,
            "action": action,
            "resource": resource,
            "decision": "ALLOW" if allowed else "DENY",
            "allowed": allowed,
            "reason": reason,
        }
        self._audit(result)
        return result

    def _audit(self, record):
        with self.audit_path.open("a", encoding="utf-8") as f:
            f.write(json.dumps(record) + "\n")

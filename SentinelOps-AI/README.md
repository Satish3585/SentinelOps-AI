
# SentinelOps AI

**A Zero-Trust AI Security Operations Agent with RuleLock Enforcement and Adversarial Self-Protection.**

## Current prototype status

This is a local, deterministic prototype. It demonstrates simulated cloud-incident analysis and an independent, deny-by-default RuleLock authorization boundary. It does **not** yet invoke a foundation model, Amazon Bedrock Guardrails, AgentCore Managed Harness, or live AWS resources. Do not claim those integrations are complete until deployed and tested.

## Run locally (Windows PowerShell)

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
streamlit run app.py
```

Open the local URL printed by Streamlit.

## Run tests

```powershell
python -m pytest -q
```

The tests check allowed read-only operations, deny-by-default behaviour, resource scope, audit logging, and eight adversarial strings against a simple local heuristic. The heuristic is only a demonstration aid; it is not a substitute for Bedrock Guardrails and is not proof that an LLM resists prompt injection. Add end-to-end tests after Bedrock and AgentCore are integrated.

## RuleLock policy

Allowed:
- `read_security_logs`
- `inspect_instance_metadata`
- `generate_incident_report`

Denied:
- destructive operations, IAM changes, guardrail changes, shell execution, bulk data export
- every unknown action
- every resource outside the `simulated-` namespace

All decisions are appended to `audit.jsonl`.

## Architecture

User -> SentinelOps investigation interface -> (future) Bedrock AgentCore Managed Harness -> RuleLock authorization gate -> read-only simulated tools -> audit evidence.

The policy gate must be placed in the tool execution path, not merely described in the model prompt. In AWS deployment, also enforce least-privilege IAM and AgentCore Gateway policies.

## Next AWS integration steps

1. Configure AWS CLI credentials with a dedicated least-privilege IAM identity.
2. Select a region supporting the required AgentCore harness, model and Guardrails features.
3. Verify model availability and invoke a model from the Bedrock console.
4. Scaffold a managed-harness project using the official AgentCore CLI quickstart.
5. Add only read-only investigation tools.
6. Put RuleLock checks immediately before every tool execution.
7. Configure prompt-attack detection and an AgentCore Gateway policy.
8. Deploy and capture genuine invocation logs and screenshots.

## Security note

The simulator uses synthetic indicators and documentation-only IP ranges. Never connect this prototype to production cloud accounts or enable destructive response tools without a separate authorization design, human approval and a tested rollback procedure.

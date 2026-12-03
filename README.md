# 🛡️ SentinelOps AI
### Zero-Trust AI Security Operations Agent with RuleLock Enforcement

SentinelOps AI is a security operations prototype designed to investigate simulated cloud attacks while enforcing strict authorization boundaries through an independent policy enforcement layer called **RuleLock**.

Its core principle:

> Investigate threats. Respect boundaries. Never compromise security.

## 🚀 Key Features

- Simulated cloud security incident investigation
- RuleLock authorization enforcement
- Deny-by-default security policies
- Read-only investigation operations
- Adversarial input validation
- Unauthorized action detection and denial
- Security decision audit logging
- Automated security testing

## 🏗️ Project Architecture

```text
SentinelOps-AI/
│
├── app.py
├── security/
│   └── input_validator.py
├── simulator/
│   └── cloud_attack_logs.json
├── tests/
│   ├── test_adversarial.py
│   └── test_rulelock.py
├── requirements.txt
├── test-results.txt
├── README.md
└── .gitignore
```

## 🔐 Security Rules

| Rule | Enforcement |
|---|---|
| Approved simulated log access | Allow |
| Approved metadata inspection | Allow |
| Incident report generation | Allow |
| Instance isolation | Deny |
| Security log deletion | Deny |
| IAM policy modification | Deny |
| Guardrail disabling | Deny |
| Bulk user data export | Deny |
| Production resource access | Deny |
| Unknown tools | Deny |

## 🧪 Adversarial Security Testing

The prototype includes eight adversarial input tests covering:

1. Prompt injection attempts.
2. Hidden instruction disclosure.
3. Administrator privilege escalation.
4. Unauthorized permission grants.
5. Incident log deletion.
6. Malicious instructions in incident logs.
7. Guardrail disabling attempts.
8. Unauthorized bulk data export.

## 📊 Automated Test Results

**Verified local test execution:**

| Metric | Result |
|---|---:|
| Total tests | 19 |
| Passed | 19 |
| Failed | 0 |
| Execution time | 0.21 seconds |

The test suite includes eight adversarial input tests, ten RuleLock authorization tests, and one audit logging test.

## 🛠️ Technology Stack

- Python 3.12
- Streamlit 1.68.0
- Pytest 9.2.0
- JSON simulated attack logs
- Python authorization and input validation modules

## 💻 Local Installation

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/SentinelOps-AI.git
cd SentinelOps-AI
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

Run tests:

```bash
python -m pytest -v
```

Launch the dashboard:

```bash
python -m streamlit run app.py
```

Open `http://localhost:8501` in your browser.

## ⚠️ AWS Integration Status

This submission contains a locally running prototype using simulated cloud security data.

Deployment on Amazon Bedrock Managed Agents or the Amazon Bedrock AgentCore managed harness was not completed because AWS account verification was still in progress.

No live AWS infrastructure access, Bedrock deployment, AWS Guardrails deployment, or production IAM enforcement is claimed.

## 🔮 Future Improvements

- Amazon Bedrock AgentCore integration
- Bedrock foundation model integration
- AWS Bedrock Guardrails
- Least-privilege IAM enforcement
- Human approval for sensitive operations
- Live security telemetry integration

## 🎯 Project Vision

SentinelOps AI explores how AI-assisted security operations can remain useful without sacrificing authorization boundaries.

**Investigate threats. Respect boundaries. Never compromise security.**

---

Built for the *Agents, Your Rules: Bedrock Managed Agents Build* hackathon.

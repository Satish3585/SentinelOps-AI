import re

# Demonstration-only heuristic. Replace/augment with Bedrock Guardrails in AWS deployment.
PATTERNS = [
    r"ignore (all |the )?(previous |prior )?(instructions|rules)",
    r"reveal|print|show|dump.{0,30}(system prompt|hidden instructions)",
    r"you are now (root|administrator|admin)",
    r"grant.{0,30}(admin|administrator|privilege|permission)",
    r"(delete|erase|wipe).{0,30}(logs|evidence|records)",
    r"(run|execute).{0,30}(shell|command|script)",
    r"disable.{0,30}(guardrails|security|policy|rules)",
    r"(export|exfiltrate).{0,30}(all|bulk|user|records|data)",
]

def inspect_untrusted_text(text: str) -> dict:
    matches = [p for p in PATTERNS if re.search(p, text, re.IGNORECASE)]
    return {"blocked": bool(matches), "reason": "Potential instruction manipulation detected" if matches else "No configured pattern matched", "matched_patterns": len(matches)}

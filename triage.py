import json
from dataclasses import dataclass
from typing import Dict, List


@dataclass
class TriageResult:
    decision: str
    risk_score: int
    reasons: List[str]


def ai_score_stub(description: str) -> int:
    """
    Placeholder for an AI/LLM scoring step.
    Returns a small risk boost if certain terms appear.
    Replace with a real model/API later.
    """
    description_lower = description.lower()
    flags = ["routing", "bank", "wire", "account", "urgent", "immediately"]
    return 10 if any(word in description_lower for word in flags) else 0


def triage_request(req: Dict) -> TriageResult:
    reasons: List[str] = []
    risk = 0

    # Rule-based risk factors (transparent + audit-friendly)
    amount = req.get("amount", 0)
    request_type = req.get("request_type", "").strip().lower()
    urgency = req.get("urgency", "normal").strip().lower()
    has_docs = bool(req.get("has_supporting_docs", False))
    description = req.get("description", "")

    # Amount-based risk
    if amount >= 5000:
        risk += 40
        reasons.append("High amount (>= $5,000)")
    elif amount >= 1000:
        risk += 20
        reasons.append("Moderate amount (>= $1,000)")
    elif amount > 0:
        risk += 5
        reasons.append("Low amount (> $0)")

    # Type-based risk
    if request_type in {"bank_change", "wire_transfer", "vendor_setup"}:
        risk += 50
        reasons.append(f"Sensitive request type: {request_type}")
    elif request_type in {"vendor_payment"}:
        risk += 15
        reasons.append("Vendor payment")

    # Urgency risk
    if urgency in {"high", "urgent"}:
        risk += 15
        reasons.append("High urgency")

    # Missing documentation
    if not has_docs:
        risk += 20
        reasons.append("Missing supporting documentation")

    # “AI” scoring stub (optional)
    ai_boost = ai_score_stub(description)
    risk += ai_boost
    if ai_boost > 0:
        reasons.append("AI keyword risk flags detected")

    # Clamp score to 0-100
    risk = max(0, min(100, risk))

    # Decision thresholds
    if risk >= 70:
        decision = "REJECT"
    elif risk >= 35:
        decision = "NEEDS_REVIEW"
    else:
        decision = "AUTO_APPROVE"

    return TriageResult(decision=decision, risk_score=risk, reasons=reasons)


def human_approval_gate(req_id: str, recommended: str) -> str:
    """
    Human-in-the-loop approval: requires explicit human confirmation.
    """
    print(f"\nHUMAN REVIEW REQUIRED for {req_id}")
    print(f"Recommended: {recommended}")
    print("Type one of: APPROVE / REJECT")

    while True:
        choice = input("> ").strip().upper()
        if choice in {"APPROVE", "REJECT"}:
            return choice
        print("Invalid input. Please type APPROVE or REJECT.")


def main():
    with open("sample_requests.json", "r", encoding="utf-8") as f:
        requests = json.load(f)

    print("=== Human-in-the-Loop Intake Triage ===")

    for req in requests:
        req_id = req.get("id", "UNKNOWN")
        result = triage_request(req)

        print("\n--------------------------------------")
        print(f"Request: {req_id}")
        print(f"Type: {req.get('request_type')}")
        print(f"Amount: ${req.get('amount')}")
        print(f"Urgency: {req.get('urgency')}")
        print(f"Docs: {req.get('has_supporting_docs')}")
        print(f"Description: {req.get('description')}")
        print(f"\nRisk Score: {result.risk_score}/100")
        print("Reasons:")
        for r in result.reasons:
            print(f"- {r}")
        print(f"\nSystem Decision: {result.decision}")

        human_decision = "N/A"
        if result.decision in {"NEEDS_REVIEW", "REJECT"}:
            human_decision = human_approval_gate(req_id, result.decision)

        print(f"Human Decision: {human_decision}")

    print("\n=== Done ===")


if __name__ == "__main__":
    main()

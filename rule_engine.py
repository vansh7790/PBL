# rule_engine.py

def evaluate_claim(claim):
    explanation = []

    if not claim["policy_active"]:
        explanation.append("Policy is inactive")
        return "REJECTED", explanation

    if claim["claim_amount"] > claim["coverage_limit"]:
        explanation.append("Claim amount exceeds coverage limit")
        return "REJECTED", explanation

    # Fraud / risk-aware rule
    if claim["claim_amount"] >= 0.9 * claim["coverage_limit"]:
        explanation.append(
            "Claim amount is close to coverage limit and requires manual review"
        )
        return "REVIEW", explanation

    if not claim["documents_verified"]:
        explanation.append("Required documents are not verified")
        return "REVIEW", explanation

    explanation.append("Policy is active")
    explanation.append("Claim amount is within coverage limit")
    explanation.append("All documents are verified")

    return "APPROVED", explanation

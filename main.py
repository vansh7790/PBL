# main.py
import json
from rule_engine import evaluate_claim
from blockchain import create_block


# ---------------- DISPLAY FUNCTION ----------------
def display_claim_report(claim_id, decision, explanation, block_hash):
    print("\n" + "=" * 50)
    print(f"Claim ID        : {claim_id}")
    print("-" * 50)
    print(f"Decision        : {decision}")

    confidence_map = {
        "APPROVED": "HIGH",
        "REVIEW": "MEDIUM",
        "REJECTED": "HIGH"
    }

    print(f"Confidence      : {confidence_map[decision]}")
    print("-" * 50)

    print("Reasoning:")
    for reason in explanation:
        print(f"  ✓ {reason}")

    print("-" * 50)
    print("Natural Explanation:")

    if decision == "APPROVED":
        sentence = "The claim was approved because " + ", ".join(explanation) + "."
    elif decision == "REJECTED":
        sentence = "The claim was rejected because " + ", ".join(explanation) + "."
    else:
        sentence = "The claim requires manual review because " + ", ".join(explanation) + "."

    print(f"  {sentence}")

    print("-" * 50)
    print(f"Audit Hash      : {block_hash[:15]}...")
    print("=" * 50)


# ---------------- MAIN EXECUTION ----------------
if __name__ == "__main__":

    claims = [
        {
            "policy_active": True,
            "claim_amount": 45000,
            "coverage_limit": 50000,
            "documents_verified": True
        },
        {
            "policy_active": True,
            "claim_amount": 49000,
            "coverage_limit": 50000,
            "documents_verified": True
        },
        {
            "policy_active": False,
            "claim_amount": 20000,
            "coverage_limit": 50000,
            "documents_verified": True
        }
    ]

    ledger = []
    previous_hash = "0"

    for idx, claim in enumerate(claims, start=1):
        decision, explanation = evaluate_claim(claim)

        block_data = {
            "claim_id": idx,
            "decision": decision,
            "explanation": explanation
        }

        block = create_block(block_data, previous_hash)
        ledger.append(block)
        previous_hash = block["hash"]

        # Display clean formatted output
        display_claim_report(idx, decision, explanation, block["hash"])

    # Save ledger to file (optional but professional)
    with open("ledger.json", "w") as f:
        json.dump(ledger, f, indent=4)

    print("\nLedger saved to ledger.json")

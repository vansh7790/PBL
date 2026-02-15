# main.py
import json
from rule_engine import evaluate_claim
from blockchain import create_block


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

        print(f"\nClaim #{idx}")
        print("Decision:", decision)
        print("Explanation:")
        for e in explanation:
            print("-", e)

        block_data = {
            "claim_id": idx,
            "decision": decision,
            "explanation": explanation
        }

        block = create_block(block_data, previous_hash)
        ledger.append(block)
        previous_hash = block["hash"]

    print("\n================ BLOCKCHAIN LEDGER ================\n")
    print(json.dumps(ledger, indent=4))

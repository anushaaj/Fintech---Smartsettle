import pandas as pd
import json
from scheduler import schedule_transactions


def load_transactions(file_path):

    df = pd.read_csv(file_path)

    transactions = []

    for _, row in df.iterrows():
        transactions.append({
            "tx_id": row["tx_id"],
            "amount": int(row["amount"]),
            "arrival_time": int(row["arrival_time"]),
            "max_delay": int(row["max_delay"]),
            "priority": int(row["priority"])
        })

    return transactions


def main():
    print("DEBUG: entered main")

    transactions = load_transactions("settle_sample.csv")
    print(f"DEBUG: loaded {len(transactions)} transactions")

    assignments, total_cost, debug_log = schedule_transactions(transactions)
    print(f"DEBUG: scheduled, got assignments {assignments} and total_cost {total_cost}")

    submission = {
        "assignments": assignments,
        "total_system_cost_estimate": round(total_cost, 2)
    }

    with open("submission.json", "w") as f:
        json.dump(submission, f, indent=2)

    print("Submission file generated: submission.json")
    print("Estimated Cost:", total_cost)


if __name__ == "__main__":
    main()
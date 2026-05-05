import sys
import importlib

# Force reload of modules
if 'scheduler' in sys.modules:
    del sys.modules['scheduler']
if 'utils' in sys.modules:
    del sys.modules['utils']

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

transactions = load_transactions("transactions.csv")
print("Testing scheduler with test sample...")
print(f"Loaded {len(transactions)} transactions\n")

# Show transaction details
print("Transactions:")
for tx in sorted(transactions, key=lambda x: x["arrival_time"] + x["max_delay"]):
    print(f"  {tx['tx_id']}: arrival={tx['arrival_time']}, max_delay={tx['max_delay']}, deadline={tx['arrival_time']+tx['max_delay']}, amount={tx['amount']}")

assignments, total_cost, _debug = schedule_transactions(transactions)

print(f"\nAssignments:")
for a in assignments:
    if a.get("failed"):
        print(f"  {a['tx_id']}: FAILED")
    else:
        print(f"  {a['tx_id']}: {a['channel_id']} start={a['start_time']}")

print(f"\nTotal Cost: ${total_cost:.2f}")

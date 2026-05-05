#!/usr/bin/env python3
"""Fresh scheduler test"""
import sys
import importlib

# Clear module cache
mods_to_clear = [m for m in sys.modules if 'scheduler' in m or 'utils' in m]
for mod in mods_to_clear:
    del sys.modules[mod]

# Now import
import pandas as pd
import json

# Get scheduler module directly
import importlib.util
spec = importlib.util.spec_from_file_location("scheduler", "scheduler.py")
scheduler_module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(scheduler_module)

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

print("Loading transactions...")
transactions = load_transactions("transactions.csv")
print(f"Loaded {len(transactions)} transactions\n")

print("Running scheduler...")
result = scheduler_module.schedule_transactions(transactions)
print(f"Result type: {type(result)}, length: {len(result)}")

if len(result) == 3:
    assignments, total_cost, debug_log = result
    print(f"\nDEBUG LOG (_first 10 entries):")
    for line in debug_log[:10]:
        print(f"  {line}")
    
    print(f"\nAssignments:")
    for a in assignments[:3]:
        print(f"  {a}")
    
    print(f"\nTotal Cost: ${total_cost:.2f}")
else:
    print(f"ERROR: Expected 3 return values, got {len(result)}")
    assignments, total_cost = result
    print(f"Assignments: {len(assignments)}")
    print(f"Total Cost: ${total_cost:.2f} ")

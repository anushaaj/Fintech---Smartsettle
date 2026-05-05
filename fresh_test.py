#!/usr/bin/env python3
"""Test scheduler with fresh import"""

import subprocess
import sys

# Start fresh Python process
code = """
import sys
import os
os.chdir(r'c:\\Users\\Anushaa\\OneDrive\\Desktop\\Anushaa\\fintech')
sys.path.insert(0, os.getcwd())

import pandas as pd
import json
from scheduler import schedule_transactions

def load_transactions(file_path):
    df = pd.read_csv(file_path)
    transactions = []
    for _, row in df.iterrows():
        transactions.append({
            'tx_id': row['tx_id'],
            'amount': int(row['amount']),
            'arrival_time': int(row['arrival_time']),
            'max_delay': int(row['max_delay']),
            'priority': int(row['priority'])
        })
    return transactions

transactions = load_transactions('transactions.csv')
assignments, total_cost = schedule_transactions(transactions)

submission = {
    "assignments": assignments,
    "total_system_cost_estimate": round(total_cost, 2)
}

with open("submission.json", "w") as f:
    json.dump(submission, f, indent=2)

for a in assignments:
    if a.get('failed'):
        print(f"{a['tx_id']}: FAILED")
    else:
        print(f"{a['tx_id']}: {a['channel_id']} start={a['start_time']}")
        
print(f"\\nTotal Cost: ${total_cost:.2f}")
"""

result = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True)
print(result.stdout)
if result.stderr:
    print("STDERR:", result.stderr)
print("Return code:", result.returncode)

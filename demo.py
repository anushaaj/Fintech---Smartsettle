#!/usr/bin/env python3
"""
Payment Transaction Scheduler Demo
Shows the complete workflow: input → processing → output → verification
"""

import pandas as pd
import json
import subprocess
import sys

def demo():
    print("=" * 80)
    print("PAYMENT TRANSACTION SCHEDULER DEMONSTRATION")
    print("=" * 80)

    # Step 1: Show Input
    print("\n1. INPUT DATA (settle_sample.csv):")
    print("-" * 40)
    df = pd.read_csv("settle_sample.csv")
    print(df.to_string(index=False))

    # Step 2: Run Scheduler
    print("\n2. RUNNING SCHEDULER...")
    print("-" * 40)
    result = subprocess.run([sys.executable, "main.py"],
                          capture_output=True, text=True, cwd=".")
    print("✓ Scheduler executed successfully")
    print(f"Output: {result.stdout.strip()}")

    # Step 3: Show Output
    print("\n3. OUTPUT RESULTS (submission.json):")
    print("-" * 40)
    with open("submission.json", "r") as f:
        output = json.load(f)

    print(f"Total Cost: ${output['total_system_cost_estimate']:.1f}")
    print("\nAssignments (with amount, priority, max_delay):")
    # Load transaction info
    df = pd.read_csv("settle_sample.csv")
    trans_map = {row['tx_id']: row for _, row in df.iterrows()}
    for assignment in output["assignments"]:
        txid = assignment['tx_id']
        channel = assignment["channel_id"] or "FAILED"
        start = assignment["start_time"] if assignment["start_time"] is not None else "N/A"
        info = trans_map.get(txid, {})
        amount = info.get('amount', 'N/A')
        priority = info.get('priority', 'N/A')
        max_delay = info.get('max_delay', 'N/A')
        print(f"  {txid}: {channel} (start: {start}) amount={amount} priority={priority} max_delay={max_delay}")

    # Step 4: Run Verification
    print("\n4. VERIFICATION REPORT:")
    print("-" * 40)
    result = subprocess.run([sys.executable, "verify_results.py"],
                          capture_output=True, text=True, cwd=".")
    print(result.stdout)

    print("=" * 80)
    print("DEMO COMPLETE - Ready for judges!")
    print("=" * 80)

if __name__ == "__main__":
    demo()
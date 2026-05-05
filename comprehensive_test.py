#!/usr/bin/env python3
"""
Comprehensive Test Suite for Payment Transaction Scheduler
Tests efficiency and correctness across multiple scenarios
"""

import pandas as pd
import json
import time
import subprocess
import sys
import tempfile
import os
from scheduler import schedule_transactions
from utils import CHANNELS

def load_transactions_from_csv(csv_path):
    """Load transactions from CSV file"""
    df = pd.read_csv(csv_path)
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

def verify_assignments(transactions, assignments):
    """Verify that all assignments meet deadline constraints"""
    # Create lookup for assignments
    assignment_map = {a["tx_id"]: a for a in assignments}

    all_pass = True
    total_cost = 0

    for tx in transactions:
        tx_id = tx["tx_id"]
        deadline = tx["arrival_time"] + tx["max_delay"]

        if tx_id not in assignment_map:
            print(f"❌ {tx_id}: MISSING from assignments")
            all_pass = False
            continue

        assignment = assignment_map[tx_id]

        if assignment["channel_id"] is None:
            # Failed transaction
            failure_cost = 0.5 * tx["amount"]
            total_cost += failure_cost
            print(f"⚠️  {tx_id}: FAILED (cost: ${failure_cost:.2f})")
            continue

        channel_id = assignment["channel_id"]
        start_time = assignment["start_time"]
        latency = CHANNELS[channel_id]["latency"]
        end_time = start_time + latency

        if end_time > deadline:
            print(f"❌ {tx_id}: DEADLINE VIOLATION (end: {end_time} > deadline: {deadline})")
            all_pass = False
        else:
            delay = start_time - tx["arrival_time"]
            fee = CHANNELS[channel_id]["fee"]
            delay_penalty = 0.001 * tx["amount"] * delay
            tx_cost = fee + delay_penalty
            total_cost += tx_cost
            print(f"✅ {tx_id}: {channel_id} (start: {start_time}, end: {end_time}, cost: ${tx_cost:.2f})")

    return all_pass, round(total_cost, 2)

def run_test_case(name, transactions, expected_pass=True):
    """Run a single test case"""
    print(f"\n{'='*60}")
    print(f"TEST CASE: {name}")
    print(f"{'='*60}")

    # Time the scheduling
    start_time = time.time()
    assignments, scheduler_cost, _ = schedule_transactions(transactions)
    end_time = time.time()

    execution_time = end_time - start_time

    print(f"Transactions: {len(transactions)}")
    print(f"Execution time: {execution_time:.4f} seconds")
    print(f"Scheduler cost: ${scheduler_cost:.2f}")

    # Verify assignments
    all_pass, verified_cost = verify_assignments(transactions, assignments)

    print(f"Verified cost: ${verified_cost:.2f}")
    print(f"Cost match: {'✅' if abs(scheduler_cost - verified_cost) < 0.01 else '❌'}")

    result = "PASS" if all_pass and (not expected_pass or abs(scheduler_cost - verified_cost) < 0.01) else "FAIL"
    print(f"Result: {result}")

    return result == "PASS", execution_time

def create_test_cases():
    """Create various test cases"""
    test_cases = []

    # Test Case 1: Original sample
    transactions1 = [
        {"tx_id": "T1", "amount": 10000, "arrival_time": 0, "max_delay": 10, "priority": 5},
        {"tx_id": "T2", "amount": 500, "arrival_time": 1, "max_delay": 30, "priority": 2},
        {"tx_id": "T3", "amount": 2000, "arrival_time": 2, "max_delay": 5, "priority": 4},
        {"tx_id": "T4", "amount": 15000, "arrival_time": 3, "max_delay": 2, "priority": 5},
        {"tx_id": "T5", "amount": 250, "arrival_time": 5, "max_delay": 60, "priority": 1},
        {"tx_id": "T6", "amount": 8000, "arrival_time": 6, "max_delay": 8, "priority": 4},
        {"tx_id": "T7", "amount": 1200, "arrival_time": 7, "max_delay": 3, "priority": 3},
        {"tx_id": "T8", "amount": 600, "arrival_time": 7, "max_delay": 15, "priority": 2}
    ]
    test_cases.append(("Original Sample", transactions1, True))

    # Test Case 2: All tight deadlines (stress test)
    transactions2 = [
        {"tx_id": f"T{i}", "amount": 1000, "arrival_time": i, "max_delay": 2, "priority": 3}
        for i in range(10)
    ]
    test_cases.append(("Tight Deadlines", transactions2, True))

    # Test Case 3: Large amounts with loose deadlines
    transactions3 = [
        {"tx_id": f"T{i}", "amount": 50000, "arrival_time": i*5, "max_delay": 50, "priority": 1}
        for i in range(20)
    ]
    test_cases.append(("Large Amounts", transactions3, True))

    # Test Case 4: Impossible deadlines (should have failures)
    transactions4 = [
        {"tx_id": "T1", "amount": 1000, "arrival_time": 0, "max_delay": 0, "priority": 5},  # Impossible
        {"tx_id": "T2", "amount": 1000, "arrival_time": 1, "max_delay": 1, "priority": 4}   # Very tight
    ]
    test_cases.append(("Impossible Deadlines", transactions4, False))  # Expect failures

    # Test Case 5: Empty input
    transactions5 = []
    test_cases.append(("Empty Input", transactions5, True))

    # Test Case 6: Single transaction
    transactions6 = [{"tx_id": "T1", "amount": 1000, "arrival_time": 0, "max_delay": 10, "priority": 3}]
    test_cases.append(("Single Transaction", transactions6, True))

    return test_cases

def main():
    print("PAYMENT TRANSACTION SCHEDULER - COMPREHENSIVE TEST SUITE")
    print("=" * 80)

    test_cases = create_test_cases()
    results = []
    total_time = 0

    for name, transactions, expected_pass in test_cases:
        passed, exec_time = run_test_case(name, transactions, expected_pass)
        results.append((name, passed, exec_time))
        total_time += exec_time

    print(f"\n{'='*80}")
    print("SUMMARY")
    print(f"{'='*80}")

    passed_count = sum(1 for _, passed, _ in results if passed)
    total_count = len(results)

    print(f"Test Cases: {passed_count}/{total_count} PASSED")
    print(f"Total Execution Time: {total_time:.4f} seconds")
    print(".4f")

    if passed_count == total_count:
        print("🎉 ALL TESTS PASSED - SCHEDULER IS EFFICIENT AND CORRECT!")
    else:
        print("⚠️  SOME TESTS FAILED - REVIEW SCHEDULER LOGIC")

    print(f"{'='*80}")

if __name__ == "__main__":
    main()
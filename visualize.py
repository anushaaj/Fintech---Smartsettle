#!/usr/bin/env python3
"""
Visualize Scheduler Output
Displays transaction assignments in a clear table format
"""

import json
from tabulate import tabulate

def visualize_output():
    # Load the submission results
    with open("submission.json", "r") as f:
        data = json.load(f)

    print("=" * 80)
    print("PAYMENT TRANSACTION SCHEDULER RESULTS")
    print("=" * 80)

    # Prepare table data
    table_data = []
    channel_names = {
        "Channel_F": "FAST",
        "Channel_S": "STANDARD",
        "Channel_B": "BULK"
    }

    for assignment in data["assignments"]:
        tx_id = assignment["tx_id"]
        channel_id = assignment["channel_id"]
        start_time = assignment["start_time"]

        if channel_id:
            channel_name = channel_names.get(channel_id, channel_id)
        else:
            channel_name = "FAILED"
            start_time = "N/A"

        table_data.append([tx_id, channel_name, start_time])

    # Sort by transaction ID for consistent display
    table_data.sort(key=lambda x: x[0])

    # Print table
    headers = ["Transaction", "Channel", "Start Time"]
    print("\nTRANSACTION ASSIGNMENTS:")
    print(tabulate(table_data, headers=headers, tablefmt="grid"))

    # Summary statistics
    total_cost = data["total_system_cost_estimate"]
    total_tx = len(data["assignments"])
    failed_tx = sum(1 for a in data["assignments"] if not a["channel_id"])
    success_rate = ((total_tx - failed_tx) / total_tx) * 100 if total_tx > 0 else 0

    print(f"\nSUMMARY:")
    print(f"  Total Transactions: {total_tx}")
    print(f"  Successful Assignments: {total_tx - failed_tx}")
    print(f"  Failed Transactions: {failed_tx}")
    print(f"  Success Rate: {success_rate:.1f}%")
    print(f"  Total System Cost: ${total_cost:.2f}")

    # Channel utilization
    channel_counts = {}
    for assignment in data["assignments"]:
        channel = assignment["channel_id"]
        if channel:
            channel_name = channel_names.get(channel, channel)
            channel_counts[channel_name] = channel_counts.get(channel_name, 0) + 1

    print(f"\nCHANNEL UTILIZATION:")
    for channel, count in sorted(channel_counts.items()):
        print(f"  {channel}: {count} transactions")

    print("\n" + "=" * 80)

if __name__ == "__main__":
    visualize_output()
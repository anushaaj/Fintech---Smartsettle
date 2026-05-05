#!/usr/bin/env python3
"""
Format scheduler output as a nice table
"""

import json

def format_output():
    # Channel name mapping
    channel_names = {
        "Channel_F": "FAST",
        "Channel_S": "STANDARD",
        "Channel_B": "BULK"
    }

    # Load results
    with open("submission.json", "r") as f:
        data = json.load(f)

    print("## Payment Transaction Scheduler Results")
    print()
    print(f"**Total System Cost: ${data['total_system_cost_estimate']:.1f}**")
    print()

    # Table header
    print("| Transaction | Channel  | Start |")
    print("| ----------- | -------- | ----- |")

    # Table rows
    for assignment in data["assignments"]:
        tx_id = assignment["tx_id"]
        channel_id = assignment["channel_id"]
        start_time = assignment["start_time"]

        if channel_id:
            channel_name = channel_names.get(channel_id, channel_id)
        else:
            channel_name = "FAILED"

        start_str = str(start_time) if start_time is not None else "N/A"

        print(f"| {tx_id:<11} | {channel_name:<8} | {start_str:<5} |")

    print()
    print("### Channel Details")
    print("- **FAST**: $5 fee, 1 unit latency, capacity 2")
    print("- **STANDARD**: $1 fee, 3 unit latency, capacity 4")
    print("- **BULK**: $0.20 fee, 10 unit latency, capacity 10")

if __name__ == "__main__":
    format_output()
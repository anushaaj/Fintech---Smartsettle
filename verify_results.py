import json
import pandas as pd

# Load the submission results
with open("submission.json", "r") as f:
    submission = json.load(f)

# Load the transactions
df = pd.read_csv("transactions.csv")

# Channel configurations
channels = {
    "Channel_F": {"name": "FAST", "latency": 1},
    "Channel_S": {"name": "STANDARD", "latency": 3},
    "Channel_B": {"name": "BULK", "latency": 10}
}

print("=" * 80)
print("VERIFICATION REPORT")
print("=" * 80)

# Create a mapping of assignments by tx_id
assignments_map = {a["tx_id"]: a for a in submission["assignments"]}

all_valid = True

for _, row in df.iterrows():
    tx_id = row["tx_id"]
    amount = row["amount"]
    arrival_time = row["arrival_time"]
    max_delay = row["max_delay"]
    deadline = arrival_time + max_delay
    
    if tx_id in assignments_map:
        assignment = assignments_map[tx_id]
        channel_id = assignment["channel_id"]
        start_time = assignment["start_time"]
        
        if channel_id:
            latency = channels[channel_id]["latency"]
            end_time = start_time + latency
            meets_deadline = end_time <= deadline
            
            status = "✓ PASS" if meets_deadline else "✗ FAIL"
            print(f"\n{tx_id}: Arrival={arrival_time}, Deadline={deadline}")
            print(f"    Assigned to: {channel_id} (latency={latency})")
            print(f"    Start={start_time}, End={end_time}")
            print(f"    {status}")
            
            if not meets_deadline:
                all_valid = False
        else:
            print(f"\n{tx_id}: ✗ FAILED (not assigned to any channel)")
            all_valid = False
    else:
        print(f"\n{tx_id}: ✗ MISSING from submission")
        all_valid = False

print("\n" + "=" * 80)
if all_valid:
    print("RESULT: ✓ ALL TRANSACTIONS PASS CONSTRAINTS")
else:
    print("RESULT: ✗ SOME TRANSACTIONS VIOLATE CONSTRAINTS")
print("=" * 80)
print(f"\nTotal Cost: ${submission['total_system_cost_estimate']:.2f}")

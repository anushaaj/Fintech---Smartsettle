import heapq
import pandas as pd
from utils import CHANNELS, compute_delay_penalty, compute_failure_penalty

class ChannelState:
    def __init__(self, channel_id, config):
        self.channel_id = channel_id
        self.latency = config["latency"]
        self.capacity = config["capacity"]
        self.fee = config["fee"]
        self.heap = []

    def earliest_available_time(self, arrival):
        while self.heap and self.heap[0] <= arrival:
            heapq.heappop(self.heap)
        if len(self.heap) < self.capacity:
            return arrival
        return self.heap[0]

    def schedule(self, start_time):
        end_time = start_time + self.latency
        heapq.heappush(self.heap, end_time)

# Load transactions
df = pd.read_csv("transactions.csv")
transactions = []
for _, row in df.iterrows():
    transactions.append({
        "tx_id": row["tx_id"],
        "amount": int(row["amount"]),
        "arrival_time": int(row["arrival_time"]),
        "max_delay": int(row["max_delay"]),
        "priority": int(row["priority"])
    })

# Sort transactions
transactions.sort(key=lambda x: (x["arrival_time"] + x["max_delay"], -x["amount"]))

channels = {cid: ChannelState(cid, cfg) for cid, cfg in CHANNELS.items()}

# Process T4 (first in sorted order)
tx = transactions[0]
print(f"Processing {tx['tx_id']}: arrival={tx['arrival_time']}, deadline={tx['arrival_time']+tx['max_delay']}\n")

best_option = None
best_cost = float("inf")

for cid, channel in channels.items():
    start = channel.earliest_available_time(tx["arrival_time"])
    deadline = tx["arrival_time"] + tx["max_delay"]
    
    print(f"{cid} ({CHANNELS[cid]['name']}):")
    print(f"  Earliest start: {start}, Latency: {channel.latency}, End: {start + channel.latency}")
    
    if start + channel.latency > deadline:
        print(f"  SKIPPED: end time {start + channel.latency} > deadline {deadline}")
        continue
    
    delay = start - tx["arrival_time"]
    cost = channel.fee + compute_delay_penalty(tx["amount"], delay)
    print(f"  Viable! Cost: ${cost:.2f} (fee=${channel.fee} + delay_penalty=${compute_delay_penalty(tx['amount'], delay):.2f})")
    
    if cost < best_cost:
        best_cost = cost
        best_option = (cid, start)
        print(f"  -> New best option!")
    print()

if best_option:
    print(f"Selected: {best_option[0]} starting at {best_option[1]}")
else:
    print("No valid channel found - transaction fails!")

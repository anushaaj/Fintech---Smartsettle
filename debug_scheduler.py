import heapq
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

# Test with T4
channels = {cid: ChannelState(cid, cfg) for cid, cfg in CHANNELS.items()}

tx = {"tx_id": "T4", "amount": 15000, "arrival_time": 3, "max_delay": 2}
deadline = tx["arrival_time"] + tx["max_delay"]  # 5

print(f"T4: arrival=3, deadline=5")
print(f"CHANNELS: {CHANNELS}\n")

for cid, channel in channels.items():
    start = channel.earliest_available_time(tx["arrival_time"])
    latency = channel.latency
    can_complete = start + latency <= deadline
    print(f"{cid} ({CHANNELS[cid]['name']}, latency={latency}):")
    print(f"  Earliest start: {start}")
    print(f"  End time: {start + latency}")
    print(f"  Can meet deadline ({deadline})? {can_complete}")

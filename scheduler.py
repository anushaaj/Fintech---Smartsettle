
import heapq
from utils import CHANNELS, compute_delay_penalty, compute_failure_penalty


class ChannelState:
    def __init__(self, channel_id, config):
        self.channel_id = channel_id
        self.latency = config["latency"]
        self.capacity = config["capacity"]
        self.fee = config["fee"]
        self.heap = []  # min heap of end_times

    def earliest_available_time(self, arrival):
        while self.heap and self.heap[0] <= arrival:
            heapq.heappop(self.heap)

        if len(self.heap) < self.capacity:
            return arrival
        return self.heap[0]

    def schedule(self, start_time):
        end_time = start_time + self.latency
        heapq.heappush(self.heap, end_time)


def schedule_transactions(transactions):

    channels = {
        cid: ChannelState(cid, cfg)
        for cid, cfg in CHANNELS.items()
    }

    assignments = []
    total_cost = 0
    debug_log = []

    transactions.sort(
        key=lambda x: (x["arrival_time"] + x["max_delay"], -x["amount"])
    )

    for tx in transactions:

        best_option = None
        best_cost = float("inf")
        
        debug_log.append(f"TX {tx['tx_id']} arrival={tx['arrival_time']} deadline={tx['arrival_time']+tx['max_delay']}")

        for cid, channel in channels.items():

            start = channel.earliest_available_time(tx["arrival_time"])

            deadline = tx["arrival_time"] + tx["max_delay"]

            # Check if transaction can complete by deadline (start + latency <= deadline)
            if start + channel.latency > deadline:
                debug_log.append(f"  {cid}: SKIP (start+latency {start+channel.latency} > deadline {deadline})")
                continue

            delay = start - tx["arrival_time"]

            cost = channel.fee + compute_delay_penalty(tx["amount"], delay)
            debug_log.append(f"  {cid}: VIABLE cost={cost}")

            if cost < best_cost:
                best_cost = cost
                best_option = (cid, start)
                debug_log.append(f"    -> NEW BEST")

        if best_option is None:
            assignments.append({
                "tx_id": tx["tx_id"],
                "channel_id": None,
                "start_time": None,
                "failed": True
            })

            total_cost += compute_failure_penalty(tx["amount"])

        else:
            cid, start = best_option

            channels[cid].schedule(start)

            assignments.append({
                "tx_id": tx["tx_id"],
                "channel_id": cid,
                "start_time": start
            })

            delay = start - tx["arrival_time"]
            total_cost += CHANNELS[cid]["fee"] + compute_delay_penalty(
                tx["amount"], delay
            )


    # sanity checks for judge requirements
    assert len(assignments) == len(transactions), "mismatch between input and assignments"
    ids = [a['tx_id'] for a in assignments]
    assert len(ids) == len(set(ids)), "duplicate tx_id found in assignments"

    return assignments, total_cost, debug_log
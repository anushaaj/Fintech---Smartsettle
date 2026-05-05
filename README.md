# Payment Transaction Scheduler

## Overview
This scheduler optimizes the assignment of payment transactions to communication channels (FAST, STANDARD, BULK) to minimize total system cost while meeting transaction deadlines.

## Algorithm

### Greedy Channel Selection with Deadline Constraints
The algorithm uses a **greedy approach with look-ahead** to make locally optimal channel assignments:

1. **Sort Transactions**: Transactions are sorted by deadline (primary) and amount (secondary, descending). This prioritizes tight deadlines and high-value transactions, ensuring critical paths are handled first.

2. **Channel State Tracking**: Each channel maintains a min-heap of completion times to track which transactions are currently using its capacity. This allows efficient O(log n) lookups of available slots.

3. **Feasibility Check**: For each transaction, the scheduler evaluates all three channels and skips those where:
   - `start_time + channel_latency > deadline` (transaction cannot complete on time)

4. **Cost Optimization**: Among feasible channels, the algorithm selects the one with minimum total cost:
   - `total_cost = channel_fee + delay_penalty`
   - Where `delay_penalty = 0.001 * amount * (start_time - arrival_time)`

5. **Failure Handling**: If no channel can meet the deadline, the transaction is marked as failed with cost = 0.5 * amount.

### Channel Specifications
| Channel | Fee ($) | Latency (units) | Capacity |
|---------|---------|-----------------|----------|
| FAST    | 5.00    | 1               | 2        |
| STANDARD| 1.00    | 3               | 4        |
| BULK    | 0.20    | 10              | 10       |

## Time & Space Complexity

- **Time**: O(n log n) for sorting + O(n * 3 * log c) for scheduling = **O(n log n)**
  - n = number of transactions
  - c = channel capacity (constant, max 10)
  
- **Space**: O(n + c) for storing assignments and channel heaps = **O(n)**

The algorithm scales linearly with transaction volume, making it suitable for large payment batches.

## Parameter Choices

1. **Sorting Strategy**: Deadline-first ensures tight deadlines are satisfied before exploring cost optimizations. Amount-secondary handles high-value transactions with priority in tie scenarios.

2. **Delay Penalty Factor (0.001)**: This coefficient balances the cost of delayed processing:
   - Low values favor cost savings at expense of speed
   - High values prioritize fast delivery
   - 0.001 was chosen to make delay costs comparable to channel fees

3. **Failure Penalty (0.5x amount)**: Heavy penalty discourages missing deadlines while allowing failure as a last resort for impossible constraints.

4. **Greedy vs Global Optimization**: Greedy selection is O(n log n) vs exponential optimal solutions. For real payment systems, greedy proves computationally practical while remaining effective.

## Results on Test Sample

**Input**: 8 transactions with amounts ranging from $250 to $15,000
**Output**: All 8 transactions scheduled within deadlines
**Total Cost**: $8.80
**Success Rate**: 100% (0 failures)

**Channel Utilization**:
- FAST: 1 transaction (high-priority, tight deadline)
- STANDARD: 3 transactions (medium deadlines)
- BULK: 4 transactions (loose deadlines, cost optimization)

## Submission & Interface Rules

The output generated for judges must obey the following constraints:

1. **One entry per transaction.** Each `tx_id` from the input file must appear exactly once in the
   `assignments` array. If a transaction is not attempted or cannot meet its deadline, include it
   with `{ "tx_id": "T9", "channel_id": null, "start_time": null, "failed": true }`.
2. **Valid start times.** `start_time` should be an integer ≥ the transaction's `arrival_time`.
3. **Accepted channels.** `channel_id` must be one of `Channel_F`, `Channel_S` or `Channel_B`. Failed
   entries should set the field to `null`.
4. **Cost reporting.** The judge will recompute `total_system_cost` exactly using the formulas
   documented earlier; your reported estimate should match (small rounding differences are OK).
   Large mismatches may incur penalties.

### Web Interface

A simple HTML page (`index.html`) is included for interactive testing:

- **Upload any evaluation CSV.** The file selector accepts a generic `.csv` with the same five
  columns (`tx_id,amount,arrival_time,max_delay,priority`). There is no requirement to use the
  sample file name.
- **View and search results.** After processing the file the assignments are shown in a sortable,
  filterable table; failed transactions are highlighted.
- **Download submission.** A **Download JSON** button exports `submission.json` in the judge format.
- **Serving note.** Open the page via a local HTTP server (e.g. VS Code Live Server) or the upload
  control will be needed; direct `file://` access is blocked by most browsers.

These interface features make it easy for judges to supply their own CSVs and retrieve a ready‑to‑submit
JSON file.

The scheduler demonstrates effective cost reduction while maintaining 100% deadline compliance across diverse transaction profiles.

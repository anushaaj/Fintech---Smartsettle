CHANNELS = {
    "Channel_F": {
        "name": "FAST",
        "fee": 5.0,
        "latency": 1,
        "capacity": 2
    },
    "Channel_S": {
        "name": "STANDARD",
        "fee": 1.0,
        "latency": 3,
        "capacity": 4
    },
    "Channel_B": {
        "name": "BULK",
        "fee": 0.20,
        "latency": 10,
        "capacity": 10
    }
}

PENALTY_FACTOR = 0.001
FAILURE_FACTOR = 0.5


def compute_delay_penalty(amount, delay):
    return PENALTY_FACTOR * amount * delay


def compute_failure_penalty(amount):
    return FAILURE_FACTOR * amount
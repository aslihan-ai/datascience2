import random

CRASH_PROBABILITY = 0.045

def simulate_crashes(days):
    crashes = 0

    for _ in range(days):
        if random.random() < CRASH_PROBABILITY:
            crashes += 1

    return crashes / days
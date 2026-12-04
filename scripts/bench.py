"""Measure p50/p99 latency of the predict endpoint against the SLO.

Usage: python -m scripts.bench [-n REQUESTS]
Exits non-zero if p99 is over the SLO.
"""

import argparse
import math
import statistics
import sys
import time

from fastapi.testclient import TestClient

from app.main import app

ENDPOINT = "/v1/models/sentiment/predict"
P99_SLO_MS = 500


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("-n", "--requests", type=int, default=20)
    args = parser.parse_args()

    timings = []
    with TestClient(app) as client:
        for _ in range(args.requests):
            start = time.perf_counter()
            client.post(ENDPOINT, json={"text": "great product, fast shipping"}).raise_for_status()
            timings.append((time.perf_counter() - start) * 1000)

    timings.sort()
    p50 = statistics.median(timings)
    p99 = timings[math.ceil(0.99 * len(timings)) - 1]
    ok = p99 < P99_SLO_MS
    print(
        f"requests={len(timings)} p50={p50:.1f}ms p99={p99:.1f}ms "
        f"slo=p99<{P99_SLO_MS}ms {'PASS' if ok else 'FAIL'}"
    )
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())

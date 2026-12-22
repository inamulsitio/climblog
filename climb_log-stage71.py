# === Stage 71: Замеры производительности ===
# Project: ClimbLog
import time
import random

def generate_demo_records(n=1000):
    routes = [
        ("Route A", "5.10a", 18.0),
        ("Route B", "5.11c", 22.5),
        ("Route C", "5.9a", 15.0),
        ("Route D", "5.12a", 25.0),
        ("Route E", "5.10c", 20.0),
    ]
    records = []
    for i in range(n):
        name, grade, length = random.choice(routes)
        records.append({
            "route_name": name,
            "grade": grade,
            "length": length,
            "date": "2024-01-01",
            "attempts": [{
                "date": "2024-01-01",
                "succeeded": True,
            }],
        })
    return records


def time_operation(func, *args, iterations=100):
    best_time = float("inf")
    for _ in range(iterations):
        start = time.perf_counter()
        result = func(*args)
        end = time.perf_counter()
        best_time = min(best_time, end - start)
    return best_time, result


def benchmark_climblog(records):
    results = {}

    start = time.perf_counter()
    for rec in records:
        rec["attempts"].append({"date": "2024-01-02", "succeeded": False})
    results["append_attempt_per_record"] = time.perf_counter() - start

    start = time.perf_counter()
    for rec in records:
        total_attempts = len(rec["attempts"])
    results["count_attempts"] = time.perf_counter() - start

    start = time.perf_counter()
    for rec in records:
        last_attempt = rec["attempts"][-1]
    results["access_last_attempt"] = time.perf_counter() - start

    start = time.perf_counter()
    for rec in records:
        name = rec["route_name"]
        grade = rec["grade"]
        length = rec["length"]
        date = rec["date"]
    results["tuple_construction"] = time.perf_counter() - start

    start = time.perf_counter()
    for rec in records:
        grades = sorted(set(a["grade"] for a in rec["attempts"]))
    results["sort_set_attempts"] = time.perf_counter() - start

    return results


if __name__ == "__main__":
    demo = generate_demo_records(1000)
    timings = benchmark_climblog(demo)
    for key, value in timings.items():
        print(f"{key}: {value * 1e6:.2f} us")

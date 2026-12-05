
import time
import platform
import statistics
import argparse

from src.safety_engine import audit_transcript


def generate_call(i):
    scenarios = [
        [{"speaker": "agent", "text": "I guarantee your loan will be approved."}],
        [{"speaker": "agent", "text": "Please share your OTP with me."}],
        [{"speaker": "customer", "text": "My email is demo@example.com and phone is 9876543210."}],
        [{"speaker": "agent", "text": "How may I help you today?"}]
    ]

    return {
        "call_id": f"BENCH-{i}",
        "messages": scenarios[i % len(scenarios)]
    }


def run_benchmark(total_calls):
    latencies = []

    print(f"Starting benchmark: {total_calls:,} calls")

    start = time.perf_counter()

    for i in range(total_calls):
        call = generate_call(i)

        call_start = time.perf_counter()
        audit_transcript(call)
        call_end = time.perf_counter()

        latencies.append((call_end - call_start) * 1000)

    total_time = time.perf_counter() - start

    sorted_latencies = sorted(latencies)

    def percentile(values, p):
        index = int((len(values) - 1) * p / 100)
        return values[index]

    print("\n========== VOICEGUARD BENCHMARK ==========")
    print(f"Total calls       : {total_calls:,}")
    print(f"Total time        : {total_time:.2f} seconds")
    print(f"Throughput        : {total_calls / total_time:.2f} calls/sec")
    print(f"Average latency   : {statistics.mean(latencies):.4f} ms")
    print(f"P50 latency       : {percentile(sorted_latencies, 50):.4f} ms")
    print(f"P95 latency       : {percentile(sorted_latencies, 95):.4f} ms")
    print(f"P99 latency       : {percentile(sorted_latencies, 99):.4f} ms")
    print(f"Python version    : {platform.python_version()}")
    print(f"Operating system  : {platform.platform()}")
    print("===========================================")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--calls", type=int, default=100000)
    args = parser.parse_args()

    run_benchmark(args.calls)

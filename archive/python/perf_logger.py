import time
import sys
from ram_bench import monitor_list_bloat
def profile_run():
    start_time = time.time()
    monitor_list_bloat()
    end_time = time.time()
    print(f"\n--- PERFORMANCE METRICS ---")
    print(f"\nStart Time = {start_time:.4f}")
    print(f"\nEnd Time = {end_time:.4f}")
    print(f"Execution Latency: {end_time - start_time:.4f} seconds")
if __name__ == "__main__": profile_run()

import time
import random
import string
import matplotlib.pyplot as plt

def generate_random_string(length=8):
    return ''.join(random.choices(string.ascii_lowercase, k=length))

# Benchmark insertion latency step-by-step to catch O(N) resize spikes
num_elements = 500
test_keys = [generate_random_string() for _ in range(num_elements)]
test_vals = [random.randint(1, 10000) for _ in range(num_elements)]

# Initialize custom HashTable with small capacity to force frequent resizes
custom_table = HashTable(capacity=8, alpha=0.5)
insertion_times = []
resize_points = []

current_capacity = custom_table.capacity

for i, (k, v) in enumerate(zip(test_keys, test_vals)):
    start_time = time.perf_counter_ns()  # Nanoseconds for microsecond resolution
    custom_table.insert(k, v)
    end_time = time.perf_counter_ns()

    elapsed_us = (end_time - start_time) / 1000.0  # Convert to microseconds
    insertion_times.append(elapsed_us)

    # Check if a resize just occurred
    if custom_table.capacity > current_capacity:
        resize_points.append((i, elapsed_us, custom_table.capacity))
        current_capacity = custom_table.capacity

# Plotting individual insertion latency and marking resize triggers
plt.figure(figsize=(12, 6))
plt.plot(range(num_elements), insertion_times, label='Single Insertion Time', color='darkorange', alpha=0.7)

# Highlight resize events
for idx, val, new_cap in resize_points:
    plt.scatter(idx, val, color='red', s=100, zorder=5, label=f'Resize Event (New Cap: {new_cap})' if idx == resize_points[0][0] else "")
    plt.annotate(f'Cap: {new_cap}', (idx, val), textcoords="offset points", xytext=(10,10), ha='center', fontweight='bold', color='red')

plt.title('Insertion Profile: Catching Amortized O(1) vs. O(N) Resize Spikes')
plt.xlabel('Insertion Index (Time Progression)')
plt.ylabel('Insertion Overhead (Microseconds)')
plt.grid(True, linestyle='--', alpha=0.5)
plt.legend()
plt.show()

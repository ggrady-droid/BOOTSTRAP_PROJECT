import time
import random
import string
import matplotlib.pyplot as plt

def generate_random_string(length=8):
    return ''.join(random.choices(string.ascii_lowercase, k=length))

# Benchmarking Configuration
dataset_sizes = [10, 50, 100, 200, 400, 600, 800, 1000]
custom_table_times = []
built_in_dict_times = []

for size in dataset_sizes:
    # Generate test keys and values
    test_keys = [generate_random_string() for _ in range(size)]
    test_vals = [random.randint(1, 10000) for _ in range(size)]

    # Setup structures
    custom_hash_table = HashTable(capacity=size*2, alpha=0.75)
    python_builtin_dict = {}

    # Populate data
    for k, v in zip(test_keys, test_vals):
        custom_hash_table.insert(k, v)
        python_builtin_dict[k] = v

    # 1. Benchmark Custom HashTable Searches
    start_time = time.perf_counter()
    for key in test_keys:
        _ = custom_hash_table.search(key)
    end_time = time.perf_counter()
    custom_table_times.append((end_time - start_time) * 1000)  # milliseconds

    # 2. Benchmark Python Built-In dict Searches
    start_time = time.perf_counter()
    for key in test_keys:
        _ = python_builtin_dict[key]
    end_time = time.perf_counter()
    built_in_dict_times.append((end_time - start_time) * 1000)  # milliseconds

# Plotting empirical Big-O Performance Curves
plt.figure(figsize=(10, 6))
plt.plot(dataset_sizes, custom_table_times, label='Custom Linear Probing HashTable', marker='o', color='crimson')
plt.plot(dataset_sizes, built_in_dict_times, label='Python Built-In dict (C-optimized)', marker='s', color='navy')
plt.title('Lookup Performance & Scaling Complexity (O(1) Average)')
plt.xlabel('Dataset Size (Number of Elements)')
plt.ylabel('Total Search Time (milliseconds)')
plt.grid(True, linestyle='--', alpha=0.6)
plt.legend()
plt.show()

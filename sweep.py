import subprocess
import re

def get_metrics(config_file, injection_rate, latency_val):
    # Construct the command with overrides
    cmd = f"./src/booksim {config_file} injection_rate={injection_rate} global_link_latency={latency_val}"
    
    process = subprocess.run(cmd.split(), capture_output=True, text=True)
    output = process.stdout

    # Extract metrics using Regex
    # Looking for: "Packet latency average = 188.22"
    lat_match = re.search(r"Packet latency average = ([\d\.]+)", output)
    # Looking for: "Accepted packet rate average = 0.199"
    thr_match = re.search(r"Accepted packet rate average = ([\d\.]+)", output)
    
    avg_latency = float(lat_match.group(1)) if lat_match else None
    avg_throughput = float(thr_match.group(1)) if thr_match else None
    
    return avg_latency, avg_throughput

import numpy as np

# Define injection rates: 0.02, 0.04, ... up to 0.5
loads = np.arange(0.05, 0.6, 0.1)

results = {"optical": [], "copper": []}

for load in loads:
    print("Load: ", load)
    # Run Optical test (5 cycle latency)
    opt_lat, opt_thr = get_metrics("./runfiles/dragonflyopticalconfig", load, 5)
    results["optical"].append((opt_thr, opt_lat))
    
    # Run Copper test (100 cycle latency)
    cop_lat, cop_thr = get_metrics("./runfiles/dragonflyopticalconfig", load, 100)
    results["copper"].append((cop_thr, cop_lat))

def find_saturation(data):
    # data is a list of (throughput, latency)
    max_stable_throughput = 0
    for throughput, latency in data:
        if latency < 500: # Threshold for stability
            max_stable_throughput = max(max_stable_throughput, throughput)
        else:
            break # Once it hits 500, we've saturated
    return max_stable_throughput

opt_sat = find_saturation(results["optical"])
cop_sat = find_saturation(results["copper"])

print(f"Optical Saturation: {opt_sat}")
print(f"Copper Saturation: {cop_sat}")

import matplotlib.pyplot as plt

# Plot Optical
opt_thrs, opt_lats = zip(*results["optical"])
plt.plot(opt_thrs, opt_lats, label='Ayar Optical (5c)', marker='o')

# Plot Copper
cop_thrs, cop_lats = zip(*results["copper"])
plt.plot(cop_thrs, cop_lats, label='Standard Copper (100c)', marker='x')

plt.yscale('log') # Use log scale for Y to see the knee clearly
plt.axhline(y=500, color='r', linestyle='--', label='Saturation Threshold')
plt.xlabel('Accepted Throughput (flits/cycle)')
plt.ylabel('Average Latency (Cycles)')
plt.legend()
plt.savefig('interconnect_comparison.png')
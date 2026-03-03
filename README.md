# Modeling Optical Interconnect Performance in Dragonfly Networks

This project evaluates the performance benefits of **In-Package Optical I/O** (modeled after Ayar Labs' TeraPHY™) against traditional copper interconnects using cycle-accurate simulations in **BookSim2**.

## Key Results
* **11.5% Throughput Increase:** Optical links (5-cycle latency) extended the network saturation point from **0.39** to **0.43** flits/cycle compared to copper (100-cycle latency).
* **Latency Reduction:** Demonstrated a significant reduction in average packet latency, particularly under high-radix configurations where global hop counts are minimized.

## Implementation
### C++ Simulator Modifications
* Modified `dragonfly.cpp` to support configurable `global_link_latency` parameters.
* Registered new integer fields in `booksim_config.cpp` to allow seamless experimentation via `.cfg` files.

### Python Automation
* Developed `sweep.py` to automate the simulation pipeline, sweeping injection rates from **0.02 to 0.5** to identify the "knee" of the latency-throughput curve.

## Performance Comparison
| Interconnect Type | Global Latency | Saturation Throughput |
| :--- | :--- | :--- |
| **Standard Copper** | 100 Cycles | 0.391 |
| **Ayar Optical** | **5 Cycles** | **0.436** |

<img width="640" height="480" alt="interconnect_comparison" src="https://github.com/user-attachments/assets/65543637-eda3-45ad-b0c6-cef6697a58e5" />

import timeit
from pathlib import Path
import five_list_coloring as five_list_coloring
import old_versions.five_list_coloring_v1 as five_list_coloring_v1
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.ticker import ScalarFormatter
import argparse
import json

root = Path(__file__).resolve().parent
stats_file = root / "stats_results.json"

input_dir = root / "inputs" / "gen"

input_files = {
    500: ["tri_500_a", "tri_500_b", "tri_500_c"],
    1000: ["tri_1000_a", "tri_1000_b", "tri_1000_c"],
    5000: ["tri_5000_a", "tri_5000_b", "tri_5000_c"],
    10_000: ["tri_10_000_a", "tri_10_000_b", "tri_10_000_c"],
    50_000: ["tri_50_000_a", "tri_50_000_b", "tri_50_000_c"],
    100_000: ["tri_100_000_a", "tri_100_000_b", "tri_100_000_c"],
}

parser = argparse.ArgumentParser()
parser.add_argument("--rerun", action="store_true")

args = parser.parse_args()

if stats_file.exists() and not args.rerun:
    data = json.loads(stats_file.read_text())
    sizes = data["sizes"]
    times = data["times"]
    depths = data["depths"]
    v1_times = data["v1_times"]
else:
    sizes = []
    times = []
    v1_times = []
    depths = []

    for size, files in input_files.items():
        ts = []
        v1_ts = []
        ds = []
        for file in files: 
            data = (input_dir / file).read_text()

            # according to official docs, you should use min of vector: https://docs.python.org/3/library/timeit.html#python-interface
            t = min(timeit.repeat(
                    lambda: five_list_coloring.run(data),
                    number=1,
                    repeat=5
                    ))
            ts.append(t*1000) # turn from seconds to milliseconds

            # get max recursion depth 
            _, depth = five_list_coloring.run(data)
            ds.append(depth)

            if size <= 10000:
                # v1 of five_list_coloring
                v1_t = min(timeit.repeat(
                        lambda: five_list_coloring_v1.run(data),
                        number=1,
                        repeat=3
                        ))
                v1_ts.append(v1_t*1000)
            
        
        sizes.append(size)
        times.append(float(np.median(ts)))
        depths.append(int(np.max(ds)))
        
        if size <= 10000: 
            v1_times.append(float(np.median(v1_ts)))
        

    stats_file.write_text(json.dumps({
        "sizes": sizes,
        "times": times,
        "v1_times": v1_times,
        "depths": depths,
    }))

fig1, ax1 = plt.subplots()

ax1.plot(sizes[:4], v1_times, "r-o", label="Version 1")
ax1.plot(sizes, times, "b-o", label="Current version")
ax1.set_xlabel("# of vertices in graph")
ax1.set_ylabel("Milliseconds")
ax1.set_yscale("log")
ax1.set_xscale("log")
# ax1.xaxis.set_major_formatter(ScalarFormatter())
# ax1.set_xticks(sizes)
ax1.legend()
ax1.set_title("Running time for different versions of implementation")

fig2, ax2 = plt.subplots()
ax2.plot(sizes, depths, "g-s", label="Max recursion depth for current version")
ax2.set_ylabel("Maximum recursion depth")
ax2.set_xlabel("# of vertices in graph")
ax2.set_title("Maximum recursion depth reached for current implementation")

plt.show()

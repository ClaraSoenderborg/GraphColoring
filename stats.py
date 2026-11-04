import timeit
from pathlib import Path
import five_list_coloring
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.ticker import ScalarFormatter
import argparse
import json

root = Path(__file__).resolve().parent
stats_file = root / "stats_results.json"

script = root / "five_list_coloring.py"
input_dir = root / "inputs" / "gen"

input_files = {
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
else:
    sizes = []
    times = []
    depths = []

    for size, files in input_files.items():
        ts = []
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

            _, depth = five_list_coloring.run(data)
            ds.append(depth)
            
        
        sizes.append(size)
        times.append(float(np.median(ts)))
        depths.append(int(np.max(ds)))

    stats_file.write_text(json.dumps({
        "sizes": sizes,
        "times": times,
        "depths": depths,
    }))

fig, ax = plt.subplots()

ax.plot(sizes, times, "b-o")
ax.set_xlabel("# of vertices in graph")
ax.set_ylabel("Milliseconds", color='b')
ax.tick_params(axis='y', labelcolor='b')
# ax.set_xscale("log")
# ax.xaxis.set_major_formatter(ScalarFormatter())
ax.set_xticks(sizes)

ax2 = ax.twinx()
ax2.plot(sizes, depths, "r--s", alpha=0.7)
ax2.set_ylabel("Maximum recursion depth", color="r")
ax2.tick_params(axis="y", labelcolor="r")

plt.title("Time and recursion depth over graph size")
plt.show()

import timeit
from pathlib import Path
import five_list_coloring
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.ticker import ScalarFormatter

root = Path(__file__).resolve().parent
script = root / "five_list_coloring.py"
input_dir = root / "inputs" / "gen"

input_files = {
    100: ["tri_100_a", "tri_100_b", "tri_100_c"],
    1000: ["tri_1000_a", "tri_1000_b", "tri_1000_c"],
    10000: ["tri_10000_a", "tri_10000_b", "tri_10000_c"],
    50000: ["tri_50000_a", "tri_50000_b", "tri_50000_c"],
}

sizes = []
times = []

for size, files in input_files.items():
    ts = []
    for file in files: 
        data = (input_dir / file).read_text()

        # according to official docs, you should use min of vector: https://docs.python.org/3/library/timeit.html#python-interface
        t = min(timeit.repeat(
                lambda: five_list_coloring.run(data),
                number=1,
                repeat=5
                ))
        ts.append(t*1000) # turn from seconds to milliseconds
    
    sizes.append(size)
    times.append(np.mean(ts))
    ts.clear()

print(times)
fig, ax = plt.subplots()
ax.plot(sizes, times, "--o")
ax.set_ylim(top=500)
ax.set_xlabel("# of vertices in graph")
ax.set_ylabel("Milliseconds")
ax.set_xscale("log")
ax.xaxis.set_major_formatter(ScalarFormatter())
ax.set_xticks(sizes)
plt.show()

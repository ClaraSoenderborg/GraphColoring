import timeit
from pathlib import Path
import five_list_coloring as five_list_coloring
import old_versions.v1.five_list_coloring as five_list_coloring_v1
import old_versions.v1_1.five_list_coloring as five_list_coloring_v1_1
import old_versions.v2.five_list_coloring as five_list_coloring_v2
import old_versions.v3.five_list_coloring as five_list_coloring_v3
import numpy as np
import matplotlib.pyplot as plt
import argparse
import json
import sys

sys.setrecursionlimit(10**6)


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
    500_000: ["tri_500_000_a", "tri_500_000_b", "tri_500_000_c"],
    1_000_000: ["tri_1_000_000_a", "tri_1_000_000_b", "tri_1_000_000_c"],

}
fields = ["depths", "v1", "v1.1", "v2", "v3", "v4", "outerplanar"]
parser = argparse.ArgumentParser()
parser.add_argument("--rerun",
                    nargs="*",
                    choices=fields,
                    default=None)
args = parser.parse_args()

sizes = list(input_files)
data = json.loads(stats_file.read_text()) if stats_file.exists() else {}

if args.rerun is not None:
    rerun_fields = set(args.rerun or [])
    
    if len(rerun_fields) == 0:
        rerun_fields = fields
    
    results = {field:[] for field in rerun_fields}

    for size, files in input_files.items():
        ts = []
        v1_ts = []
        v1_1_ts = []
        v2_ts = []
        v3_ts = []
        ds = []
        for file in files: 
            input_str = (input_dir / file).read_text()

            if "depths" in rerun_fields:
                # get max recursion depth 
                _, depth = five_list_coloring.run(input_str)
                ds.append(depth)
            
            if "v1" in rerun_fields and size <= 10000:
                v1_t = min(timeit.repeat(
                        lambda: five_list_coloring_v1.run(input_str),
                        number=1,
                        repeat=3
                        ))
                v1_ts.append(v1_t*1000)

            if "v1.1" in rerun_fields and size <= 10_000:   
                v1_1_t = min(timeit.repeat(
                        lambda: five_list_coloring_v1_1.run(input_str),
                        number=1,
                        repeat=3
                        ))
                v1_1_ts.append(v1_1_t*1000)
            
            if "v2" in rerun_fields and size <= 100_000:
                v2_t = min(timeit.repeat(
                        lambda: five_list_coloring_v2.run(input_str),
                        number=1,
                        repeat=3
                        ))
                v2_ts.append(v2_t*1000)

            if "v3" in rerun_fields:
                v3_t = min(timeit.repeat(
                        lambda: five_list_coloring_v3.run(input_str),
                        number=1,
                        repeat=3
                        ))
                v3_ts.append(v3_t*1000) # turn from seconds to milliseconds

            if "v4" in rerun_fields:
                # according to official docs, you should use min of vector: https://docs.python.org/3/library/timeit.html#python-interface
                t = min(timeit.repeat(
                        lambda: five_list_coloring.run(input_str),
                        number=1,
                        repeat=3
                        ))
                ts.append(t*1000) # turn from seconds to milliseconds
            
        
        if "depths" in rerun_fields:
            results["depths"].append(int(np.max(ds)))
        if "v1" in rerun_fields and size <= 10_000: 
            results["v1"].append(float(np.median(v1_ts)))
        if "v1.1" in rerun_fields and size <= 10_000: 
            results["v1.1"].append(float(np.median(v1_1_ts)))
        if "v2" in rerun_fields and size <= 100_000:
            results["v2"].append(float(np.median(v2_ts)))
        if "v3" in rerun_fields:
            results["v3"].append(float(np.median(v3_ts)))
        if "v4" in rerun_fields:
            results["v4"].append(float(np.median(ts)))

    if "outerplanar" in rerun_fields:
        outerplanar_files = ["outerplanar_10_000_a", "outerplanar_10_000_b", "outerplanar_10_000_c"]
        op_ts = []
        for file in outerplanar_files:
            input_str = (input_dir / file).read_text()

            t = min(timeit.repeat(
                    lambda: five_list_coloring.run(input_str),
                    number=1,
                    repeat=3
                    ))
            op_ts.append(t*1000)
        
        results["outerplanar"].append(int(np.median(op_ts)))
    
    for field, values in results.items():
        data[field] = values
    
    stats_file.write_text(json.dumps(data))

fig1, ax1 = plt.subplots(ncols=2)
ax1[0].plot(sizes[:4], data["v1"], "r--o", label="Version 1")
ax1[0].plot(sizes[:4], data["v1.1"], "y--o", label="Version 1.1")
ax1[0].plot(sizes[:6], data["v2"], "m--o", label="Version 2")
ax1[0].plot(sizes[:6], data["v3"][:6], "g--o", label="Version 3")
ax1[0].plot(sizes[:6], data["v4"][:6], "b--o", label="Version 4")
ax1[0].set_xlabel("Number of vertices in graph")
ax1[0].set_ylabel("Milliseconds")
#ax1[0].set_yscale("log")
#ax1[0].set_xscale("log")
# ax1[0].xaxis.set_major_formatter(ScalarFormatter())
ax1[0].ticklabel_format(useMathText=True)
ax1[0].legend()
ax1[0].set_title("Running time for different versions of implementation")

ax1[1].plot(sizes, data["v3"], "g--o", label="Version 3")
ax1[1].plot(sizes, data["v4"], "b--o", label="Version 4")
ax1[1].set_xlabel("Number of vertices in graph")
ax1[1].set_ylabel("Milliseconds")
ax1[1].set_title("Running time for v3 and v4 for very large graphs")
ax1[1].ticklabel_format(useMathText=True)
ax1[1].legend()


fig2, ax2 = plt.subplots()
ax2.plot(sizes, data["depths"], "g-s", label="Max recursion depth for current version")
ax2.ticklabel_format(useOffset=False, style='plain')
ax2.set_ylabel("Maximum recursion depth")
ax2.set_xlabel("# of vertices in graph")
ax2.set_title("Maximum recursion depth reached for current implementation")

fig3, ax3 = plt.subplots()
ax3.bar(["Delauney", "Outerplanar"], [data["v4"][3], data["outerplanar"][0]])
ax3.set_ylabel("Milliseconds")
ax3.set_title("Running time comparison for n=10.000 between Delauney and outerplanar triangulations")

plt.show()

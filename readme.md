# 5 list coloring of a plane graph

Implementation of Thomassen's proof of 5-choosability is in `five-list-coloring.py`. It depends on the function `find_faces` in `find_faces.py` and all functions and classes in `double_linked_list.py`. For testing purposes, it also uses `color_checker` function in `color_checker.py` to check that a coloring is valid.  

To run the implementation on a graph, run `python five_list_coloring.py < input`, where input is a text file with the following structure: 
```
n (number of vertices)
adjacent neighbors of vertex 0 in clockwise order
adjacent neighbors of vertex 1 in clockwise order
...
adjacent neighbors of vertex n-1 in clockwise order
color list of vertex 0
color list of vertex 1
...
color list of vertex n-1
```

## Generating graphs
Under `generators/` are two files for generating Delauney triangulations. `generate_triangulations.py` generates a near-triangulation, and `generate_outerplanar.py` generates a maximal outerplanar graph. Both use the `graph-tool` module, as well as `NumPy`. 

## Experiments
Experiments are run through the `stats.py` file. Using the module `Matplotlib`, it draws the plots using data from the `stats_results.json` file. To rerun an experiment, use the flag `--rerun` to rerun all experiments and plot them, or followed by space separated keywords for what to rerun. E.g. to run the running time experiment for version 4, run `python stats.py --rerun v4`. The possible keywords are: `["depths", "v1", "v1.1", "v2", "v3", "v4", "outerplanar"]`. 


## Versions
### V1
Version 1 is a naive approach to an implementation of the algorithm. The outer cycle is stored as a Python List, and the entire cycle is searched for chords each recursive call. The graph is stored as a Python dict. Checks for triangle base case by matching cycle with faces found.  

Based on commit b2d3b50

### V1.1
Add logic for checking triangular cycle has no interior vertices by checking for interior vertices, instead of comparing cycle against all bounded faces. 

### V2
Version 2 improves on the implementation by introducing a circular double linked list to represent the outer cycle. The entire cycle is still searched for chords each recursive call. A Cycle class is store the current head node of the cycle as well as a table that maps vertices in outer cycle to linked list nodes. The representation of the graph is changed to a 2D list instead of a Python dict. Check for triangle (base) case by checking for interior vertices, not matching faces. 

Based on commit b299f8f


### V3
Version 3 greatly reduces time spent looking for chords, by maintaining a stack. The outer cycle is only searched for chords once in the initial step of the algorithm, and afterwards only newly added vertices of the cycle are searched for chords. 

Based on commit 46ac84f

### V4
The current version of the implementation. The Cycle class is made obsolete by introducing a Python list which for index i stores either None or a Node if vertex i has at some point been a cycle vertex. The cw and ccw nested dictionaries are now lists of dictionaries. 

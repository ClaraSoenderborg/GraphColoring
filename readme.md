# 5 list coloring of a plane graph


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
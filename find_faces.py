from double_linked_list import *

# time complexity
# - building ccw_next_index takes 2m, which is O(n)
# - actual algorithm iterates through all edges twice. Also 2m, which is O(n)
#
# this equals linear running time


def find_faces(G, ccw_next_index):

    faces = []

    used_edges = set()

    outer_face = None

    for v, neighbors in enumerate(G):
        for u in neighbors:    
            face = [v]
            
            prev = v
            current = u
            while(current != v):
                if (prev, current) in used_edges: # half-edge has already been seen and used
                    break
                
                used_edges.add((prev,current))
                face.append(current)
                
                # find next neighbor in counter-clockwise order
                next_index = ccw_next_index[current][prev]

                prev = current
                current = G[current][next_index]

            # add face to faces
            if (current == v):
                if len(face) > 3:
                    if outer_face is None:
                        outer_face = face
                    else:
                        raise ValueError("Face", face, "discovered with more than 3 vertices, but outer face", outer_face, "has already been found")
                faces.append(face)

    outer_face = max(faces, key=len)

    #is_outer_face = [i in outer_face for i in range(len(G))]

    faces.remove(outer_face)
    
    return (faces, outer_face)





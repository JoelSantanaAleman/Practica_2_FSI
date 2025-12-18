# Search methods

import search
import time

#A-B
ab = search.GPSProblem('A', 'B', search.romania)

start_time = time.time()
bfs = search.breadth_first_graph_search(ab)
bfs_time = time.time() - start_time

start_time = time.time()
dfs = search.depth_first_graph_search(ab)
dfs_time = time.time() - start_time

start_time = time.time()
bb = search.branch_and_bound_graph_search(ab)
bb_time = time.time() - start_time

start_time = time.time()
bbp = search.brand_and_bound_with_pathmax_graph_search(ab)
bbp_time = time.time() - start_time

print("Route from A to B: \n")
print("bfs", bfs, f"(Execution time: {bfs_time:.6f}s)")
print("dfs", dfs, f"(Execution time: {dfs_time:.6f}s)")
print("bb", bb, f"(Execution time: {bb_time:.6f}s)")
print("bbp", bbp, f"(Execution time: {bbp_time:.6f}s)\n")

#O-E
oe = search.GPSProblem('O', 'E', search.romania)

start_time = time.time()
bfs = search.breadth_first_graph_search(oe)
bfs_time = time.time() - start_time

start_time = time.time()
dfs = search.depth_first_graph_search(oe)
dfs_time = time.time() - start_time

start_time = time.time()
bb = search.branch_and_bound_graph_search(oe)
bb_time = time.time() - start_time

start_time = time.time()
bbp = search.brand_and_bound_with_pathmax_graph_search(oe)
bbp_time = time.time() - start_time

print("Route from O to E: \n")
print("bfs", bfs, f"(Execution time: {bfs_time:.6f}s)")
print("dfs", dfs, f"(Execution time: {dfs_time:.6f}s)")
print("bb", bb, f"(Execution time: {bb_time:.6f}s)")
print("bbp", bbp, f"(Execution time: {bbp_time:.6f}s)\n")

#G-Z
gz = search.GPSProblem('G', 'Z', search.romania)

start_time = time.time()
bfs = search.breadth_first_graph_search(gz)
bfs_time = time.time() - start_time

start_time = time.time()
dfs = search.depth_first_graph_search(gz)
dfs_time = time.time() - start_time

start_time = time.time()
bb = search.branch_and_bound_graph_search(gz)
bb_time = time.time() - start_time

start_time = time.time()
bbp = search.brand_and_bound_with_pathmax_graph_search(gz)
bbp_time = time.time() - start_time

print("Route from G to Z: \n")
print("bfs", bfs, f"(Execution time: {bfs_time:.6f}s)")
print("dfs", dfs, f"(Execution time: {dfs_time:.6f}s)")
print("bb", bb, f"(Execution time: {bb_time:.6f}s)")
print("bbp", bbp, f"(Execution time: {bbp_time:.6f}s)\n")

#N-D
nd = search.GPSProblem('N', 'D', search.romania)

start_time = time.time()
bfs = search.breadth_first_graph_search(nd)
bfs_time = time.time() - start_time

start_time = time.time()
dfs = search.depth_first_graph_search(nd)
dfs_time = time.time() - start_time

start_time = time.time()
bb = search.branch_and_bound_graph_search(nd)
bb_time = time.time() - start_time

start_time = time.time()
bbp = search.brand_and_bound_with_pathmax_graph_search(nd)
bbp_time = time.time() - start_time

print("Route from N to D: \n")
print("bfs", bfs, f"(Execution time: {bfs_time:.6f}s)")
print("dfs", dfs, f"(Execution time: {dfs_time:.6f}s)")
print("bb", bb, f"(Execution time: {bb_time:.6f}s)")
print("bbp", bbp, f"(Execution time: {bbp_time:.6f}s)\n")

#M-F
mf = search.GPSProblem('M', 'F', search.romania)

start_time = time.time()
bfs = search.breadth_first_graph_search(mf)
bfs_time = time.time() - start_time

start_time = time.time()
dfs = search.depth_first_graph_search(mf)
dfs_time = time.time() - start_time

start_time = time.time()
bb = search.branch_and_bound_graph_search(mf)
bb_time = time.time() - start_time

start_time = time.time()
bbp = search.brand_and_bound_with_pathmax_graph_search(mf)
bbp_time = time.time() - start_time

print("Route from M to F: \n")
print("bfs", bfs, f"(Execution time: {bfs_time:.6f}s)")
print("dfs", dfs, f"(Execution time: {dfs_time:.6f}s)")
print("bb", bb, f"(Execution time: {bb_time:.6f}s)")
print("bbp", bbp, f"(Execution time: {bbp_time:.6f}s)\n")

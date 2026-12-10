**The Complexity Audit**



**Terms needed to be defined**

V is the number of waypoints or nodes in the graph. E is the number of undirected connections or edges. The supplied campus map had V=10 and E=16.



**Data structure choices**

I used an adjacency list, which is a dict of {node: {neighbor" weight}} because a campus map is sparse. Every building connects only a few other, so E is far smaller than the V^2 pairs an adjacency matrix would reserve space for. The list also lets Dijkstra go straight to a node neighbors without checking every other node. The closed connections are kept in a separate closed\_edges set of frozen sets. neighbors skips them, so closing and reopening an edge never actually changes the adjacency list. I also used a min-heap to choose the next node with the smallest travel time. The heap returns the node in log(n) time. A linear scan of all finished nodes would cost O(v).



**Space Cost of O(V+E)**

The adjacency list has one entry per node, V, and each undirected edge appears twice, which is 2E. The closure set holds at most one entry per one edge. It adds at most at E. The total ends up being O(V+E).



**Time cost of O((V+E) log V)**

A singular Dijkstra run starts with a new dist and parent records. These cost O(V) to build. Every node is only finalized once. Once it is finalized the search scans the open neighbors, and every edge is searched at most twice, which is O(E). Each relaxation pushed one heap entry, so the heap holds at most O(E) entries, and every push costs O(log e). The stale heap entries are discarded in O(1) when popped, and they're already counted. Trying to rebuild the path from the parent costs O(V). This gives O((V+E)log V) for a singular route. On a connected map this is O(E log V). The neighbors check against closed\_edges, which takes O(1) on the average. Therefore, closures do not change time cost. 



**The Scope of the Code**

&#x09;I wanted to keep the code simple and efficient for myself, the professor, and the user in general. I used an adjacency list because the campus map is small and sparse. I stored weights in a nested dict because it makes edge lookups constant time and keeps the edges consistent in all directions. The closures sit in a separate set of frozensets so each closing of an edge never deletes data, reopening is also important, and a singular entry will cover both directions. A heapq min-heap lets Dijkstra pick the next closest node in (log n) instead of scanning each and every node, while skipping stale entries handles the fact that heapq cannot lower priority in place. Because Dijkstra builds new records with every call and reads the edges only through neighbors, every request reflects the current closures. Also, the routes returned earlier will stay unchanged. 


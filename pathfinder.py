import heapq
from typing import Dict, FrozenSet, List, Optional, Set, Tuple

Node = str
Edge = Tuple[Node, Node, float]
Route = Tuple[float, List[Node]]


class Graph:
    """Weighted, undirected graph stored as an adjacency list."""

    def __init__(self) -> None:
        self.adjacency: Dict[Node, Dict[Node, float]] = {}
        self.closed_edges: Set[FrozenSet[Node]] = set()

    def add_node(self, node: Node) -> None:
        self.adjacency.setdefault(node, {})  # keeps existing edges

    def add_edge(self, a: Node, b: Node, weight: float) -> None:
        if weight < 0:
            raise ValueError("weight must be nonnegative")
        self.add_node(a)
        self.add_node(b)
        self.adjacency[a][b] = weight
        self.adjacency[b][a] = weight

    def close_edge(self, a: Node, b: Node) -> None:
        if b in self.adjacency.get(a, {}):
            self.closed_edges.add(frozenset((a, b)))

    def reopen_edge(self, a: Node, b: Node) -> None:
        self.closed_edges.discard(frozenset((a, b)))

    def neighbors(self, node: Node) -> List[Tuple[Node, float]]:
        return [(n, w) for n, w in self.adjacency.get(node, {}).items()
                if frozenset((node, n)) not in self.closed_edges]


def dijkstra(graph: Graph, start: Node, end: Node) -> Optional[Route]:
    if start not in graph.adjacency or end not in graph.adjacency:
        return None
    dist: Dict[Node, float] = {start: 0}
    parent: Dict[Node, Node] = {}
    heap: List[Tuple[float, Node]] = [(0, start)]
    while heap:
        d, node = heapq.heappop(heap)
        if d > dist[node]:          
            continue
        if node == end:
            break
        for nbr, w in graph.neighbors(node):
            nd = d + w
            if nd < dist.get(nbr, float("inf")):
                dist[nbr] = nd
                parent[nbr] = node
                heapq.heappush(heap, (nd, nbr))
    if end not in dist:
        return None
    path = [end]
    while path[-1] != start:
        path.append(parent[path[-1]])
    path.reverse()
    return dist[end], path


def campus_route(map_graph: Graph, src: Node, dest: Node) -> Optional[Route]:
    return dijkstra(map_graph, src, dest)
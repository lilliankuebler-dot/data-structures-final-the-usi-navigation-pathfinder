```mermaid```

graph LR

&#x20;   BEC\["BEC"] ---|"4"| SCI\["SCI"]

&#x20;   BEC ---|"5"| HP\["HP"]

&#x20;   SCI ---|"3"| LIB\["LIB"]

&#x20;   SCI ---|"3"| UC\["UC"]

&#x20;   SCI ---|"3"| HP

&#x20;   UC ---|"2"| LIB

&#x20;   UC ---|"4"| RH1\["RH1"]

&#x20;   UC ---|"3"| RH2\["RH2"]

&#x20;   RH1 ---|"2"| RH2

&#x20;   RH2 ---|"3"| REC\["REC"]

&#x20;   UC ---|"5"| REC

&#x20;   LIB ---|"3"| PAC\["PAC"]

&#x20;   REC ---|"4"| PAC

&#x20;   PAC ---|"3"| PARK\["PARK"]

&#x20;   LIB ---|"5"| PARK

&#x20;   HP ---|"6"| PARK

```

\# This is the graph that is created from GitHub when ran. The contents were taken from CampusMap.py. There are 10 waypoints and 16 undirected edges. The waypoints are down below, as well as their coordinates:

|Node|x,y|The Building they represent|
|-|-|-|
|BEC|(0,0)|Business and Engineering Center|
|SCI|(2,1)|Science Center|
|LIB|(4,2)|Library|
|UC|(2,3)|University Center|
|RH1|(0,4)|Residence Hall 1|
|RH2|(1,5)|Residence Hall 2|
|REC|(4,5)|Recreation, Fitness, and Wellness Center|
|PAC|(5,3)|Performance and Arts Center|
|PARK|(6,1)|Parking Garage|
|HP|(3,0)|Health Professions Building|



\# The coordinates describe the map positions. The routing uses the edge weights, which are just minutes in travel time. 



\# Below is the adjacency list:



BEC:  SCI 4, HP 5

SCI:  BEC 4, LIB 3, UC 3, HP 3

LIB:  SCI 3, UC 2, PAC 3, PARK 5

UC:   SCI 3, LIB 2, RH1 4, RH2 3, REC 5

RH1:  UC 4, RH2 2

RH2:  UC 3, RH1 2, REC 3

REC:  RH2 3, UC 5, PAC 4

PAC:  LIB 3, REC 4, PARK 3

PARK: PAC 3, LIB 5, HP 6

HP:   BEC 5, SCI 3, PARK 6



\# The spec checks on this data. SCI-UC is 3 in both directions. BEC-SCI-UC costs 4 + 3 = 7. Since SCI-US is closed, SCI-> UC goes through LIB for 3+2=5.



**Overview and the component diagram**

&#x09;This program directs USI students around campus from building to building, using Djikstra's algorithm. It is a campus routing tool essentially. The compenent diagram graph gives a small stand in for the USI campus as a weighted graph. The graph contains 10 waypoints and 16 walkable locations/connections. Each connection;s weight is a travel time in minutes. When a student gives a start and where they want to go, it will use Dijstra's algorithm with a min-heap to find the fastest route possible for the student to walk to. What it returns is the total\_minutes, ordered\_path or None if the route does not exist or there is no route. 



**The graph**

&#x09;The mermaid diagram shows the supplied campus map. The 10 nodes are the waypoints. The 16 undirected edges are the entries. Every label is a travel time in minutes. The layout automatically happens, so the positions in the picture don't match the coordinates in the CampusMap.py. Due to every walkway can be used in both directions, Graph.add\_edge stores the individual edges two times, and once under every endpoint.Closing an edge doesn't remove it from the diagram or the adjacency list. The closures are tracked down separately in closed\_edge.



**The Adjacency List**

&#x09;The graph is stored as an adkacency list in Graph.adjacency, which is the dict form {node: {neighbor: weight}}. Every undirected edge is stored in both directions, so add\_edge (a, b, w) sets adjacency \[a]\[b] and adjacency \[b]\[a] to the very same weight. I chose this structure because the campus map is sparse. The adjacency list only uses O(V + E) space, and Dijkstra can scan a node's neighbors directly without checking every other node. Using a dict for the inner mapping makes an edge weight as a constant-time lookup. add\_node only creates an empty entry is the node is not there. Therefore, calling it on a node that already exists keeps the existing edges. 



**The Closure State**

&#x09;The closure state is kept in Graph.closed\_edges, a set of frozenset ({a, b}) values. A frozenset is order-independent, so frozenset({"SCI", "UC'}) is the same entry whether the edge is closed as SCI-UC or UC-SCI. This is so a single entry closes or reopens the edge in both directions. The set is separate from adjacency. The closing edge never delete any data, and reopening it will only remove the pair from the set. This restores access without completely having to rebuild the graph. The neighbors method returns only the connections whose pair isn't in closed\_edges. Dijkstra read edges only through neighbors, so each route request automatically respects the current closures.



**The Coordinates**

&#x09;WAYPOINTS in CampusMap.py maps each of the 10 node names to an (x, y) position on the campus map. These coordinates explain where every building sits and are useful for drawing the map. My routing code does not use them because travel time comes from the edge weights in EDGES. These are measured in minutes. Dijkstra needs only those weights, so the coordinates never affect the route chosen.



**The schedule format**

&#x09;A schedule is a Python list of waypoint names, like SCHEDULES and \["RH1", "BEC", "LIB", "RH1"] in RunCampus.py holds 10 of them. Every one has four or five stops, so each schedule has at the least three. route\_schedule pairs each stop with the next one and makes the one campus\_route request per pair, so a four stop schedule produces three legs. This returns the list of (cost, path) results, one per leg, which together make up the student's day. If any leg doesn't have a route, it returns None for the whole schedule. Every request reads whichever closures are active at that moment. This is the reason why the exact same schedule can get a different route before and after SCI-UC is closed. 



**How the Route Request uses Current closures**

&#x09;Each campus\_route call runs a new Dijkstra search that builds its own dist and parent records. No information will carry over from earlier requests due to this. During the search, Dijstra gets each node's edges only through Graph.neighbors, which reads closed\_edges at that moment and leaves out any closed connection. Therefore, the route will always reflect the closures that are active during when the request is created. After close\_edge("SCI", "UC"), the same request returns 5 minutes by way of LIB (SCI-LIB 3 + LIB-UC 2). After reopen\_edge, it returns to 3 minutes due to the edge never being removed from adjacency. A route that was returned earlier doesn't change when the closures change later. This is because every result is a newly built (cost, path) with its own list.




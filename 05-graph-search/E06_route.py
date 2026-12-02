"""What "fewest roads" costs you, in minutes.

Run the tests:

    python3 -m doctest 05-graph-search/E06_route.py

No output means every test passed.

`E01_river.py` has both searches in it already: `bfs_graph`, which minimises
the number of edges, and `dijkstra`, which minimises the total weight. Run
both on `ROADS` and the difference between them is a number of minutes.
"""

from E01_river import ROADS, bfs_graph, dijkstra, road_time, roads_from


def time_lost(start, goal):
    """How many minutes the fewest-roads route costs you over the quickest.

    Zero where the two searches happen to agree, which is most of this map.

    >>> time_lost("Galway", "Roundstone")
    35
    >>> time_lost("Cong", "Carna")
    35
    >>> time_lost("Galway", "Clifden")
    0
    >>> time_lost("Galway", "Galway")
    0
    """
    return road_time(bfs_graph(ROADS, start, goal)) - dijkstra(roads_from, start, goal)[0]


def quickest_times(start):
    """The quickest time from `start` to every town on the map, as a dict.

    >>> times = quickest_times("Galway")
    >>> times["Roundstone"]
    70
    >>> times["Clifden"]
    72
    >>> times["Galway"]
    0
    >>> len(times) == len(ROADS)
    True

    >>> quickest_times("Clifden")["Galway"]
    72
    """
    return {town: dijkstra(roads_from, start, town)[0] for town in ROADS}

import heapq
from _collections_abc import Sequence

class Connections:
    _distances: list[tuple[str, str, int]] # TODO: consider default value
    _neighbor_lists: dict[str, list[tuple[str, int]]]

    def __init__(self, distances: Sequence[tuple[str, str, int]]):
        self._distances = list(distances)
        distance: tuple[str, str, int]
        for distance in self._distances:
            if self._neighbor_lists.get(distance[0]) is None:
                self._neighbor_lists[distance[0]] = [(distance[1], distance[2])]
            else:
                self._neighbor_lists[distance[0]].append((distance[1], distance[2]))

            if self._neighbor_lists.get(distance[1]) is None:
                self._neighbor_lists[distance[1]] = [(distance[0], distance[2])]
            else:
                self._neighbor_lists[distance[1]].append((distance[0], distance[2]))

    def _calculate_connecting_cost_dijkstra(self, from_city: str) -> dict[str, int | float]:
        # attempt at dijkstra implementation
        pq: list[tuple[int, str]] = []
        try:
            dist: dict[str, int | float] = {city: float('inf') for city in self._neighbor_lists.keys()}
        except KeyError:
            return {}
        dist[from_city] = 0
        heapq.heappush(pq, (0, from_city))
        while pq:
            d: int
            u: str
            d, u = heapq.heappop(pq)
            if d > dist[u]:
                continue
            to_process: tuple[str, int]
            for to_process in self._neighbor_lists[u]:
                new_city: str = to_process[0]
                weight: int = to_process[1]
                if dist[new_city] > d+weight:
                    dist[new_city] = d+weight
                    heapq.heappush(pq, (dist[new_city], new_city))
        return dist


    def calculate_connecting_cost(self, from_cities: Sequence[str], to_cities: Sequence[str]) -> int:
        total_cost: int = 0
        # assuming houses are built in to_cities order
        from_cities_copy = list(from_cities)
        for city in to_cities:
            intermediates: list[dict[str, int | float]] = [self._calculate_connecting_cost_dijkstra(from_city) for from_city in from_cities_copy]
            total_cost+=min(item[city] for item in intermediates)
            from_cities_copy.append(city)

        return total_cost
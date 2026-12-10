"""Readable reference implementations for foundational DSA labs."""
from collections import deque
import heapq


def binary_search(values, target):
    """Return the index of target in sorted values, or -1 if absent. O(log n)."""
    left, right = 0, len(values) - 1
    while left <= right:
        mid = left + (right - left) // 2
        if values[mid] == target:
            return mid
        if values[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1


def breadth_first_search(graph, start):
    """Return reachable nodes in BFS order. Graph maps nodes to neighbor iterables."""
    if start not in graph:
        return []
    seen = {start}
    order = []
    queue = deque([start])
    while queue:
        node = queue.popleft()
        order.append(node)
        for neighbor in graph.get(node, ()):
            if neighbor not in seen:
                seen.add(neighbor)
                queue.append(neighbor)
    return order


def dijkstra(graph, start):
    """Shortest distances from start for a graph with non-negative edge weights."""
    if start not in graph:
        return {}
    distances = {node: float("inf") for node in graph}
    distances[start] = 0
    heap = [(0, start)]
    while heap:
        distance, node = heapq.heappop(heap)
        if distance != distances[node]:
            continue
        for neighbor, weight in graph[node]:
            if weight < 0:
                raise ValueError("Dijkstra requires non-negative edge weights")
            candidate = distance + weight
            if candidate < distances.get(neighbor, float("inf")):
                distances[neighbor] = candidate
                heapq.heappush(heap, (candidate, neighbor))
    return distances

import heapq


def shortest_path(graph, start, target):
    distances = {node: float("inf") for node in graph}
    previous = {node: None for node in graph}
    distances[start] = 0
    priority_queue = [(0, start)]

    while priority_queue:
        current_distance, current_node = heapq.heappop(priority_queue)

        if current_distance > distances[current_node]:
            continue

        if current_node == target:
            break

        for neighbor, weight in graph[current_node].items():
            new_distance = current_distance + weight
            if new_distance < distances[neighbor]:
                distances[neighbor] = new_distance
                previous[neighbor] = current_node
                heapq.heappush(priority_queue, (new_distance, neighbor))

    path = []
    node = target
    while node is not None:
        path.append(node)
        node = previous[node]
    path.reverse()

    if distances[target] == float("inf") or not path or path[0] != start:
        return float("inf"), []

    return distances[target], path


if __name__ == "__main__":
    campus_map = {
        "A": {"B": 4, "C": 3},
        "B": {"A": 4, "C": 2, "D": 7},
        "C": {"A": 3, "B": 2, "D": 5, "E": 8},
        "D": {"B": 7, "C": 5, "E": 2, "F": 6},
        "E": {"C": 8, "D": 2, "F": 3},
        "F": {"D": 6, "E": 3},
    }

    start_building = "A"
    target_building = "F"
    distance, route = shortest_path(campus_map, start_building, target_building)

    print(f"Shortest path from {start_building} to {target_building}: {' -> '.join(route)}")
    print(f"Total distance: {distance}")

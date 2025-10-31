from collections import defaultdict, deque
graph = defaultdict(list)
green  = ["A", "B", "C", "J", "K", "L"]
red1   = ["I", "C", "D", "E"]   
loop1  = ["F", "E", "D"]
loop2  = ["G", "M", "E"]
loop3  = ["N", "G", "H"]

paths = [green, red1, loop1, loop2, loop3]
for path in paths:
    for i in range(len(path) - 1):
        graph[path[i]].append(path[i + 1])
        graph[path[i + 1]].append(path[i])
junctions = sorted([station for station, links in graph.items() if len(links) > 2])
print("Junction Stations:", junctions)
def bfs_path(start, end):
    visited = set()
    queue = deque([[start]])

    while queue:
        path = queue.popleft()
        node = path[-1]

        if node == end:
            return path

        visited.add(node)

        for neighbor in graph[node]:
            if neighbor not in visited:
                queue.append(path + [neighbor])


pathA_E = bfs_path("A", "E")

print("\nKrish travels from A to E through:")
for station in pathA_E:
    if station in junctions:
        print(f"{station}  <---- Junction")
    else:
        print(station)

print("\nNumber of junctions crossed:", sum(1 for s in pathA_E if s in junctions))


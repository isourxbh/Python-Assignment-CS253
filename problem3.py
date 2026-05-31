import heapq

# function to find shortest path
def find_safe_route(graph, start, end, blocked_nodes):
    # implementing djikstra
    n = len(graph)
    blocked = set(blocked_nodes)

    if start in blocked or end in blocked:
        return ([], -1)

    d = [float('inf')] * n
    d[start] = 0
    p = [-1] * n
    pq = [(0, start)]
    vis = set()

    while pq:
        curr_d, u = heapq.heappop(pq)

        if u in vis:
            continue
        vis.add(u)

        if u == end:
            path = []
            while u != -1:
                path.append(u)
                u = p[u]
            return (path[::-1], curr_d)

        for v in range(n):
            if v in blocked or v in vis:
                continue
            
            weight = graph[u][v]
            if weight > 0:
                new_d = curr_d + weight
                if new_d < d[v]:
                    d[v] = new_d
                    p[v] = u
                    heapq.heappush(pq, (new_d, v))

    return ([], -1)

if __name__ == "__main__":
    graph = [
        [0, 5, 0, 8, 0],
        [5, 0, 3, 0, 0],
        [0, 3, 0, 2, 7],
        [8, 0, 2, 0, 4],
        [0, 0, 7, 4, 0]
    ]
    print(find_safe_route(graph, 0, 4, [3]))

import heapq

def shortest_times(graph, start):
    heap = []
    heapq.heappush(heap, (0, start))             # heap first, then one (cost, node) item
    best = {}                                    # node -> shortest cost; also the "finished" record

    while heap:
        cost, node = heapq.heappop(heap)         # the cheapest item so far
        if node in best:                         # already finished with a cheaper cost
            continue
        best[node] = cost                        # first time popped = shortest cost
        for neighbour, link_cost in graph[node]:
            if neighbour not in best:
                heapq.heappush(heap, (cost + link_cost, neighbour))
    return best
from collections import  defaultdict
import heapq

class Solution:
    def networkDelayTime(self, times: list[list[int]], n: int, k: int) -> int:
        graph = defaultdict(list)

        for u, v,w in times:
            graph[u].append((v, w))
        visited = {}
        heap = [(0,k)]

        while heap:
            d, node = heapq.heappop(heap)
            if node in visited:
                continue
            visited[node] = d
            if len(visited)==n:
                return d
            for nxt, w in graph[node]:
                if nxt not in visited:
                    heapq.heappush(heap, (d+w,nxt))
        
        return -1

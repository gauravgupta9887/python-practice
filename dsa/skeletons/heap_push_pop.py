import heapq

heap = []
heapq.heappush(heap, (5, "A"))       # add an item
heapq.heappush(heap, (2, "B"))
heapq.heappush(heap, (9, "C"))

cheapest = heap[0]                   # look at the smallest, do not remove it
cost, node = heapq.heappop(heap)     # remove and return the smallest: (2, "B")
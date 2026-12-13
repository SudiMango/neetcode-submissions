class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        # min heap
        # (sqrt((x - 0)**2 + (y - 0)**2), [x, y])

        minHeap = []
        for pt in points:
            key = math.sqrt((pt[0] - 0)**2 + (pt[1] - 0)**2)
            heapq.heappush(minHeap, (key, pt))

        res = []
        for i in range(k):
            res.append(heapq.heappop(minHeap)[1])

        return res
class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        # creating the heap
        self.maxHeapStones = [-x for x in stones]
        heapq.heapify(self.maxHeapStones)

        while True:
            currLen = len(self.maxHeapStones)

            if currLen > 1:
                x = -heapq.heappop(self.maxHeapStones)
                y = -heapq.heappop(self.maxHeapStones)

                res = x - y
                if res > 0:
                    heapq.heappush(self.maxHeapStones, -res)
            else:
                break

        if len(self.maxHeapStones) == 0:
            return 0
        return -self.maxHeapStones[0]
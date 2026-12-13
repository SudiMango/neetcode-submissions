class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        # creating the heap
        self.maxHeapStones = [-x for x in stones]
        heapq.heapify(self.maxHeapStones)

        while True:
            if len(self.maxHeapStones) > 1:
                x = -heapq.heappop(self.maxHeapStones)
                #y = -heapq.heappop(self.maxHeapStones)
                y = -self.maxHeapStones[0]

                res = x - y
                if res > 0:
                    heapq.heapreplace(self.maxHeapStones, -res)
                else:
                    heapq.heappop(self.maxHeapStones)
            else:
                break

        if len(self.maxHeapStones) == 0:
            return 0
        return -self.maxHeapStones[0]
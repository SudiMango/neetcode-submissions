class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        # build max heap
        self.maxHeapNums = [-x for x in nums]
        heapq.heapify(self.maxHeapNums)

        # store k
        self.k = k


    def add(self, val: int) -> int:
        heapq.heappush(self.maxHeapNums, -val)
        tempHeap = self.maxHeapNums[:]
        print(tempHeap)

        res = None
        for _ in range(self.k):
            res = heapq.heappop(tempHeap)
        
        return -res


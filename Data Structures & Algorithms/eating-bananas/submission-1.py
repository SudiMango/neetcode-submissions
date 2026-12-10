class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        k = 0
        maxPile = 0

        for p in piles:
            maxPile = max(maxPile, p)

        # range of k is
        # 1 <= k <= maxPile

        l = 1
        r = maxPile

        def compute_h(inputK: int) -> int:
            innerK = 0
            for i in piles:
                innerK += math.ceil(i / inputK)

            return innerK
        
        while l <= r:
            mid = ((r - l) // 2) + l
            mid_h = compute_h(mid)

            if mid_h <= h:
                k = mid
                r = mid - 1
            else:
                l = mid + 1

        return k

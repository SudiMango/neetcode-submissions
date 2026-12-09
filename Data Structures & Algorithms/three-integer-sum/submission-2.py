class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        candidates = []
        nums.sort()
        numToIdx = defaultdict(int)

        for i, v in enumerate(nums):
            numToIdx[v] = i

        for i1, v1 in enumerate(nums):
            for i2, v2 in enumerate(nums):
                if i1 == i2:
                    break

                newTarget = -(v1 + v2)

                if numToIdx[newTarget] and numToIdx[newTarget] != i1 and numToIdx[newTarget] != i2:
                    candidate = sorted([v1, v2, newTarget])
                    if not candidate in candidates:
                        candidates.append(candidate)
        
        return candidates

            
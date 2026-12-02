class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        numToIndex = defaultdict(int)
        
        for i, v in enumerate(nums):
            numToIndex[v] = i

        for i, v in enumerate(nums):
            newTarget = target - v

            if numToIndex[newTarget] and numToIndex[newTarget] != i:
                return sorted([numToIndex[newTarget], i])

        return []
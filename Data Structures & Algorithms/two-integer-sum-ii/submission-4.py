class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        numToIdx = defaultdict(int)

        for i, v in enumerate(numbers):
            numToIdx[v] = i

        for i, n in enumerate(numbers):
            newTarget = target - n

            if numToIdx[newTarget] and numToIdx[newTarget] != i:
                if numToIdx[newTarget] < i:
                    return [numToIdx[newTarget] + 1, i + 1]
                else:
                    return [i + 1, numToIdx[newTarget] + 1]
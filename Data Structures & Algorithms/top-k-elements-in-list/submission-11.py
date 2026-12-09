class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        bucket = [[] for i in range(len(nums) + 1)]
        numToFreq = defaultdict(int)

        for i in nums:
            numToFreq[i] += 1
        
        for num, freq in numToFreq.items():
            bucket[freq].append(num)          

        res = []
        for i in range(len(bucket) - 1, 0, -1):
            for j in bucket[i]:
                res.append(j)
                k -= 1

                if k <= 0:
                    return res

        return res
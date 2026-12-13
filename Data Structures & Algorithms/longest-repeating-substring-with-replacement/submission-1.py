class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        res = 0
        l = 0
        charToFreq = defaultdict(int)

        for r in range(len(s)):
            charToFreq[s[r]] += 1
            windowSize = (r - l) + 1

            while windowSize - max(charToFreq.values()) > k:
                charToFreq[s[l]] -= 1
                l += 1
                windowSize = (r - l) + 1

            res = max(res, (r - l) + 1)

        return res
class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        longest = 0
        l = 0
        charToFreq = defaultdict(int)

        for r in range(1, len(s) + 1, 1):
            currSubstring = s[l:r]
            charToFreq[currSubstring[-1]] += 1
            
            while charToFreq[currSubstring[-1]] > 1:
                l += 1
                charToFreq[currSubstring[0]] -= 1
                currSubstring = s[l:r]

            longest = max(longest, len(currSubstring))

        return longest
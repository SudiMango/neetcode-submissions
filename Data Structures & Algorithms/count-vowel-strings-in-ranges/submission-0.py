class Solution:
    def vowelStrings(self, words: List[str], queries: List[List[int]]) -> List[int]:
        def isVowel(c):
            c = c.lower()
            vowels = ["a", "e", "i", "o", "u"]
            return c in vowels

        sumArray = [0 for _ in range(len(words) + 1)]
        for i, v in enumerate(words):
            if isVowel(v[0]) and isVowel(v[-1]):
                sumArray[i + 1] = sumArray[i] + 1
            else:
                sumArray[i + 1] = sumArray[i]

        res = []
        for i in range(len(queries)):
            l = queries[i][0]
            r = queries[i][1]

            res.append(sumArray[r + 1] - sumArray[l])

        return res
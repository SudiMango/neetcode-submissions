class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        sortedToList = defaultdict(list)

        for s in strs:
            sortedToList["".join(sorted(s))].append(s)

        return list(sortedToList.values())
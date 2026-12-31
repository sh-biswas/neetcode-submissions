class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        seen = {}
        for string in strs:
            sort = "".join(sorted(string))
            if sort in seen:
                seen[sort].append(string)
            else:
                seen[sort] = [string]
        return list(seen.values())

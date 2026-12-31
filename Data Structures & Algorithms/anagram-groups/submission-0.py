class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hashedStrings = defaultdict(list)

        for word in strs:
            count = [0] * 26
            for character in word:
                count[(ord(character) - ord('a'))] += 1
            hashedStrings[tuple(count)].append(word)
        return hashedStrings.values()
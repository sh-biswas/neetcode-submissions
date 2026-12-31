class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if (len(s) != len(t)):
            return False
        
        hash_difference = self.createDifferenceHashMap(s, t)
        for letter in range(len(hash_difference)):
            if hash_difference[letter] != 0:
                return False
        return True

    def createDifferenceHashMap(self, s, t):
        hashMap = [0]*26
        for pointer in range(len(s)):
            hashMap[ord(s[pointer]) - ord('a')] += 1
            hashMap[ord(t[pointer]) - ord('a')] -= 1
        print(hashMap)
        return hashMap
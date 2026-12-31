class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        hash_s = self.createHashMap(s)
        hash_t = self.createHashMap(t)

        return hash_s == hash_t


    def createHashMap(self, word):
        hashMap = dict()
        for letter in word:
            if letter not in hashMap:
                hashMap[letter] = 1
            else:
                hashMap[letter] += 1
        return hashMap
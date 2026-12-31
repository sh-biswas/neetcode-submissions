class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # brute force: calculate all possible substrings and their lengths; filter out the ones with duplicate chars and return the highest length of the leftovers; O(n^2) time and O(k) space since worst case is that the string is made of all distinct chars
        # wasted work: will be calculating substrings with duplicates in them and then have to drop them
        # ppwwek
        # optimized: use 2 pointers to scan the string, move left if duplicate found, move right if not, store maxLength max as we scan; chars need to be stored as last_seen since a duplicate can show up in the middle of a substring

        maxLength = 0
        left = 0
        right = 0
        
        last_seen = {}
        while left <= right and right < len(s):
            if s[right] in last_seen and left <= last_seen[s[right]]:
                left = last_seen[s[right]] + 1
            else:
                last_seen[s[right]] = right
                right += 1
            maxLength = max(maxLength, right-left)
        return maxLength
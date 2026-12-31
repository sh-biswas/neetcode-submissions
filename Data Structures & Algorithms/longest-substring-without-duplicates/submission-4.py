class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # brute force: store all possible substrings - O(n^2) time, O(k) space depending on how many chars in the string
        # optimized: track a window and slide accordingly when a duplicate is found or not
        left = 0
        last_seen = {}
        maxLength = 0
        for right, char in enumerate(s):
            if char in last_seen and last_seen[char] >= left:
                left = last_seen[char] + 1
            maxLength = max(maxLength, right - left + 1)
            last_seen[char] = right
        return maxLength

class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        # return (len(set(nums)) != len(nums)) - set solution - O(n^2)?
        ints = dict()
        pointer = 0
        for num in nums:
            if num not in ints:
                ints[num] = 1
            else:
                return True
        return False
         
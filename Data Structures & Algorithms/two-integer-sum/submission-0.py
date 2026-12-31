class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        numsAndIdx = dict()

        for idx, num in enumerate(nums):
            if (target - num) not in numsAndIdx:
                numsAndIdx[num] = idx
            else:
                return [numsAndIdx[target-num], idx]
class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        # brute force: calculate all possible triplets and store -> return distinct ones; O(n^3) time, O(n^3) space
        # repeated work: we have to check every triplet no matter what
        # optimized: how to not check every triplet? need sort to eliminate using twoSum; for each num in the list, calc two sum where adds up to -num -> return triplet; O(n^2) time, O(n^2) space

        # [-2,0,1,1,2]
        triplets = set()
        nums_sorted = sorted(nums)
        for idx, num in enumerate(nums_sorted):
            target = -num # -1
            p1 = idx + 1
            p2 = len(nums) - 1
            while p1 < p2:
                twoSum = nums_sorted[p1] + nums_sorted[p2]
                if twoSum > target:
                    p2 -= 1
                elif twoSum < target:
                    p1 += 1
                else:
                    triplets.add((nums_sorted[p1], nums_sorted[p2], num))
                    p1 += 1
                    p2 -= 1
        return [list(t) for t in triplets]
                
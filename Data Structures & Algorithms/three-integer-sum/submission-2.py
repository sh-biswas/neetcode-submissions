class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        triplets = []
        nums_sorted = sorted(nums)
        for idx, num in enumerate(nums_sorted):
            if idx > 0 and num == nums_sorted[idx - 1]:
                continue
            p1 = idx+1
            p2 = len(nums) - 1
            target = -nums_sorted[idx]
            while p1 < p2:
                if nums_sorted[p1] + nums_sorted[p2] < target:
                    p1 += 1
                elif nums_sorted[p1] + nums_sorted[p2] > target:
                    p2 -= 1
                else:
                    triplets.append([num, nums_sorted[p1], nums_sorted[p2]])
                    p1 += 1
                    p2 -= 1
                    while p1 < p2 and nums_sorted[p1] == nums_sorted[p1-1]:
                        p1 += 1
                    while p1 < p2 and nums_sorted[p2] == nums_sorted[p2+1]:
                        p2 -= 1
        return triplets
            

class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix = [0] * len(nums)
        postfix = [0] * len(nums)

        # calculate prefix
        product = 1
        for idx, num in enumerate(nums):
            product *= num
            prefix[idx] = product
        
        # calculate postfix
        product = 1
        for idx in range(len(nums)-1, -1, -1):
            product *= nums[idx]
            postfix[idx] = product
        
        for idx in range(len(nums)):
            if idx == 0:
                nums[idx] = 1 * postfix[1]
            elif idx == len(nums)-1:
                nums[idx] = 1 * prefix[len(nums)-2]
            else:
                nums[idx] = prefix[idx-1] * postfix[idx+1]
        return nums
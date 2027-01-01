class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        import heapq
        #sorted_nums = sorted(nums)
        #return sorted_nums[-k] # O(nlogn) time, O(n) space
        # [1, 1, 2, 3, 4, 5, 5]
        # [2], [2, 3], [1, 2, 3], [1, 2, 3], [2, 3, 5], [2, 3, 5], 
        # [3, 4, 5]

        minHeap = []
        for num in nums:
            heapq.heappush(minHeap, num)
            if len(minHeap) > k:
                heapq.heappop(minHeap)
        return minHeap[0]


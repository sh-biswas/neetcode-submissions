class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        import heapq
        #sorted_nums = sorted(nums)
        #return sorted_nums[-k] # O(nlogn) time, O(n) space

        # O(nlogk) time since pushing into a min heap is logk, O(k) space since tree never holds more than k+1 at a time where k is the number of nodes in the tree
        minHeap = []
        for num in nums:
            heapq.heappush(minHeap, num)
            if len(minHeap) > k:
                heapq.heappop(minHeap)
        return minHeap[0]


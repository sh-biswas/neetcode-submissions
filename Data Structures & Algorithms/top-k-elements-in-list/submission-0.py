class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # set up counts
        counts = defaultdict(int)
        freq = defaultdict(list)
        for num in nums:
            counts[num] += 1

        # set up buckets
        for count in counts:
            freq[counts[count]].append(count)
        
        kNums = []
        for each in range(len(nums), 0, -1):
            for num in freq[each]:
                kNums.append(num)
                if len(kNums) == k:
                    return kNums
    
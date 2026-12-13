class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        num_set = set(nums)
        start = [num for num in num_set if num-1 not in num_set]
        longest = 0
        for s in start:
            i = 0
            while s + i in num_set:
                i += 1
            if i > longest:
                longest = i
        
        return longest
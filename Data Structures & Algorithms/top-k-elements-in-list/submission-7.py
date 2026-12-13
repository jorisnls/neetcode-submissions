class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        frequency = defaultdict(int)
        buckets = [[] for _ in range(len(nums)+1)]
        res = []
        for num in nums:
            frequency[num] += 1
        for num, freq in frequency.items():
            buckets[freq].append(num)
        
        for i in range(len(buckets)-1, 0, -1):
            for num in buckets[i]:
                res.append(num)
                if len(res) == k:
                    return res

        
from sortedcontainers import SortedList

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = {}

        for num in nums:
            freq[num] = freq.get(num, 0) + 1

        pairs = list(freq.items())
        pairs.sort(key=lambda x: x[1], reverse=True)

        return [pairs[i][0] for i in range(k)]
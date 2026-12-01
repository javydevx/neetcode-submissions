from sortedcontainers import SortedList

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        nums_map = Counter(nums)

        sl = SortedList()

        for num, cnt in nums_map.items():
            sl.add((-cnt, num))

            if len(sl) > k:
                sl.pop()
        
        return [num for _, num in sl]
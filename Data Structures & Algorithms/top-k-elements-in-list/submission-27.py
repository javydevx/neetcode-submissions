from sortedcontainers import SortedList

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        nums_map = Counter(nums)

        s1 = SortedList()

        for num, cnt in nums_map.items():
            s1.add((-cnt, num))

            if len(s1) > k:
                s1.pop()
            
        return [num for _, num in s1]
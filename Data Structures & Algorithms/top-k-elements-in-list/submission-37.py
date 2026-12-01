class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        nums_map = Counter(nums)
        heap = []

        for num, cnt in nums_map.items():
            heapq.heappush(heap, (cnt, num))
        
            if len(heap) > k:
                heapq.heappop(heap)
        
        return [num for _, num in heap]
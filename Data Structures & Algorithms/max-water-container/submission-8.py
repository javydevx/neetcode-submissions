class Solution:
    def maxArea(self, heights: List[int]) -> int:
        n = len(heights)
        maxArea = 0

        left, right = 0, n - 1
        while left < right:
            height = min(heights[left], heights[right]) 
            width = right - left
            area = height * width
            maxArea = max(maxArea, area)
            
            if heights[left] <= heights[right]:
                left += 1
            else:
                right -= 1
        
        return maxArea
            
class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0
        
        nums.sort()
        longest, cnt = 1, 1

        for i in range(1, len(nums)):
            if nums[i] == nums[i - 1]:
                continue
            elif nums[i - 1] + 1 == nums[i]:
                cnt += 1
            else:
                cnt = 1

            longest = max(longest, cnt)

        return longest 
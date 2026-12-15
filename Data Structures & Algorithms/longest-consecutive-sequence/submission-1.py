class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if nums == []:
            return 0
        nums = sorted(set(nums))
        maxLen = 1
        tempMax = 1
        for i in range(len(nums)-1):
            if nums[i+1] - nums[i] == 1:
                tempMax += 1
            else:
                if tempMax > maxLen:
                    maxLen = tempMax
                    tempMax = 1
                tempMax = 1
        if tempMax > maxLen:
            maxLen = tempMax
        return maxLen
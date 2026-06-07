class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        prevNumIndex = 1
        for i in range(1,len(nums)):
            if nums[i] != nums[i - 1]:
                nums[prevNumIndex] = nums[i]
                prevNumIndex += 1
        return prevNumIndex
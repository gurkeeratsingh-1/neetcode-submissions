class Solution:
    def moveZeroes(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        for i in range(len(nums)):
            if nums[i] == 0:
                j = i
                while j < len(nums) and nums[j] == 0:
                    j += 1
                if j == len(nums):
                    nums[i] = nums[j-1]
                    nums[j-1] = 0
                else:
                    nums[i] = nums[j]
                    nums[j] = 0

class Solution:
    def rotate(self, nums: List[int], k: int) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        s = 0
        while s < (k%(len(nums))): 
            nums[:] = nums[-1:] + nums[:-1]
            s += 1            

        
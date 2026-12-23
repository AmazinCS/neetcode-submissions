class Solution:
    def moveZeroes(self, nums: List[int]) -> None:
        
        l = 0

        for i in range(len(nums)):
            if nums[i]:
                temp = nums[l]
                nums[l] = nums[i]
                nums[i] = temp
                l += 1
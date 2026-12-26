class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        multi = [1]*(len(nums))

        prefix = 1
        for i in range (len(nums)):
            multi[i] = prefix
            prefix *= nums[i]
        postfix = 1
        for i in range (len(nums)-1, -1, -1):
            multi[i] *= postfix
            postfix *= nums[i]
        return multi

            


            
            
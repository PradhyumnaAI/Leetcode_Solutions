class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        
        n = len(nums)
        positive_nums = [abs(x) for x in nums]
        positive_nums.sort()
        minimum = 10**5
        prod = 1
        for i in range (n-1,n-3,-1):
            prod *= positive_nums[i]
        
        prod *= minimum

        return abs(prod)
            


            

        
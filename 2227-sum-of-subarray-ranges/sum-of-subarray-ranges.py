class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        total = 0
        n = len(nums)
        
        for i in range(n):
            minn = maxx = nums[i]
            for j in range(i + 1, n):
                if nums[j] < minn:
                    minn = nums[j]
                elif nums[j] > maxx:
                    maxx = nums[j]
                total += maxx - minn
                
        return total
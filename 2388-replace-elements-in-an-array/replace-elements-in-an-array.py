class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        opr = dict(operations)
        pos = {num: idx for idx , num in enumerate(nums)}
        print(opr)
        
        for old , new in operations:
            idx = pos.pop(old)
            nums[idx] = new
            pos[new] = idx

        return nums
                
        return nums
        
class Solution:
    def missingMultiple(self, nums: List[int], k: int) -> int:
        a=len(nums)
        i=1
        while a>0:
            if i not in nums and i%k==0:
                return i
            else:
                i+=1
        
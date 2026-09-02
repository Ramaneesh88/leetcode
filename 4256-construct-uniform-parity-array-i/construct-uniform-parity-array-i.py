class Solution:
    def uniformArray(self, nums1: list[int]) -> bool:
        if len(nums1)==1:
            return True
        even=0
        odd=0
        for num in nums1:
            if num%2==0:
                even+=1
            else:
                odd+=1
        if odd==len(nums1):
            return True
        if even==len(nums1):
            return True
        if odd>0 and even>0:
            return True
        return False
    
        
class Solution:
    def minimumDifference(self, nums: List[int], k: int) -> int:
        nums.sort()
        total=float("inf")
        n=len(nums)
        l=0
        for r in range(n):
            if r-l==k:
                l+=1
            if r-l+1==k:
                total=min(total,nums[r]-nums[l])
        return total
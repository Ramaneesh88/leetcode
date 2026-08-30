class Solution:
    def numOfSubarrays(self, arr: List[int], k: int, threshold: int) -> int:
        n=len(arr)
        count=0
        total=0
        l=0
        for r in range(n):
            total+=arr[r]
            
            if r-l==k:
                total-=arr[l]
                l+=1
            if r-l+1==k:
                if total/k>=threshold:
                    count+=1
        return count


        
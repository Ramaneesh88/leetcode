class Solution:
    def countGoodSubstrings(self, s: str) -> int:
        n=len(s)
        count=0
        i=0
        temp=[]
        for j in range(n):
            temp.append(s[j])
            if len(temp)==3:
                if len(set(temp))==3:
                    count+=1
                temp.pop(i)
        return count
        
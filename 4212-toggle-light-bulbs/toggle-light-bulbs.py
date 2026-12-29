class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        a=[]
        for i in bulbs:
            if i in a:
                a.remove(i)
            else:
                a.append(i)
        return sorted(a)
        
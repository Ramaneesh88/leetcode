class Solution:
    def trafficSignal(self, timer: int) -> str:
        a=timer
        if a==0:
            return "Green"
        if a==30:
            return "Orange"
        if 30<a<=90:
            return "Red"
        else:
            return "Invalid"
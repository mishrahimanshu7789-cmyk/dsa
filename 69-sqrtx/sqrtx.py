class Solution(object):
    def mySqrt(self, x):
        low = 1
        high = x
        if x == 0:
            return x
        while low <= high:
            mid = (low + high)//2
            if (mid*mid < x):
                low = mid + 1
            elif (mid * mid == x):
                return mid 
            else :
                high = mid -1
        return high



        
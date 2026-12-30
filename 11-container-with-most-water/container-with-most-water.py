class Solution(object):
    def maxArea(self, height):
        j = len(height)-1
        best =0
        i=0
        while i<j:
            if (height[i]<height[j]):
                mul = height[i]*(abs(i-j))
                i= i+1
            else :
                mul= height[j]*abs((i-j))
                j= j-1
            if best ==0 or best<mul:
                best = mul
        return best
            
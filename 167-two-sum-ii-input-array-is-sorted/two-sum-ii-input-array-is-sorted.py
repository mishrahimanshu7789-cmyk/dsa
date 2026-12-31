class Solution(object):
    def twoSum(self, numbers, target):
        hash= {}
        for i in range(len(numbers)):
            diff = target - numbers[i]
            if diff in hash :
                return [hash[diff]+1,i+1]
            else :
                hash[numbers[i]]=i
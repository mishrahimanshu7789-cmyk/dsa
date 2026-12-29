class Solution(object):
    def twoSum(self, nums, target):
        prev = {}

        for i in range(len(nums)):
            diff = target - nums[i]

            if diff in prev:
                return [prev[diff], i]

            prev[nums[i]] = i

        
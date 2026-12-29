class Solution(object):
    def singleNumber(self, nums):
        r = 0
        for x in nums:
            r ^= x
        return r

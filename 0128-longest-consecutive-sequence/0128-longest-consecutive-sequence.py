class Solution(object):
    def longestConsecutive(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        values = set(nums)
        best = 0
        for n in values:
            # Only count from the start of a run.
            if n - 1 not in values:
                end = n + 1
                while end in values:
                    end += 1
                best = max(best, end - n)
        return best

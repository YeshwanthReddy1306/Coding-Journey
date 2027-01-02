class Solution(object):
    def maximumGap(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        n = len(nums)
        if n < 2:
            return 0
        lo, hi = min(nums), max(nums)
        if lo == hi:
            return 0
        # The answer is at least ceil((hi - lo) / (n - 1)), so with buckets
        # no wider than that, the gap always falls between two buckets.
        size = max(1, (hi - lo) // (n - 1))
        buckets = [None] * ((hi - lo) // size + 1)
        for x in nums:
            i = (x - lo) // size
            if buckets[i] is None:
                buckets[i] = [x, x]
            else:
                buckets[i][0] = min(buckets[i][0], x)
                buckets[i][1] = max(buckets[i][1], x)
        best, prev = 0, lo
        for b in buckets:
            if b is not None:
                best = max(best, b[0] - prev)
                prev = b[1]
        return best

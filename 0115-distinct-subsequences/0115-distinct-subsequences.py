class Solution(object):
    def numDistinct(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: int
        """
        # ways[j] = number of ways to form t[:j] from the part of s seen so far
        ways = [1] + [0] * len(t)
        for ch in s:
            # go right to left so each character of s is used at most once
            for j in range(len(t), 0, -1):
                if t[j - 1] == ch:
                    ways[j] += ways[j - 1]
        return ways[-1]

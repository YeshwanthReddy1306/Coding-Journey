class Solution(object):
    def wordBreak(self, s, wordDict):
        words = set(wordDict)
        lens = set(len(w) for w in words)
        dp = [False] * (len(s) + 1)
        dp[0] = True
        for i in range(1, len(s) + 1):
            for L in lens:
                if L <= i and dp[i - L] and s[i - L:i] in words:
                    dp[i] = True
                    break
        return dp[len(s)]

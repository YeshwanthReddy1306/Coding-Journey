class Solution(object):
    def wordBreak(self, s, wordDict):
        """
        :type s: str
        :type wordDict: List[str]
        :rtype: List[str]
        """
        words = set(wordDict)
        memo = {len(s): [""]}

        def build(start):
            # All sentences that can be formed from s[start:]
            if start in memo:
                return memo[start]
            result = []
            for end in range(start + 1, len(s) + 1):
                word = s[start:end]
                if word in words:
                    for rest in build(end):
                        result.append(word + (" " + rest if rest else ""))
            memo[start] = result
            return result

        return build(0)

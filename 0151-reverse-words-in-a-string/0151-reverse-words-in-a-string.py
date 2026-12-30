class Solution(object):
    def reverseWords(self, s):
        """
        :type s: str
        :rtype: str
        """
        # Scan from the right, slicing out one word at a time
        words = []
        i = len(s) - 1
        while i >= 0:
            if s[i] == ' ':
                i -= 1
                continue
            end = i
            while i >= 0 and s[i] != ' ':
                i -= 1
            words.append(s[i + 1:end + 1])
        return ' '.join(words)

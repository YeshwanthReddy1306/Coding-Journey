class Solution(object):
    def findLadders(self, beginWord, endWord, wordList):
        """
        :type beginWord: str
        :type endWord: str
        :type wordList: List[str]
        :rtype: List[List[str]]
        """
        unseen = set(wordList)
        if endWord not in unseen:
            return []
        unseen.discard(beginWord)
        letters = 'abcdefghijklmnopqrstuvwxyz'
        parents = {}
        level = [beginWord]

        # BFS one level at a time, remembering every shortest-path parent.
        while level and endWord not in parents:
            found = {}
            for word in level:
                for i in range(len(word)):
                    head, tail = word[:i], word[i + 1:]
                    for c in letters:
                        nxt = head + c + tail
                        if nxt in unseen:
                            found.setdefault(nxt, []).append(word)
            unseen.difference_update(found)
            parents.update(found)
            level = list(found)

        if endWord not in parents:
            return []

        # Walk back from endWord, so only useful words are explored.
        result = []
        path = [endWord]

        def backtrack(word):
            if word == beginWord:
                result.append(path[::-1])
                return
            for parent in parents[word]:
                path.append(parent)
                backtrack(parent)
                path.pop()

        backtrack(endWord)
        return result

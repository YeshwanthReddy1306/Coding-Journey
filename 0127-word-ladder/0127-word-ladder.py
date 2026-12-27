class Solution(object):
    def ladderLength(self, beginWord, endWord, wordList):
        """
        :type beginWord: str
        :type endWord: str
        :type wordList: List[str]
        :rtype: int
        """
        unseen = set(wordList)
        if endWord not in unseen:
            return 0
        unseen.discard(beginWord)
        unseen.discard(endWord)
        letters = 'abcdefghijklmnopqrstuvwxyz'
        front, back = {beginWord}, {endWord}
        steps = 1

        # Search from both ends, always expanding the smaller side.
        while front and back:
            if len(front) > len(back):
                front, back = back, front
            steps += 1
            nextFront = set()
            for word in front:
                for i in range(len(word)):
                    head, tail = word[:i], word[i + 1:]
                    for c in letters:
                        nxt = head + c + tail
                        if nxt in back:
                            return steps
                        if nxt in unseen:
                            unseen.discard(nxt)
                            nextFront.add(nxt)
            front = nextFront
        return 0

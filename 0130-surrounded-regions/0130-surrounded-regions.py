from collections import deque

class Solution(object):
    def solve(self, board):
        """
        :type board: List[List[str]]
        :rtype: None Do not return anything, modify board in-place instead.
        """
        if not board or not board[0]:
            return
        m, n = len(board), len(board[0])
        q = deque()
        for i in range(m):
            for j in (0, n - 1):
                if board[i][j] == 'O':
                    board[i][j] = 'S'
                    q.append((i, j))
        for j in range(n):
            for i in (0, m - 1):
                if board[i][j] == 'O':
                    board[i][j] = 'S'
                    q.append((i, j))
        while q:
            i, j = q.popleft()
            for x, y in ((i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)):
                if 0 <= x < m and 0 <= y < n and board[x][y] == 'O':
                    board[x][y] = 'S'
                    q.append((x, y))
        for i in range(m):
            for j in range(n):
                board[i][j] = 'O' if board[i][j] == 'S' else 'X'

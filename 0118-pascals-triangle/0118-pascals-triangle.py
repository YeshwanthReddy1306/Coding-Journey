class Solution(object):
    def generate(self, numRows):
        """
        :type numRows: int
        :rtype: List[List[int]]
        """
        rows = [[1]]
        while len(rows) < numRows:
            prev = rows[-1]
            middle = [prev[i] + prev[i + 1] for i in range(len(prev) - 1)]
            rows.append([1] + middle + [1])
        return rows

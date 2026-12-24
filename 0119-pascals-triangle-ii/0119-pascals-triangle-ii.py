class Solution(object):
    def getRow(self, rowIndex):
        """
        :type rowIndex: int
        :rtype: List[int]
        """
        # C(n, k) = C(n, k - 1) * (n - k + 1) / k, always an exact division
        row = [1]
        for k in range(1, rowIndex + 1):
            row.append(row[-1] * (rowIndex - k + 1) // k)
        return row

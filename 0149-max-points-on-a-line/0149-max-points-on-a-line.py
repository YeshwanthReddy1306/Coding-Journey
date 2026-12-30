class Solution(object):
    def maxPoints(self, points):
        """
        :type points: List[List[int]]
        :rtype: int
        """
        def gcd(a, b):
            while b:
                a, b = b, a % b
            return a

        best = min(len(points), 1)
        for i in range(len(points)):
            x1, y1 = points[i]
            slopes = {}
            for j in range(i + 1, len(points)):
                dx = points[j][0] - x1
                dy = points[j][1] - y1
                # Store the slope as a reduced fraction to avoid float errors
                g = gcd(abs(dx), abs(dy))
                dx //= g
                dy //= g
                if dx < 0 or (dx == 0 and dy < 0):
                    dx, dy = -dx, -dy
                slopes[(dx, dy)] = slopes.get((dx, dy), 0) + 1
                best = max(best, slopes[(dx, dy)] + 1)
        return best

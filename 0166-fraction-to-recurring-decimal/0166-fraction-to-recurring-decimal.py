class Solution(object):
    def fractionToDecimal(self, numerator, denominator):
        """
        :type numerator: int
        :type denominator: int
        :rtype: str
        """
        if numerator == 0:
            return "0"
        sign = "-" if (numerator < 0) != (denominator < 0) else ""
        n, d = abs(numerator), abs(denominator)
        whole, rem = divmod(n, d)
        if rem == 0:
            return sign + str(whole)
        digits = []
        seen = {}  # remainder -> index of the digit it produces
        while rem and rem not in seen:
            seen[rem] = len(digits)
            digit, rem = divmod(rem * 10, d)
            digits.append(str(digit))
        if rem:
            i = seen[rem]
            frac = "".join(digits[:i]) + "(" + "".join(digits[i:]) + ")"
        else:
            frac = "".join(digits)
        return sign + str(whole) + "." + frac

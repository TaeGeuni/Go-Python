class Solution:
    def canAliceWin(self, n: int) -> bool:
        res = False
        number = 10

        while n >= number:
            n -= number
            res = not res
            number -= 1

        return res

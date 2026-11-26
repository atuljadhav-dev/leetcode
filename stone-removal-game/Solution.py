class Solution:
    def canAliceWin(self, n: int) -> bool:
        a = False
        m = 10  # max can remove
        while n > 0 and n >= m:
            n -= m  # remove the stone
            m -= 1  # reduce the capacity
            a = (
                not a
            )  # flip the res if alice removes last the a will store the True else False
        return a

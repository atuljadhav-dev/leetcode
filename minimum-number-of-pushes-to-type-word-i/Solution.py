class Solution:
    def minimumPushes(self, word: str) -> int:
        n = len(word)
        res = 0
        # if n>=24:
        #     res=48+(n%24)*4
        # elif n>=16:
        #     res=24+(n%16)*3
        # elif n>=8:
        #     res=8+(n%8)*2
        # else:
        #     res=n
        q=n//8
        r=n%8
        return 8 * (q * (q + 1) // 2) + r * (q + 1)
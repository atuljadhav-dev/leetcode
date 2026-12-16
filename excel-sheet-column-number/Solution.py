class Solution:
    def titleToNumber(self, columnTitle: str) -> int:
        i=0
        res=0
        for ch in columnTitle[::-1]:
            digit=ord(ch)-64
            res+=digit*26**i
            i+=1
        return res

        # n=len(columnTitle)
        # i=0
        # res=0
        # while i<n:
        #     ch=ord(columnTitle[i])-64
        #     res+=ch*(26**(n-i-1))
        #     i+=1
        # return res

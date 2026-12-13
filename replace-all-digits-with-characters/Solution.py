class Solution:
    def replaceDigits(self, s: str) -> str:
        char=list(s)
        for i in range(1,len(char),2):
            # char[i]=chr(ord(char[i-1])+int(s[i]))
            char[i] = chr(ord(char[i - 1]) + ord(char[i]) - 48)
        return "".join(char)
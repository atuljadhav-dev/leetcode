class Solution:
    def convertToTitle(self, columnNumber: int) -> str:
        column = ""
        while columnNumber > 26:
            columnNumber -= 1
            column = chr(65 + columnNumber % 26) + column
            columnNumber //= 26
        if columnNumber > 0:
            column = chr(64 + columnNumber) + column
        return column

class Solution:
    def firstPalindrome(self, words: list[str]) -> str:
        def pallindrome(s):
            left=0
            right=len(s)-1
            while left<right:
                if s[left]!=s[right]:
                    return False
                left+=1
                right-=1
            return True
        for s in words:
            if s==s[::-1]:
            # if pallindrome(s):
                return s
        return ""
        
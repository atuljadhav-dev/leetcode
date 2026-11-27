class Solution:
    def reverseWords(self, s: str) -> str:
        chars = list(s)
        n = len(chars)
        start = 0

        for end in range(n + 1):
            if end == n or chars[end] == " ":
                l, r = start, end - 1
                while l < r:
                    chars[l], chars[r] = chars[r], chars[l]
                    l += 1
                    r -= 1
                start = end + 1

        return "".join(chars)
        return " ".join([i[::-1] for i in s.split()])

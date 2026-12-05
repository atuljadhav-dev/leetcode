class Solution:
    def resultingString(self, s: str) -> str:
        stack = []
        for ch in s:
            if not stack:
                stack.append(ch)
                continue
            abs_diff = abs(ord(ch) - ord(stack[-1]))
            if abs_diff == 1 or abs_diff == 25:
                stack.pop()
            else:
                stack.append(ch)
        return "".join(stack)

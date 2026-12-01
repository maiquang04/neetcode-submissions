class Solution:
    def decodeString(self, s: str) -> str:
        stack = []
        num = 0
        curr = ""

        for c in s:
            if c.isdigit():
                num = 10 * num + int(c)
            elif c == "[":
                stack.append((curr, num))
                num = 0
                curr = ""
            elif c == "]":
                prev, repeat = stack.pop()
                curr = prev + curr * repeat
            else:
                curr += c

        return curr

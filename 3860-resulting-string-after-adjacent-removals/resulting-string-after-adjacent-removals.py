class Solution:
    def resultingString(self, s: str) -> str:
        stack = []

        for ch in s:
            if len(stack) > 0:
                top_ord = ord(stack[len(stack) - 1])
                curr_ord = ord(ch)
                diff = top_ord - curr_ord
                if diff < 0:
                    diff = -diff

                if diff == 1 or diff == 25:
                    stack.pop()
                    continue

            stack.append(ch)

        result = ""
        for ch in stack:
            result = result + ch

        return result
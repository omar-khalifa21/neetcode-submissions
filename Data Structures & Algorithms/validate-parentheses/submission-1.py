class Solution:
    def isValid(self, s: str) -> bool:
        if len(s) % 2 != 0:
            return False

        track = []
        pairs = {')': '(', ']': '[', '}': '{'}

        for c in s:
            if c in pairs:
                if not track or track[-1] != pairs[c]:
                    return False
                track.pop()
            else:
                track.append(c)

        return not track
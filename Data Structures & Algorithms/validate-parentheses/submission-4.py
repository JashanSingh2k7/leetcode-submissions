class Solution:
    def isValid(self, s: str) -> bool:
        ls = []
        mapping = {')': '(', "}":"{", "]":"["}

        for i in range(len(s)):
            if s[i] not in mapping:
                ls.append(s[i])
            else:
                if len(ls) > 0 and ls[-1] == mapping[s[i]]:
                    ls.pop()
                else:
                    return False

        if len(ls) > 0 : return False

        return True
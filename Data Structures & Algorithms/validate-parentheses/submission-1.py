class Solution:
    def isValid(self, s: str) -> bool:
        st = []
        hMap = {
            "}": "{",
            "]": "[",
            ")": "(",
        }

        for x in s:
            if x in hMap.values():
                st.append(x)
            elif x in hMap.keys():
                if not st or st.pop() != hMap.get(x):
                    return False

        if len(st) != 0:
            return False

        return True
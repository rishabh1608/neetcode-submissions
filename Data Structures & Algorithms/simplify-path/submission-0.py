class Solution:
    def simplifyPath(self, path: str) -> str:
        stack = []
        arr = path.split("/")
        print(arr)
        def isWord(word: str) -> bool:
            return bool(re.search(r"[A-Za-z0-9_]", word))
        
        for x in arr:
            if x == '..' and stack:
                stack.pop()
            elif isWord(x) or (x.replace(".", "") == "" and len(x) > 2):
                stack.append(x)
            
        res = "/".join(stack)

        return "/"+res
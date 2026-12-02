class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        res = []
        def valid(s:str):
            stack = []
            for ch in s:
                if ch == "(":
                    stack.append(ch)
                elif ch == ")":
                    if len(stack) == 0:
                        return False
                    stack.pop()
            if len(stack) == 0:
                return True
            return False

        def backt(s:str):
            if len(s) == 2*n:
                if valid(s):
                    res.append(s)
                return
            backt(s + '(')
            backt(s + ')')
        backt("")
        return res
                
        
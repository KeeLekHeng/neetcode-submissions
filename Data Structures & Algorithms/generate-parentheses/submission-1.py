class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        
        # (( > )) any point in time, up to n
        # n = 0 then empty array la

        res = []

        def dfs(cOpen, cClose, curr):
            if (cOpen + cClose) == 2*n:
                res.append(curr)
                return

            if cOpen < n:
                dfs(cOpen + 1, cClose, curr + "(")
            
            if cOpen > cClose:
                dfs(cOpen , cClose + 1, curr + ")")

        
        

        dfs(0, 0, "")
        return res
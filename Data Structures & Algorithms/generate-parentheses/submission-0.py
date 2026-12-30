class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        res = []
        def dfs(left, right, seq):
            if right < left:
                return
            if left == right == 0:
                res.append("".join(seq))
            if left > 0:
                seq.append('(')
                dfs(left - 1, right, seq)
                seq.pop()
            if right > 0:
                seq.append(')')
                dfs(left, right - 1, seq)
                seq.pop()
        dfs(n-1, n, ['('])
        return res
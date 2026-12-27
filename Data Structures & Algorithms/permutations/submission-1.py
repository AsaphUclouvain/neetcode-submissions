class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res = []
        n = len(nums)
        def backtrack(visited: list[bool], lst: list[int]):
            if all(visited[i] for i in range(n)):
                res.append(list(lst))
                return
            for i in range(n):
                if not visited[i]:
                    visited[i] = True
                    lst.append(nums[i])
                    backtrack(visited, lst)
                    visited[i] = False
                    lst.pop()
        backtrack([False for i in range(n)], [])
        return res
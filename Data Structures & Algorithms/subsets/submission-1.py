class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        res = []
        def backtrack(start, lst):
            if start >= len(nums):
                res.append(list(lst))
                return
            lst.append(nums[start])
            backtrack(start+1, lst)
            lst.pop()
            backtrack(start+1, lst)
        backtrack(0, [])
        return res
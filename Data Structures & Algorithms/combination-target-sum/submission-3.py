class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []
        def bt(start, s, lst):
            if s == target:
                res.append(list(lst))
            else:
                for i in range(start, len(nums)):
                    if s + nums[i] > target:
                        return
                    lst.append(nums[i])
                    bt(i, s + nums[i], lst)
                    lst.pop()
        nums.sort()
        bt(0, 0, [])
        return res

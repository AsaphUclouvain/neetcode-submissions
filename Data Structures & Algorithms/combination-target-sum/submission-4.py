class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []
        def bt(start, s, seq):
            if s == target:
                res.append(list(seq))
            else:
                for i in range(start, len(nums)):
                    if s + nums[i] > target:
                        return
                    seq.append(nums[i])
                    bt(i, s + nums[i], seq)
                    seq.pop()
        nums.sort()
        bt(0, 0, [])
        return res

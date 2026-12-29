class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        res = []
        visited = set()
        def bt(start, seq):
            if start >= len(nums):
                if str(seq) not in visited:
                    res.append(list(seq))
                    visited.add(str(seq))
            for i in range(start, len(nums)):
                if i > start and nums[i] == nums[i - 1]:
                    continue
                bt(i+1, seq)
                seq.append(nums[i])
                bt(i+1, seq)
                seq.pop()
        nums.sort()
        bt(0, [])
        return res

class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        res = []
        visited = set()
        def bt(start, seq):
            if start >= len(nums) - 1:
                if str(seq) not in visited:
                    res.append(list(seq))
                    visited.add(str(seq))
            for i in range(start+1, len(nums)):
                if i > start + 1 and nums[i] == nums[i - 1]:
                    continue
                bt(i, seq)
                seq.append(nums[i])
                bt(i, seq)
                seq.pop()
        nums.sort()
        bt(-1, [])
        return res

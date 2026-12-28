class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        res = []
        n = len(candidates)
        def bt(start, s, seq):
            if s == target:
                res.append(list(seq))
            else:
                for i in range(start+1, n):
                    if i > start + 1 and candidates[i] == candidates[i - 1]:
                        continue
                    if s + candidates[i] > target:
                        return
                    seq.append(candidates[i])
                    bt(i, s + candidates[i], seq)
                    seq.pop()
        candidates.sort()
        bt(-1, 0, [])
        return res

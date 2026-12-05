class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort()
        last = intervals[0]
        count = 0
        for interval in intervals[1:]:
            if last[1] > interval[0]:
                count += 1
                if last[1] > interval[1]:
                    last = interval
            else:
                last = interval
        return count
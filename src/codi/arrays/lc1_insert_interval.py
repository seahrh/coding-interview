"""
57. Insert Interval https://leetcode.com/problems/insert-interval/description/

You are given an array of non-overlapping intervals `intervals`
where intervals[i] = [starti, endi] represent the start and the end of the ith interval and
intervals is sorted in ascending order by starti.
You are also given an interval newInterval = [start, end] that represents the start and end of another interval.
Insert newInterval into intervals such that intervals is still sorted in ascending order by starti and
intervals still does not have any overlapping intervals (merge overlapping intervals if necessary).
Return intervals after the insertion.
Example 1:
Input: intervals = [[1,3],[6,9]], newInterval = [2,5]
Output: [[1,5],[6,9]]
Example 2:
Input: intervals = [[1,2],[3,5],[6,7],[8,10],[12,16]], newInterval = [4,8]
Output: [[1,2],[3,10],[12,16]]
Explanation: Because the new interval [4,8] overlaps with [3,5],[6,7],[8,10].
Constraints:
0 <= intervals.length <= 10^4
intervals[i].length == 2
0 <= starti <= endi <= 10^5
intervals is sorted by starti in ascending order.
newInterval.length == 2
0 <= start <= end <= 10^5

SOLUTION
Loop through intervals, add all intervals before newInterval, merge all that overlap, then add the remaining.
Time O(N)
Space O(1)
"""

from typing import List


class Solution:
    def insert(
        self, intervals: List[List[int]], newInterval: List[int]
    ) -> List[List[int]]:
        res = []
        i, n = 0, len(intervals)

        # 1. Add all intervals that end before newInterval starts
        while i < n and intervals[i][1] < newInterval[0]:
            res.append(intervals[i])
            i += 1

        # 2. Merge all overlapping intervals to newInterval
        while i < n and intervals[i][0] <= newInterval[1]:
            newInterval[0] = min(newInterval[0], intervals[i][0])
            newInterval[1] = max(newInterval[1], intervals[i][1])
            i += 1
        res.append(newInterval)

        # 3. Add the remaining intervals
        while i < n:
            res.append(intervals[i])
            i += 1

        return res

    def my_solution(
        self, intervals: list[list[int]], newInterval: list[int]
    ) -> list[list[int]]:
        # Self-written submission accepted (2026-12-21)
        res = []
        b = newInterval
        for a in intervals:
            if a[1] < newInterval[0]:
                res.append(a)
                continue
            if a[0] > newInterval[1]:
                if len(b) != 0:
                    res.append(b)
                    b = []
                res.append(a)
                continue
            b = [min(a[0], b[0]), max(a[1], b[1])]
        if len(b) != 0:
            res.append(b)
        return res

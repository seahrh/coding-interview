"""
994. Rotting Oranges https://leetcode.com/problems/rotting-oranges/description/

You are given an m x n grid where each cell can have one of three values:
0 representing an empty cell,
1 representing a fresh orange, or
2 representing a rotten orange.
Every minute, any fresh orange that is 4-directionally adjacent to a rotten orange becomes rotten.
Return the minimum number of minutes that must elapse until no cell has a fresh orange.
If this is impossible, return -1.
Example 1:
Input: grid = [[2,1,1],[1,1,0],[0,1,1]]
Output: 4
Example 2:
Input: grid = [[2,1,1],[0,1,1],[1,0,1]]
Output: -1
Explanation: The orange in the bottom left corner (row 2, column 0) is never rotten, because rotting only happens 4-directionally.
Example 3:
Input: grid = [[0,2]]
Output: 0
Explanation: Since there are already no fresh oranges at minute 0, the answer is just 0.
Constraints:
m == grid.length
n == grid[i].length
1 <= m, n <= 10
grid[i][j] is 0, 1, or 2.

SOLUTION
Multi-Source BFS
The problem spreads rot simultaneously to fresh oranges that are adjacent horizontally or vertically, one step per minute. Your code models that with a queue:
1.  Minute 0: Count the fresh oranges and enqueue all initially rotten oranges.
    They all start spreading at the same time.
2.  One wave per round: sz = len(q) snapshots the number of oranges that can spread rot in this round.
    Newly rotten oranges go to the back of the queue, but for _ in range(sz) prevents them from spreading until the next round.
3.  Mark when enqueuing: Setting grid[a][b] = 2 immediately prevents two rotten neighbors from enqueuing the same orange or decrementing fresh twice.
4.  Count only rounds that spread: spread prevents the final round from adding an extra minute when nothing new rots.
    If the queue empties and fresh > 0, those remaining oranges are unreachable, so you return -1.

For example, in [2, 1, 1, 1, 2], the two ends rot the oranges next to them at minute 1.
Those oranges then rot the middle one at minute 2. The middle orange is reached from both sides, but it is enqueued only once.

Why this gives the minimum:
BFS reaches each fresh orange in order of its shortest distance from any initially rotten orange.
Each step takes one minute, so if all oranges are reachable, the last orange to rot determines the answer.
Your code tracks time by queue layer, not by storing a timestamp with each orange.

Time and space complexity
Time: Θ(mn).
- The initial scan inspects all mn cells.
- During BFS, each orange is enqueued and dequeued at most once, and each dequeue checks four neighbors.
- A cell can be checked multiple times by neighboring oranges; the key is that it is processed from the queue at most once.
Auxiliary space: Θ(mn) worst case.
- If the entire grid is already rotten, the initial scan puts all mn coordinates into the queue before BFS starts.
- Marking the grid in place avoids a separate visited set, but it does mutate the input.
"""

from collections import deque


class Solution:
    def orangesRotting(self, grid: list[list[int]]) -> int:
        m, n = len(grid), len(grid[0])
        directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]
        fresh = 0
        q = deque()
        for i in range(m):
            for j in range(n):
                if grid[i][j] == 1:
                    fresh += 1
                    continue
                if grid[i][j] == 2:
                    q.append((i, j))
        res = 0
        while len(q) != 0 and fresh > 0:
            sz = len(q)
            spread = False
            for _ in range(sz):
                i, j = q.popleft()
                for d in directions:
                    a, b = i + d[0], j + d[1]
                    if 0 <= a < m and 0 <= b < n and grid[a][b] == 1:
                        fresh -= 1
                        grid[a][b] = 2
                        spread = True
                        q.append((a, b))
            if spread:
                res += 1
        if fresh > 0:
            return -1
        return res

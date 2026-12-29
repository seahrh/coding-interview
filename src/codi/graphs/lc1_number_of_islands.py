"""
200. Number of Islands https://leetcode.com/problems/number-of-islands/description/

Given an m x n 2D binary grid grid which represents a map of '1's (land) and '0's (water), return the number of islands.
An island is surrounded by water and is formed by connecting adjacent lands horizontally or vertically.
You may assume all four edges of the grid are all surrounded by water.
Example 1:
Input: grid = [
  ["1","1","1","1","0"],
  ["1","1","0","1","0"],
  ["1","1","0","0","0"],
  ["0","0","0","0","0"]
]
Output: 1
Example 2:
Input: grid = [
  ["1","1","0","0","0"],
  ["1","1","0","0","0"],
  ["0","0","1","0","0"],
  ["0","0","0","1","1"]
]
Output: 3
Constraints:
m == grid.length
n == grid[i].length
1 <= m, n <= 300
grid[i][j] is '0' or '1'.

SOLUTION
Time: Θ(mn)
The outer loops inspect every cell, so the solution takes at least Θ(mn) time even if the grid is all water.
Each land cell triggers dfs at most once: you mark it "2" before checking its neighbors,
 and subsequent calls only enter cells marked "1". Each call checks exactly four neighbors, so all DFS calls combined add at most O(mn) work.

Auxiliary space: Θ(mn) in the worst case
Marking the grid in place avoids a separate visited set, but the recursive call stack still uses one frame per active dfs call.
DFS reaches all mn cells before any call returns, so the stack reaches Θ(mn) depth.
The other variables and the four-entry directions list use O(1) space.
"""

from typing import List


class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        rows, cols = len(grid), len(grid[0])
        visited = [[0] * cols for _ in range(rows)]
        directions = ((0, 1), (0, -1), (1, 0), (-1, 0))

        def dfs(i: int, j: int) -> None:
            if visited[i][j] == 1:
                return
            visited[i][j] = 1
            for d in directions:
                a, b = i + d[0], j + d[1]
                if 0 <= a < rows and 0 <= b < cols and grid[a][b] == "1":
                    dfs(a, b)

        res = 0
        for i in range(rows):
            for j in range(cols):
                # explore the rest of the island and mark as visited
                if grid[i][j] == "1" and visited[i][j] == 0:
                    res += 1
                    dfs(i, j)
        return res

    def numIslandsMarkingGridInPlace(self, grid: List[List[str]]) -> int:
        m, n = len(grid), len(grid[0])
        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]

        def dfs(i, j) -> None:
            nonlocal grid
            grid[i][j] = "2"
            for d in directions:
                a, b = i + d[0], j + d[1]
                if 0 <= a < m and 0 <= b < n and grid[a][b] == "1":
                    dfs(a, b)

        res = 0
        for i in range(m):
            for j in range(n):
                if grid[i][j] == "1":
                    res += 1
                    dfs(i, j)
        return res

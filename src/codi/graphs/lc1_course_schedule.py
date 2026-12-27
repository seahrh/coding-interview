"""
207. Course Schedule https://leetcode.com/problems/course-schedule/description/

There are a total of numCourses courses you have to take, labeled from 0 to numCourses - 1.
You are given an array prerequisites where
prerequisites[i] = [ai, bi] indicates that you must take course bi first if you want to take course ai.
For example, the pair [0, 1], indicates that to take course 0 you have to first take course 1.
Return true if you can finish all courses. Otherwise, return false.
Example 1:
Input: numCourses = 2, prerequisites = [[1,0]]
Output: true
Explanation: There are a total of 2 courses to take.
To take course 1 you should have finished course 0. So it is possible.
Example 2:
Input: numCourses = 2, prerequisites = [[1,0],[0,1]]
Output: false
Explanation: There are a total of 2 courses to take.
To take course 1 you should have finished course 0, and to take course 0 you should also have finished course 1. So it is impossible.
Constraints:
1 <= numCourses <= 2000
0 <= prerequisites.length <= 5000
prerequisites[i].length == 2
0 <= ai, bi < numCourses
All the pairs prerequisites[i] are unique.

SOLUTION
Why Standard 2-State Tracking Fails
In an undirected graph, a simple boolean (visited vs. unvisited) is enough to detect cycles.
In a directed graph like Course Schedule, two separate paths can legitimately point
to the same downstream course without creating a cycle (a "diamond" dependency).
False Positives without State 2:
If you only mark nodes as "visited," reaching a safe node from a second branch looks identical to looping back into your current path.
Redundant Work without State 2:
If you reset nodes back to "unvisited" after exploring a branch,
you re-evaluate the same safe subgraphs repeatedly, causing O(VE) exponential blowup instead of O(V + E).

3-State DFS Cycle Detection
- Build a directed adjacency list where edge `b -> a` means `b` unlocks `a`.
- Track node states to detect back-edges (cycles) and memoize safe subgraphs:
  - 0 (Unvisited): Not yet explored.
  - 1 (Visiting):  Currently on the active recursion stack.
  - 2 (Visited):   Completely explored; guaranteed cycle-free downstream.
- If DFS encounters a neighbor in state `1`, a cycle exists -> return `False`.
- If DFS encounters a neighbor in state `2`, skip it (already verified safe).
  The course and all of its downstream prerequisites have been completely explored with zero cycles found.
  Encountering a neighbor in State 2 allows DFS to skip it immediately, acting as memoization.

Complexity:
- Time:  O(V + E), where V = numCourses and E = len(prerequisites).
         Each node and directed edge is processed at most once.
- Space: O(V + E) for the adjacency list, O(V) for the state array, and
         O(V) worst-case recursion call stack depth.
"""

from typing import List


class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        # Build adjacency list for dependency graph
        adj: List[List[int]] = [[] for _ in range(numCourses)]
        for a, b in prerequisites:
            if a == b:
                return False  # Self-loop (not allowed), causes cycle immediately
            adj[b].append(a)

        # 0 = unvisited, 1 = visiting (on current stack), 2 = visited (safe)
        vis: List[int] = [0] * numCourses

        def cycle(s: int) -> bool:
            vis[s] = 1  # Mark node as active on the current DFS path
            for i in adj[s]:
                if vis[i] == 0 and cycle(
                    i
                ):  # Cycle found deeper in an unvisited branch
                    return True
                if vis[i] == 1:  # Back-edge to an active ancestor; cycle found
                    return True
            vis[s] = 2  # All downstream paths are safe; memoize as visited
            return False

        for i in range(numCourses):
            # Adding vis[i] == 0 in the outer loop avoids an extra function call overhead
            # for nodes already marked 2 by earlier traversals.
            if vis[i] == 0 and cycle(i):
                return False
        return True

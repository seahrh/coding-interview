"""
102. Binary Tree Level Order Traversal https://leetcode.com/problems/binary-tree-level-order-traversal/description/

Given the root of a binary tree, return the level order traversal of its nodes' values.
(i.e., from left to right, level by level).
Example 1:
Input: root = [3,9,20,null,null,15,7]
Output: [[3],[9,20],[15,7]]
Example 2:
Input: root = [1]
Output: [[1]]
Example 3:
Input: root = []
Output: []
Constraints:
The number of nodes in the tree is in the range [0, 2000].
-1000 <= Node.val <= 1000

SOLUTION
Let N be the number of nodes and W be the maximum number of nodes on any one level.
Time O(N)
- Each node is enqueued and dequeued once.
- Checking its two children takes constant time, and list appends are amortized O(1).
- The inner loop runs N times in total, not N times per level.
Space O(W)
- The queue holds exactly one level at the start of each outer iteration.
- During the inner loop, it can hold parts of two adjacent levels, but never more than 2W nodes.
References
- https://leetcode.com/problems/binary-tree-level-order-traversal/solutions/3169565/solution/
"""

from collections import deque
from typing import Deque, List, Optional

from codi.trees import TreeNode


class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        res: List[List[int]] = []
        if root is None:
            return res
        q: Deque = deque([root])  # bfs for level order traversal
        while len(q) != 0:
            lv = []
            n = len(q)  # at this point, all nodes in queue belong to same level
            for _ in range(n):
                c = q.popleft()
                if c.left is not None:
                    q.append(c.left)
                if c.right is not None:
                    q.append(c.right)
                lv.append(c.val)
            res.append(lv)
        return res

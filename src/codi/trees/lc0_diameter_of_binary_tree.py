# flake8: noqa
# TODO remove the flake8 lint ignore after upgrading to new lint tool
"""
543. Diameter of Binary Tree https://leetcode.com/problems/diameter-of-binary-tree/description/

Given the root of a binary tree, return the length of the diameter of the tree.
The diameter of a binary tree is the length of the longest path between any two nodes in a tree.
This path may or may not pass through the root.
The length of a path between two nodes is represented by the number of edges between them.
Example 1:
Input: root = [1,2,3,4,5]
Output: 3
Explanation: 3 is the length of the path [4,2,1,3] or [5,2,1,3].
Example 2:
Input: root = [1,2]
Output: 1
Constraints:
The number of nodes in the tree is in the range [1, 10^4].
-100 <= Node.val <= 100

SOLUTION
A subtree may have a larger diameter than its ancestor, as the ancestor subtree can be skewed/lopsided.
Hence the longest path may not pass through the root.
DFS find the max diameter at every node.

You don’t need +2 because dfs(root.left) counts nodes starting at the left child,
and that count already equals the number of edges from the current root down that branch.
The same is true on the right.
Trace the smallest example
	A
   / \
  B   C

At B, both children are None, so dfs(B) returns 1 + max(0, 0) = 1.
That 1 means one node on the downward path starting at B.
Back at A, lef = 1 means one edge from A down to B.
Likewise, rig = 1 means one edge from A down to C. So the path B → A → C has lef + rig = 2 edges.
Adding +2 would count A → B and A → C twice.
The same logic works for a longer branch: in A → B → D, dfs(B) returns 2 because it counts the nodes B and D.
From A, those two nodes are reached by exactly two edges: A → B and B → D.
If a child is missing, dfs(None) returns 0, correctly contributing zero edges.
Why the two lines do different things
res = max(res, lef + rig) checks the longest path whose highest node is the current root.
That path can use both branches.
return 1 + max(lef, rig) gives the parent the longest downward path starting at the current root, counted in nodes.
It picks one branch because a path coming down from the parent cannot take both without revisiting the current node.
The problem counts the diameter in edges, and the longest path need not pass through the tree’s overall root.
Your code handles that by updating res at every node:
every path has a highest node, so the longest path is considered when DFS processes that node.

References
- https://leetcode.com/problems/diameter-of-binary-tree/solutions/1515564/python-easy-to-understand-solution-w-explanation/
"""  # noqa: E101, W191

from typing import Optional

from codi.trees import TreeNode


class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        res = 0

        def dfs(root: Optional[TreeNode]) -> int:
            """Find the max depth of the subtree."""
            nonlocal res
            if root is None:
                return 0
            lef = dfs(root.left)
            rig = dfs(root.right)
            # diameter of this subtree; path passes through the root of this subtree
            res = max(res, lef + rig)
            return 1 + max(lef, rig)

        dfs(root)
        return res

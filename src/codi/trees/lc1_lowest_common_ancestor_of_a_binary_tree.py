"""
236. Lowest Common Ancestor of a Binary Tree https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-tree/description/

Given a binary tree, find the lowest common ancestor (LCA) of two given nodes in the tree.
According to the definition of LCA on Wikipedia:
“The lowest common ancestor is defined between two nodes p and q as the lowest node in T
that has both p and q as descendants (where we allow a node to be a descendant of itself).”
Example 1:
Input: root = [3,5,1,6,2,0,8,null,null,7,4], p = 5, q = 1
Output: 3
Explanation: The LCA of nodes 5 and 1 is 3.
Example 2:
Input: root = [3,5,1,6,2,0,8,null,null,7,4], p = 5, q = 4
Output: 5
Explanation: The LCA of nodes 5 and 4 is 5, since a node can be a descendant of itself according to the LCA definition.
Example 3:
Input: root = [1,2], p = 1, q = 2
Output: 1
Constraints:
The number of nodes in the tree is in the range [2, 105].
-10^9 <= Node.val <= 10^9
All Node.val are unique.
p != q
p and q will exist in the tree.

SOLUTION
Time O(N): Visit every node once
Space O(H): Recursion stack depth (H is tree height)
In a balanced tree, H=lg N. In a skewed tree, H=N
References
- https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-tree/solutions/4425847/clean-solution/
"""

from codi.trees import TreeNode


class Solution:
    def lowestCommonAncestor(
        self, root: TreeNode | None, p: TreeNode | None, q: TreeNode | None
    ) -> TreeNode | None:
        # compare only the root of subtrees because all node.val are unique
        if root is None or root.val == p.val or root.val == q.val:
            return root
        lef = self.lowestCommonAncestor(root.left, p, q)
        rig = self.lowestCommonAncestor(root.right, p, q)
        # p and q will exist in the tree.
        if lef is None:
            return rig
        if rig is None:
            return lef
        return root

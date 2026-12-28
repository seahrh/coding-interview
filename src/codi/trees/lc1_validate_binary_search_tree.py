"""
98. Validate Binary Search Tree https://leetcode.com/problems/validate-binary-search-tree/description/

Given the root of a binary tree, determine if it is a valid binary search tree (BST).
A valid BST is defined as follows:
The left subtree of a node contains only nodes with keys less than the node's key.
The right subtree of a node contains only nodes with keys greater than the node's key.
Both the left and right subtrees must also be binary search trees.
Example 1:
Input: root = [2,1,3]
Output: true
Example 2:
Input: root = [5,1,4,null,null,3,6]
Output: false
Explanation: The root node's value is 5 but its right child's value is 4.
Constraints:
The number of nodes in the tree is in the range [1, 10^4].
-2^31 <= Node.val <= 2^31 - 1

SOLUTION
Recursive preorder DFS with boundary propagation.
Time complexity: O(N), optimal.
Space complexity: O(H), which is O(log N) for balanced trees and O(N) for skewed trees.
Correctness: Each node is validated against constraints inherited from all its ancestors.

Alternative: Inorder DFS traversal
A fundamental property of BSTs is:
An inorder traversal of a valid BST produces a strictly increasing sequence of values.
An inorder traversal visits nodes in this order:
Left subtree
Current node
Right subtree
We can validate the BST by ensuring that every visited value is greater than the previously visited value.

References
- https://leetcode.com/problems/validate-binary-search-tree/solutions/3169560/solution/
"""

from typing import Optional

from codi.trees import TreeNode


class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        """Recursive preorder DFS with boundary propagation."""

        def preorder_dfs(node, lower, upper):
            if node is None:
                return True
            if not lower < node.val < upper:
                return False
            return preorder_dfs(node.left, lower, node.val) and preorder_dfs(
                node.right, node.val, upper
            )

        return preorder_dfs(root, float("-inf"), float("inf"))

    def isValidBSTAlternative(self, root: Optional[TreeNode]) -> bool:
        """Inorder DFS traversal"""
        prev = None

        def inorder_dfs(node):
            nonlocal prev
            if node is None:
                return True
            if not inorder_dfs(node.left):
                return False
            if prev is not None and node.val <= prev:
                return False
            prev = node.val
            return inorder_dfs(node.right)

        return inorder_dfs(root)

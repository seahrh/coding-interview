"""
46. Permutations https://leetcode.com/problems/permutations/description/

Given an array nums of distinct integers, return all the possible permutations. You can return the answer in any order.
Example 1:
Input: nums = [1,2,3]
Output: [[1,2,3],[1,3,2],[2,1,3],[2,3,1],[3,1,2],[3,2,1]]
Example 2:
Input: nums = [0,1]
Output: [[0,1],[1,0]]
Example 3:
Input: nums = [1]
Output: [[1]]
Constraints:
1 <= nums.length <= 6
-10 <= nums[i] <= 10
All the integers of nums are unique.

SOLUTION
Backtracking
Each branch follows choose → recurse → undo: append a number and mark it used,
explore all permutations starting with that prefix,
then pop it and unmark it so the next branch starts from the same state.

The swap version uses the same idea, but stores both pieces of information in nums:
nums[:i] is the fixed prefix, and nums[i:] holds the remaining choices.
Swap a candidate into position i, recurse to fill the next position, then swap back.
For [1, 2, 3], fixing 1 first gives [1, 2, 3] and [1, 3, 2].
Once that branch is finished, you can fix 2 first and explore its branch independently.
At each position, the loop tries each remaining number exactly once.
Because the numbers are distinct, branches that choose different numbers at that position cannot produce the same permutation.
nums.copy() saves a snapshot before later swaps change the working list.
The final swap-backs restore the original input.

Example: Recursion tree
backtrack(0): [ | 1 2 3]
├── swap(0, 0) → backtrack(1): [1 | 2 3]
│   ├── swap(1, 1) → backtrack(2): [1 2 | 3]
│   │   └── swap(2, 2) → backtrack(3): [1 2 3 |] → save [1, 2, 3]
│   └── swap(1, 2) → backtrack(2): [1 3 | 2]
│       └── swap(2, 2) → backtrack(3): [1 3 2 |] → save [1, 3, 2]
├── swap(0, 1) → backtrack(1): [2 | 1 3]
│   ├── swap(1, 1) → backtrack(2): [2 1 | 3]
│   │   └── swap(2, 2) → backtrack(3): [2 1 3 |] → save [2, 1, 3]
│   └── swap(1, 2) → backtrack(2): [2 3 | 1]
│       └── swap(2, 2) → backtrack(3): [2 3 1 |] → save [2, 3, 1]
└── swap(0, 2) → backtrack(1): [3 | 2 1]
    ├── swap(1, 1) → backtrack(2): [3 2 | 1]
    │   └── swap(2, 2) → backtrack(3): [3 2 1 |] → save [3, 2, 1]
    └── swap(1, 2) → backtrack(2): [3 1 | 2]
        └── swap(2, 2) → backtrack(3): [3 1 2 |] → save [3, 1, 2]

The tree shows the calls going down.
The backtracking happens coming up: every time a child returns, the parent reverses the swap it made before calling that child.
That's why the last root branch starts from [1, 2, 3] and swap(0, 2) produces [3, 2, 1].

Time O(N * N!)
Each permutation takes O(N) to build, and there are N! permutations
Space O(N)
The recursion stack and path list hold at most N elements
"""

from typing import List


class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res = []
        n = len(nums)

        def backtrack(i: int) -> None:
            if i == n:
                res.append(nums.copy())
                return

            for j in range(i, n):
                nums[i], nums[j] = nums[j], nums[i]  # Choose
                backtrack(i + 1)  # Explore
                nums[i], nums[j] = nums[j], nums[i]  # Undo

        backtrack(0)
        return res

"""
39. Combination Sum https://leetcode.com/problems/combination-sum/description/

Given an array of distinct integers candidates and a target integer target,
return a list of all unique combinations of candidates where the chosen numbers sum to target.
You may return the combinations in any order.
The same number may be chosen from candidates an unlimited number of times. Two combinations are unique if the
frequency of at least one of the chosen numbers is different.
The test cases are generated such that
the number of unique combinations that sum up to target is less than 150 combinations for the given input.
Example 1:
Input: candidates = [2,3,6,7], target = 7
Output: [[2,2,3],[7]]
Explanation:
2 and 3 are candidates, and 2 + 2 + 3 = 7. Note that 2 can be used multiple times.
7 is a candidate, and 7 = 7.
These are the only two combinations.
Example 2:
Input: candidates = [2,3,5], target = 8
Output: [[2,2,2,2],[2,3,3],[3,5]]
Example 3:
Input: candidates = [2], target = 1
Output: []
Constraints:
1 <= candidates.length <= 30
2 <= candidates[i] <= 40
All elements of candidates are distinct.
1 <= target <= 40

SOLUTION
This is a backtracking (depth-first search) problem:
We build combinations incrementally.
If the current sum exceeds target, we backtrack (undo the last choice).
Each recursive call only considers candidates from start onward.
That’s why [2,3,2] never appears — once we’ve picked 2, all future choices come from [2,3,6,7],
and we don’t revisit earlier ones to avoid duplicates.
Steps
Recursive DFS:
Keep track of:
- start: where to begin picking numbers (avoids duplicates)
- path: current combination being built
- total: current sum of numbers in path
Base cases:
- If total == target: add a copy of curr to results.
- If total > target: stop exploring that path (pruning).
Recursive case:
- Iterate over all candidates[i] starting from start.
- Append the number, recurse with updated total.
- After recursion, backtrack by removing the last element.



How reuse and duplicate prevention work
In Combination Sum, each candidate can be chosen an unlimited number of times,
but different orderings of the same choices count as one combination. Your code handles both rules with the same line:
`dfs(i, partial, total + candidates[i])`
1.  Reuse the same candidate:
    After choosing candidates[i], the next call starts at i, so it can choose that candidate again. Passing i + 1 would prevent reuse.
2.  Avoid duplicate combinations:
    Each path uses nondecreasing candidate indices.
    With [2, 3, 6, 7], after choosing 3 at index 1, the next call cannot go back to 2 at index 0.
    So [2, 2, 3] can be generated, but [2, 3, 2] cannot.
    Every combination has exactly one ordering by candidate index, so this rule removes duplicates without losing valid combinations.
    The input does not need to be sorted for this to work.


Time and space complexity
Let n be the number of candidates, D = floor(target / min(candidates)) be the maximum length of a valid path,
and L be the total number of elements across all returned combinations.

Time complexity: O(n log n + C(n + D, D) + L) where C denotes the binomial coefficient "n plus D choose D".
After sorting the n candidates, each loop iteration either creates a recursive call or ends the loop, so the search work is proportional to the number of paths visited.
Each path uses nondecreasing indices and has length at most D, giving at most C(n + D, D) paths.
Copying the results costs O(L), where L is the total number of elements returned.
O(2^n) is not the right model: even with one candidate, the code can keep choosing it until it reaches or exceeds the target.

Auxiliary space: O(n + D) for recursion stack and current path, excluding the returned results.
An overshooting call adds at most one extra level.
N because keeps a sorted copy.
The returned combinations use O(L) space.

Not necessary to declare `nonlocal result, path` inside dfs function.
Your dfs mutates the lists, but never reassigns the names result or path.
Python can look up both names in the enclosing combinationSum function without a nonlocal declaration.
One subtlety: path += [value] counts as an assignment even though it modifies the list in place.
Inside dfs, it would need nonlocal path to update the outer list this way.
Keep append() and pop() for backtracking: they make the difference between mutation and reassignment clear.
"""

from typing import List


class Solution:
    def combinationSum(self, candidates: List[int], target: int) -> List[List[int]]:
        values = sorted(candidates)
        result = []
        path = []

        def dfs(start: int, remaining: int) -> None:
            if remaining == 0:
                result.append(path.copy())
                return

            for i in range(start, len(values)):
                value = values[i]
                if value > remaining:
                    break

                path.append(value)
                dfs(i, remaining - value)  # Keep i eligible for reuse.
                path.pop()  # Restore the path for the next choice.

        dfs(0, target)
        return result

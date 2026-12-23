"""
15. 3Sum https://leetcode.com/problems/3sum/description/

Given an integer array nums, return all the triplets [nums[i], nums[j], nums[k]]
such that i != j, i != k, and j != k, and nums[i] + nums[j] + nums[k] == 0.
Notice that the solution set must not contain duplicate triplets.
Example 1:
Input: nums = [-1,0,1,2,-1,-4]
Output: [[-1,-1,2],[-1,0,1]]
Explanation:
nums[0] + nums[1] + nums[2] = (-1) + 0 + 1 = 0.
nums[1] + nums[2] + nums[4] = 0 + 1 + (-1) = 0.
nums[0] + nums[3] + nums[4] = (-1) + 2 + (-1) = 0.
The distinct triplets are [-1,0,1] and [-1,-1,2].
Notice that the order of the output and the order of the triplets does not matter.
Example 2:
Input: nums = [0,1,1]
Output: []
Explanation: The only possible triplet does not sum up to 0.
Example 3:
Input: nums = [0,0,0]
Output: [[0,0,0]]
Explanation: The only possible triplet sums up to 0.
Constraints:
3 <= nums.length <= 3000
-10^5 <= nums[i] <= 10^5

SOLUTION
Sort the array and run through all indices of a possible first element of a triplet.
For each possible first element, make a bi-directional sweep of the remaining part of the array.
Sorting first lets you use efficient two-pointer scanning for each index.
No set needed: Triplets are only collected after duplicates are skipped.
Time O(N^2)
Space O(1)

Walkthrough
Take the sorted array [-5, 1, 1, 2, 3, 4, 4].
With i = 0, j = 1, and k = 6, the values are -5, 1, and 4, so the sum is zero.
1.  Save the triplet. res.append(...) adds [-5, 1, 4].
2.  Skip duplicate values. The first while moves j from the first 1 to the second 1.
    The second while moves k from the last 4 to the other 4.
    At this point, the pointers are still on 1 and 4. The loops move across equal values, not past them.
3.  Step past those values. j += 1 lands on 2, and k -= 1 lands on 3.
    continue returns to the top of while j < k, so the code recalculates the sum with the new pointers.
    In this example, it finds [-5, 2, 3].

Why move both pointers?
The j < k guards stop the duplicate-skipping loops when the pointers meet.
If the final increments make them cross, the outer while j < k ends before another sum is calculated.
"""

from typing import List


class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        res = []
        nums.sort()
        for i in range(len(nums) - 2):
            # Skip duplicate values for i
            if i > 0 and nums[i] == nums[i - 1]:
                continue
            j = i + 1
            k = len(nums) - 1
            while j < k:
                sm = nums[i] + nums[j] + nums[k]
                if sm == 0:
                    res.append([nums[i], nums[j], nums[k]])
                    # Skip duplicate values for left and right boundary pointers
                    while j < k and nums[j] == nums[j + 1]:
                        j += 1
                    while j < k and nums[k] == nums[k - 1]:
                        k -= 1
                    j += 1
                    k -= 1
                    continue
                if sm < 0:
                    j += 1
                    continue
                k -= 1
        return res

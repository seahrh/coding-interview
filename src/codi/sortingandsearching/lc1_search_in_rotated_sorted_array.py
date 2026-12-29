"""
33. Search in Rotated Sorted Array https://leetcode.com/problems/search-in-rotated-sorted-array/description/

There is an integer array nums sorted in ascending order (with distinct values).
Prior to being passed to your function, nums is possibly rotated at an unknown pivot index k
(1 <= k < nums.length) such that the resulting array is
[nums[k], nums[k+1], ..., nums[n-1], nums[0], nums[1], ..., nums[k-1]] (0-indexed).
For example, [0,1,2,4,5,6,7] might be rotated at pivot index 3 and become [4,5,6,7,0,1,2].
Given the array nums after the possible rotation and an integer target,
return the index of target if it is in nums, or -1 if it is not in nums.
You must write an algorithm with O(log n) runtime complexity.
Example 1:
Input: nums = [4,5,6,7,0,1,2], target = 0
Output: 4
Example 2:
Input: nums = [4,5,6,7,0,1,2], target = 3
Output: -1
Example 3:
Input: nums = [1], target = 0
Output: -1
Constraints:
1 <= nums.length <= 5000
-10^4 <= nums[i] <= 10^4
All values of nums are unique.
nums is an ascending array that is possibly rotated.
-10^4 <= target <= 10^4

SOLUTION
A rotated sorted array has at most one drop, from a larger value to a smaller one.
Every value before the drop is larger than every value after it.

Check whether the left half [lo, mid] crosses that drop:
- nums[lo] <= nums[mid]: it does not cross the drop, so it is sorted.
- nums[lo] > nums[mid]: it crosses the only drop, so [mid, hi] is sorted.

Use the sorted half's endpoints to decide where to search next.
If the target is within that value range, keep the sorted half.
Otherwise, discard it and search the other half.
In either case, exclude mid because we already checked it.

EXAMPLE
Take nums = [4, 5, 6, 7, 0, 1, 2] and target = 0:
First iteration:
    nums[lo] = 4 and nums[mid] = 7.
    Since 4 <= 7, the left half [4, 5, 6, 7] is sorted. 0 is outside its value range, so keep the right half.
Second iteration:
    The remaining interval is [0, 1, 2]. Now nums[lo] = 0 and nums[mid] = 1.
    The current left half [0, 1] is sorted, even though it sits inside the original right block.
    Since 0 <= target < 1, keep the left side and find 0 at index 4.

To see the other branch, try [6, 7, 0, 1, 2, 4, 5]. Here nums[lo] = 6 and nums[mid] = 1.
Since 6 > 1, the left half crosses the drop, so you use the sorted right half [1, 2, 4, 5] to test the target.

Time O(lg N): Each iteration halves the search space.
Space O(1): Uses only a few pointers, no extra memory.
"""

from typing import List


class Solution:
    def search(self, nums: List[int], target: int) -> int:
        lo, hi = 0, len(nums) - 1
        while lo <= hi:
            mid = int(lo / 2 + hi / 2)
            # Found the target
            if nums[mid] == target:
                return mid
            # Left half is sorted
            if nums[lo] <= nums[mid]:
                # Target is within the left sorted range
                if nums[lo] <= target < nums[mid]:
                    hi = mid - 1
                else:
                    lo = mid + 1
            # Right half is sorted
            else:
                # Target is within the right sorted range
                if nums[mid] < target <= nums[hi]:
                    lo = mid + 1
                else:
                    hi = mid - 1
        return -1

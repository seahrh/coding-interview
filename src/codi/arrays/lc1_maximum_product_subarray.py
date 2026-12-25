"""
152. Maximum Product Subarray https://leetcode.com/problems/maximum-product-subarray/description/

Given an integer array nums, find a subarray that has the largest product, and return the product.
The test cases are generated so that the answer will fit in a 32-bit integer.
Example 1:
Input: nums = [2,3,-2,4]
Output: 6
Explanation: [2,3] has the largest product 6.
Example 2:
Input: nums = [-2,0,-1]
Output: 0
Explanation: The result cannot be 2, because [-2,-1] is not a subarray.
Constraints:
1 <= nums.length <= 2 * 10^4
-10 <= nums[i] <= 10
The product of any prefix or suffix of nums is guaranteed to fit in a 32-bit integer.

SOLUTION
Unlike the Maximum Subarray Sum problem, where negative numbers reduce the running sum,
negative numbers in the Maximum Product Subarray problem can turn a negative product into a large positive product.
The solution exploits three mathematical properties:
1. Even number of negative integers: The product is positive.
2. Odd number of negative integers: The product is negative.
3. Zero: The product becomes zero, effectively splitting the array into independent segments.

By calculating cumulative products from both directions, we are guaranteed to encounter a maximum product subarray.

Why scanning both directions guarantees correctness
The key to understanding the correctness of this algorithm is to consider each contiguous segment containing no zeros independently.
Because every non-zero integer has an absolute value of at least 1,
including additional elements cannot decrease the absolute magnitude of the product.
There are three cases.

Case 1: Even number of negative integers
The entire segment produces a positive product:
Since including additional non-zero integers cannot reduce the absolute product, the entire segment achieves the maximum product.
Either traversal will discover it.

Case 2: Odd number of negative integers
The entire segment produces a negative product. To obtain the largest positive product, we have two candidates:
Option A: Exclude the first negative number and everything before it.
This candidate is discovered by the suffix traversal.
Option B: Exclude the last negative number and everything after it.
This candidate is discovered by the prefix traversal.
Any other positive-product subarray must exclude at least the first or last negative number.
Extending it to the corresponding segment boundary cannot decrease its positive product.
Therefore, one of these two candidates must achieve the maximum product.
The exception is a segment consisting of a single negative integer, which both traversals already capture directly.

Case 3: The array contains zeros
Example: num = [2, -3, 0, -4, -5]
Zero divides the array into independent segments: [2, -3], [-4, -5]
The or 1 expression ensures that cumulative products restart after encountering a zero.
The maximum product is 20. Zero itself is also considered a candidate.

Optimised solution: O(N) time and O(1) space
There is no need to store every prefix and suffix product because we only need the maximum product encountered so far.
We can calculate both products within a single loop.
The underlying algorithm remains identical, but instead of storing two arrays, it maintains three scalar variables:
pre: Current prefix product.
suf: Current suffix product.
result: Maximum product encountered so far.
Time O(N)
Space O(1)
"""

from typing import List


class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        pre = suf = 1
        res = nums[0]
        for i in range(len(nums)):
            pre = (pre or 1) * nums[i]
            suf = (suf or 1) * nums[-1 - i]
            res = max(res, pre, suf)
        return res

    def storeEveryPrefixSuffixProduct(self, nums: List[int]) -> int:
        # Step 1: Create two copies of the input array
        # pre stores cumulative products calculated from left to right.
        # suf stores cumulative products calculated from right to left.
        # Creating copies also avoids modifying the original input array.
        pre = list(nums)
        suf = list(nums)
        # Step 2: Calculate prefix products
        # Each element is multiplied by the previously calculated cumulative product.
        # When the previous product is zero, the cumulative product restarts from the current element.
        # Otherwise, subsequent products would remain zero regardless of their values.
        for i in range(1, len(nums)):
            pre[i] *= pre[i - 1] or 1
        # Step 3: Calculate suffix products
        # The same logic is applied in reverse, starting from the second-last element and moving towards the beginning of the array.
        for i in range(len(nums) - 2, -1, -1):
            suf[i] *= suf[i + 1] or 1
        # Step 4: Return the maximum product
        # Concatenate both arrays and return the largest cumulative product encountered in either direction.
        return max(pre + suf)

# 974. Subarray Sums Divisible by K
"""
Given an integer array nums and an integer k, return the number of non-empty subarrays that have a sum divisible by k.

A subarray is a contiguous part of an array.

 

Example 1:

Input: nums = [4,5,0,-2,-3,1], k = 5
Output: 7
Explanation: There are 7 subarrays with a sum divisible by k = 5:
[4, 5, 0, -2, -3, 1], [5], [5, 0], [5, 0, -2, -3], [0], [0, -2, -3], [-2, -3]
Example 2:

Input: nums = [5], k = 9
Output: 0
 

Constraints:

1 <= nums.length <= 3 * 104
-104 <= nums[i] <= 104
2 <= k <= 104
"""

# Brute force appraoch 
# TC = O(n ^ 2) and SC = O(1)
def subs(nums:list[int],k:int) -> int:
    count = 0
    for i in range(len(nums)):
        total = 0
        for j in range(i,len(nums)):
            total += nums[j]
            if total % k == 0:
                count += 1
    return count


# Optimal Approach using prefix sum and hashmap
# TC = O(N) and SC = O(1)
class Solution(object):
    def subarraysDivByK(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """
        total = 0
        result = 0
        freq = {}
        freq[0] = 1
        for i in range(len(nums)):
            total += nums[i]
            rem = total % k
            if rem < 0:
                rem += k
            if rem in freq:
                result += freq[rem]
                freq[rem] += 1
            else:
                freq[rem] = 1
        return result 








# Same question but needed maxlen
class Solution:
    def longestSubarrayDivK(self, arr, k):
        maxlen = 0
        total = 0
        freq = {}
        freq[0] = -1

        for i in range(len(arr)):
            total += arr[i]
            rem = total % k

            if rem in freq:
                length = i - freq[rem]
                maxlen = max(maxlen, length)
            else:
                freq[rem] = i

        return maxlen
# 1524. Number of Sub-arrays With Odd Sum
"""
Given an array of integers arr, return the number of subarrays with an odd sum.

Since the answer can be very large, return it modulo 109 + 7.

 

Example 1:

Input: arr = [1,3,5]
Output: 4
Explanation: All subarrays are [[1],[1,3],[1,3,5],[3],[3,5],[5]]
All sub-arrays sum are [1,4,9,3,8,5].
Odd sums are [1,9,3,5] so the answer is 4.
Example 2:

Input: arr = [2,4,6]
Output: 0
Explanation: All subarrays are [[2],[2,4],[2,4,6],[4],[4,6],[6]]
All sub-arrays sum are [2,6,12,4,10,6].
All sub-arrays have even sum and the answer is 0.
Example 3:

Input: arr = [1,2,3,4,5,6,7]
Output: 16
 

Constraints:

1 <= arr.length <= 105
1 <= arr[i] <= 100
 

"""


# Brute force Appraoch by generating all subarrays and checking
# TC = O(n ^ 2) and SC = O(1)
def oddsubarray(nums:list[int]) -> int:
    mod = 10 ** 9 + 7
    count = 0
    for i in range(len(nums)):
        total = 0
        for j in range(i,len(nums)):
            total += nums[j]
            if total % 2 != 0:
                count += 1
    return count % mod





# Optimal Appraoch using prefix sum and even odd count 
# even + odd = odd and odd + even = odd
# TC = O(N) and SC = O(N)
class Solution(object):
    def numOfSubarrays(self, arr):
        """
        :type arr: List[int]
        :rtype: int
        """
        MOD = 10 ** 9 + 7
        prefix = [0] * len(arr)
        prefix[0] = arr[0]
        for i in range(1,len(arr)):
            prefix[i] = prefix[i-1] + arr[i]
        even = 1
        odd = 0
        count = 0
        for i in range(len(arr)):
            if prefix[i] % 2 == 0:
                count += odd
                even += 1
            else:
                count += even
                odd += 1
        return count % MOD



# More optimal Appraoch without extra Sapce
# TC = O(N) and SC = O(1)
class Solution(object):
    def numOfSubarrays(self, arr):
        """
        :type arr: List[int]
        :rtype: int
        """
        MOD = 10 ** 9 + 7
        total = 0
        even = 1
        odd = 0
        count = 0
        for i in range(len(arr)):
            total += arr[i]
            if total % 2 == 0:
                count += odd
                even += 1
            else:
                count += even
                odd += 1
        return count % MOD
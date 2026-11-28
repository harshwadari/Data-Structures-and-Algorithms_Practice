# 1305. All Elements in Two Binary Search Trees
"""
Given two binary search trees root1 and root2, return a list containing all the integers from both trees sorted in ascending order.

 

Example 1:


Input: root1 = [2,1,4], root2 = [1,0,3]
Output: [0,1,1,2,3,4]
Example 2:


Input: root1 = [1,null,8], root2 = [8,1]
Output: [1,1,8,8]
 

Constraints:

The number of nodes in each tree is in the range [0, 5000].
-105 <= Node.val <= 105
"""

# TC = O(N+M) and SC = O(N + M)
# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def getAllElements(self, root1, root2):
        """
        :type root1: Optional[TreeNode]
        :type root2: Optional[TreeNode]
        :rtype: List[int]
        """
        result1 = []
        result2 = []
        def inorder(node,result):
            if node is None:
                return None
            inorder(node.left,result)
            result.append(node.val)
            inorder(node.right,result)
            return result
        inorder(root1,result1)

        inorder(root2,result2)
        ans = []
        i = 0
        j = 0
        while i < len(result1) and j < len(result2):
            if result1[i] <= result2[j]:
                ans.append(result1[i])
                i += 1
            else:
                ans.append(result2[j])
                j += 1
        while i < len(result1):
            ans.append(result1[i])
            i += 1
        while j < len(result2):
            ans.append(result2[j])
            j += 1
        return ans
    






''' 
Structure of a Binary Search Tree node
class Node:
    def __init__(self, val):
        self.data = val
        self.left = None
        self.right = None
'''

class Solution:
    def findCommon(self, r1, r2) -> list[int]:
        # code here
        result1 = []
        result2 = []
        def inorder(node,result):
            if node is None:
                return None
            inorder(node.left,result)
            result.append(node.data)
            inorder(node.right,result)
            return result
        inorder(r1,result1)
        inorder(r2,result2)
        i = 0
        j = 0
        ans= []
        while i < len(result1) and j < len(result2):
            if result1[i] == result2[j]:
                ans.append(result1[i])
                i += 1
                j += 1
            elif result1[i] < result2[j]:
                i += 1
            else:
                j += 1
        return ans
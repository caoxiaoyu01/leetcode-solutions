#
# @lc app=leetcode.cn id=965 lang=python3
#
# [965] 单值二叉树
#

# @lc code=start
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isUnivalTree(self, root: Optional[TreeNode]) -> bool:
        value = root.val

        def compare(node, value):
            # 走到最后了 说明是true
            if node is None:
                return True
            # 用and 一旦有不同直接返回
            return node.val == value and compare(node.left, value) and compare(node.right, value)
        return compare(root, value)

# def dfs(node):
#     if node is None:
#         return True
#     if 条件不满足:
#         return False
#     return dfs(node.left) and dfs(node.right)

# @lc code=end

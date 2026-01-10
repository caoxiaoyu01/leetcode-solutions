#
# @lc app=leetcode.cn id=617 lang=python3
#
# [617] 合并二叉树
#

# @lc code=start
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def mergeTrees(self, root1: Optional[TreeNode], root2: Optional[TreeNode]) -> Optional[TreeNode]:
        # 一方为空，后面都是空了，直接使用另一方
        if root1 is None:
            return root2
        if root2 is None:
            return root1
        new_root = TreeNode(val = root1.val + root2.val)
        new_root.left = self.mergeTrees(root1.left, root2.left)
        new_root.right = self.mergeTrees(root1.right, root2.right)

        return new_root
    
# def dfs(a, b):
#     if a is None:
#         return b
#     if b is None:
#         return a
#     node = TreeNode(处理 a 和 b)
#     node.left = dfs(a.left, b.left)
#     node.right = dfs(a.right, b.right)
#     return node


# @lc code=end
